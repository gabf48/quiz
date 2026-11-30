import json
import re
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

BASE_DIR = Path(__file__).resolve().parent
SCORES_FILE = BASE_DIR / "scores.json"
QUESTIONS_FILE = BASE_DIR / "questions.json"
HOST = "127.0.0.1"
PORT = 8765

# Load questions - use all categories, shuffle each round
import random

with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
    ALL_QUESTIONS = json.load(f)

QUESTIONS = ALL_QUESTIONS.copy()
random.shuffle(QUESTIONS)

state = {
    "title": "TOP RÄSPUNSURI CORECTE",
    "correct_answer": QUESTIONS[0]["answer"],
    "current_question": QUESTIONS[0]["question"],
    "current_category": QUESTIONS[0].get("category", "math"),
    "question_index": 0,
    "round_id": 1,
    "round_duration": 30,
    "round_started_at": time.time(),
    "points": {},
    "answered_round": [],
    "auto_advance": True,
    "phase": "playing",  # "playing" | "showing_answer"
    "show_answer_until": 0,
}
lock = threading.RLock()

# Config
ANSWER_DISPLAY_DURATION = 1.0  # seconds to show answer phase = highlight duration
ANSWER_HIGHLIGHT_DURATION = 1.0  # seconds to highlight correct answer (green + ✓)

def start_new_round(new_answer: str | None = None, duration: int | None = None, advance_question: bool = True):
    with lock:
        if new_answer is not None and new_answer.strip() != "":
            state["correct_answer"] = new_answer.strip()
        if duration is not None and duration > 0:
            state["round_duration"] = duration
        if advance_question:
            state["question_index"] = (state["question_index"] + 1) % len(QUESTIONS)
            q = QUESTIONS[state["question_index"]]
            state["correct_answer"] = q["answer"]
            state["current_question"] = q["question"]
            state["current_category"] = q.get("category", "math")
        state["round_id"] += 1
        state["round_started_at"] = time.time()
        state["phase"] = "playing"
        state["show_answer_until"] = 0
        state["highlight_until"] = 0
        state["answered_round"].clear()


def save_scores():
    sorted_items = sorted(state["points"].items(), key=lambda x: x[1], reverse=True)
    now = time.time()
    phase = state.get("phase", "playing")

    if phase == "showing_answer":
        # During answer reveal, timer is paused, show remaining answer display time
        remaining = max(0, int(state["show_answer_until"] - now))
    else:
        elapsed = max(0, int(now - state["round_started_at"]))
        remaining = max(0, state["round_duration"] - elapsed)

    payload = {
        "title": state["title"],
        "current_question": state.get("current_question", ""),
        "correct_answer": state.get("correct_answer", ""),
        "current_category": state.get("current_category", "math"),
        "question_index": state.get("question_index", 0),
        "total_questions": len(QUESTIONS),
        "round_id": state["round_id"],
        "round_duration": state["round_duration"],
        "remaining_seconds": remaining,
        "round_started_at": state["round_started_at"],
        "phase": phase,
        "show_answer_until": state.get("show_answer_until", 0),
        "highlight_until": state.get("highlight_until", 0),
        "scores": [{"user": u, "points": p} for u, p in sorted_items]
    }
    SCORES_FILE.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def auto_advance_loop():
    """Auto-advance to next question when timer expires, with answer reveal phase."""
    while True:
        time.sleep(0.5)  # Check more frequently for smoother transitions
        with lock:
            if not state.get("auto_advance", True):
                continue
            now = time.time()
            phase = state.get("phase", "playing")

            if phase == "playing":
                elapsed = now - state["round_started_at"]
                if elapsed >= state["round_duration"]:
                    # Timer expired - enter answer reveal phase
                    state["phase"] = "showing_answer"
                    state["show_answer_until"] = now + ANSWER_DISPLAY_DURATION
                    state["highlight_until"] = now + ANSWER_HIGHLIGHT_DURATION
                    save_scores()
                    print(f"\n[Auto] Time expired! Showing answer for {ANSWER_DISPLAY_DURATION}s...\n> ", end="", flush=True)

            elif phase == "showing_answer":
                if now >= state["show_answer_until"]:
                    # Answer display done - advance to next question
                    start_new_round()
                    state["phase"] = "playing"
                    save_scores()
                    print(f"\n[Auto] Next round #{state['round_id']}: {state['current_question']}\n> ", end="", flush=True)


def extract_user_and_msg_from_dict(d: dict) -> tuple[str, str]:
    if not isinstance(d, dict):
        return "", ""

    user_keys = ("user", "username", "value1", "uniqueId", "unique_id", "nickname", "nickName", "author", "sender")
    msg_keys = ("message", "comment", "text", "value2", "msg", "content", "chatMessage", "chat_message")

    user = ""
    msg = ""

    for k in user_keys:
        val = d.get(k)
        if isinstance(val, dict):
            val = val.get("uniqueId") or val.get("username") or val.get("nickname") or ""
        if val not in (None, ""):
            user = str(val).strip()
            break

    for k in msg_keys:
        val = d.get(k)
        if val not in (None, ""):
            msg = str(val).strip()
            break

    if not user or not msg:
        for nested_key in ("data", "payload", "event", "body"):
            nested = d.get(nested_key)
            if isinstance(nested, dict):
                n_user, n_msg = extract_user_and_msg_from_dict(nested)
                user = user or n_user
                msg = msg or n_msg

    return user, msg


def process_chat_message(username: str, message: str) -> bool:
    clean_user = (username or "").strip()
    clean_msg = (message or "").strip()
    if not clean_user or not clean_msg:
        return False
    if not clean_user.startswith("@"):
        clean_user = "@" + clean_user

    with lock:
        if state.get("phase") == "showing_answer":
            return False

        if clean_user in state["answered_round"]:
            return False

        user_answer = clean_msg.strip()
        correct = str(state["correct_answer"]).strip()

        try:
            if float(user_answer) == float(correct):
                state["points"][clean_user] = state["points"].get(clean_user, 0) + 1
                state["answered_round"].append(clean_user)
                save_scores()
                return True
        except ValueError:
            if user_answer.lower() == correct.lower():
                state["points"][clean_user] = state["points"].get(clean_user, 0) + 1
                state["answered_round"].append(clean_user)
                save_scores()
                return True
    return False
class QuizHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self._set_cors_headers()
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        print(f"[HANDLER] do_GET: {self.path}", flush=True)
        parsed = urlparse(self.path)
        if parsed.path == "/chat":
            params = parse_qs(parsed.query)
            print(f"[GET /chat] params={params}", flush=True)
            user, msg = extract_user_and_msg_from_dict({k: v[0] for k, v in params.items() if v})
            added = process_chat_message(user, msg)
            print(f"[GET /chat] user={user!r} msg={msg!r} added={added}", flush=True)
            self._send_json(200, {"ok": True, "added": added})
            return
        super().do_GET()

    def _set_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def do_OPTIONS(self):
        self.send_response(204)
        self._set_cors_headers()
        self.end_headers()

    def do_POST(self):
        print(f"[HANDLER] do_POST: {self.path}", flush=True)
        parsed = urlparse(self.path)
        if parsed.path == "/chat":
            length = int(self.headers.get("Content-Length", "0"))
            raw_body = self.rfile.read(length).decode("utf-8", errors="ignore") if length > 0 else ""
            print(f"[POST /chat] body={raw_body!r}", flush=True)

            user = ""
            msg = ""

            try:
                payload = json.loads(raw_body)
                if isinstance(payload, dict):
                    user, msg = extract_user_and_msg_from_dict(payload)
            except json.JSONDecodeError:
                form = parse_qs(raw_body)
                user, msg = extract_user_and_msg_from_dict({k: v[0] for k, v in form.items() if v})

            added = process_chat_message(user, msg)
            print(f"[POST /chat] user={user!r} msg={msg!r} added={added}", flush=True)
            self._send_json(200, {"ok": True, "added": added})
            return

        self._send_json(404, {"ok": False, "error": "Not found"})

    def log_message(self, format, *args):
        pass


def start_server():
    server = ThreadingHTTPServer((HOST, PORT), QuizHandler)
    def serve():
        try:
            server.serve_forever()
        except Exception:
            pass
    thread = threading.Thread(target=serve, daemon=False)
    thread.start()

    auto_advancer = threading.Thread(target=auto_advance_loop, daemon=True)
    auto_advancer.start()
    return server


def main():
    with lock:
        save_scores()

    server = start_server()
    print(f"Overlay:   http://{HOST}:{PORT}/leaderboard.html")
    print(f"Endpoint:  http://{HOST}:{PORT}/chat")
    print(f"Questions: {len(QUESTIONS)} math questions loaded")
    print("Commands:")
    print("  next           -> next round (keep scores, reset timer, next question)")
    print("  time 30        -> set round duration (seconds) & reset timer")
    print("  auto on/off    -> toggle auto-advance on timer expiry")
    print("  reset          -> clear leaderboard")
    print("  msg @user 56   -> manual test (type answer directly)")
    print("  q              -> show current question")
    print("  exit           -> quit\n")
    print(f"Current question: {state['current_question']}")
    print(f"Correct answer: {state['correct_answer']}")

    try:
        while True:
            raw = input("> ").strip()
            if not raw:
                continue

            if raw == "exit":
                break
            elif raw == "next":
                with lock:
                    start_new_round()
                    save_scores()
                print(f"New round #{state['round_id']} ({state['round_duration']}s): {state['current_question']}")
                print(f"Answer: {state['correct_answer']}")
            elif raw == "reset":
                with lock:
                    state["points"].clear()
                    start_new_round()
                    save_scores()
                print("Leaderboard reset.")
            elif raw.startswith("time "):
                sec_str = raw.split(" ", 1)[1].strip()
                if sec_str.isdigit() and int(sec_str) > 0:
                    with lock:
                        start_new_round(duration=int(sec_str))
                        save_scores()
                    print(f"Round duration: {state['round_duration']}s (round #{state['round_id']})")
                else:
                    print("Usage: time 30")
            elif raw.startswith("auto "):
                val = raw.split(" ", 1)[1].strip().lower()
                with lock:
                    if val in ("on", "true", "1", "yes"):
                        state["auto_advance"] = True
                        print("Auto-advance: ON")
                    elif val in ("off", "false", "0", "no"):
                        state["auto_advance"] = False
                        print("Auto-advance: OFF")
                    else:
                        print("Usage: auto on / auto off")
            elif raw == "q":
                with lock:
                    print(f"Q{state['question_index'] + 1}: {state['current_question']}")
                    print(f"Correct: {state['correct_answer']}")
            elif raw.startswith("msg "):
                parts = raw.split(" ", 2)
                if len(parts) == 3:
                    added = process_chat_message(parts[1], parts[2])
                    print("Point added." if added else "Ignored.")
                else:
                    print("Usage: msg @user 56")
            else:
                print("Unknown command.")
    finally:
        server.shutdown()
        server.server_close()
    
import asyncio
from TikTokLive import TikTokLiveClient
from TikTokLive.events import CommentEvent, ConnectEvent

TIKTOK_USERNAME = "@service_smart_cluj"


def start_tiktok_listener():
    def run_client():
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        client = TikTokLiveClient(unique_id=TIKTOK_USERNAME)

        @client.on(ConnectEvent)
        async def on_connect(event: ConnectEvent):
            print(f"\n[TikTok] Conectat la {TIKTOK_USERNAME}\n> ", end="", flush=True)

        @client.on(CommentEvent)
        async def on_comment(event: CommentEvent):
            user = getattr(event.user, "unique_id", None) or getattr(event.user, "nickname", "viewer")
            comment = str(getattr(event, "comment", "") or "").strip()
            cleaned = re.sub(r"^!a\s+", "", comment, flags=re.IGNORECASE).replace(",", ".").strip()
            if cleaned:
                added = process_chat_message(str(user), cleaned)
                if added:
                    print(f"\n[PUNCT] @{user} -> {cleaned}\n> ", end="", flush=True)

        while True:
            try:
                client.run()
            except Exception as e:
                print(f"\n[TikTok retry] {e}\n> ", end="", flush=True)
                time.sleep(5)

    threading.Thread(target=run_client, daemon=True).start()


if __name__ == "__main__":
    start_tiktok_listener()
    main()