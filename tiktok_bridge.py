import re
import time
from urllib.parse import urlencode
from TikTokLive import TikTokLiveClient
from urllib.request import urlopen
from TikTokLive.events import CommentEvent, ConnectEvent, DisconnectEvent

TIKTOK_USERNAME = "@service_smart_cluj"
QUIZ_ENDPOINT = "http://127.0.0.1:8765/chat"


def clean_answer(text: str) -> str:
    msg = (text or "").strip()
    # Scoate prefixul optional "!a " sau "a " urmat de numar/raspuns
    msg = re.sub(r"^!a\s+", "", msg, flags=re.IGNORECASE).strip()
    msg = msg.replace(",", ".").strip()
    return msg


def forward_to_quiz(username: str, raw_comment: str) -> None:
    cleaned = clean_answer(raw_comment)
    if not cleaned:
        return

    params = urlencode({"user": username, "msg": cleaned})
    url = f"http://127.0.0.1:8765/chat?{params}"
    try:
        with urlopen(url, timeout=1.5) as resp:
            body = resp.read().decode("utf-8", errors="ignore")
            print(f"[CHAT] @{username}: {raw_comment!r} -> clean={cleaned!r} | {body}", flush=True)
    except Exception as exc:
        print(f"[EROARE TRIMIS SPRE QUIZ] {exc}", flush=True)


client = TikTokLiveClient(unique_id=TIKTOK_USERNAME)


@client.on(ConnectEvent)
async def on_connect(event: ConnectEvent):
    print(f"[CONECTAT] Live activ pentru {TIKTOK_USERNAME} (room_id={client.room_id})", flush=True)


@client.on(DisconnectEvent)
async def on_disconnect(event: DisconnectEvent):
    print(f"[DECONECTAT] Pierdut conexiunea la {TIKTOK_USERNAME}", flush=True)


import asyncio

@client.on(CommentEvent)
async def on_comment(event: CommentEvent):
    user = getattr(event.user, "unique_id", None) or getattr(event.user, "nickname", "viewer")
    comment = getattr(event, "comment", "") or ""
    await asyncio.to_thread(forward_to_quiz, str(user), str(comment))


def main():
    while True:
        try:
            print(f"[START] Ma conectez la live-ul {TIKTOK_USERNAME}...", flush=True)
            client.run()
        except Exception as exc:
            print(f"[RETRY] Eroare conexiune: {exc}. Reincerc in 5s...", flush=True)
            time.sleep(5)


if __name__ == "__main__":
    main()