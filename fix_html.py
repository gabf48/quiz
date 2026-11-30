content = '''<!DOCTYPE html>
<html lang="ro">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Top Răspunsuri Corecte</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800;900&display=swap" rel="stylesheet">
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }

    html, body {
      width: 100%;
      height: 100%;
      background: #090b10;
      font-family: 'Outfit', system-ui, sans-serif;
      color: #f8fafc;
      overflow: hidden;
    }

    body {
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 14px;
    }

    .board {
      width: 100%;
      height: 100%;
      background: #111520;
      border: 2px solid rgba(255, 255, 255, 0.16);
      border-radius: 22px;
      padding: 18px 20px;
      display: flex;
      flex-direction: column;
      justify-content: flex-start;
    }

    .top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      margin-bottom: 10px;
    }

    h1 {
      font-size: clamp(20px, 3vw, 30px);
      font-weight: 900;
      letter-spacing: 0.7px;
      text-transform: uppercase;
      color: #ffd166;
      min-width: 0;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }

    .status-group {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-shrink: 0;
    }

    .timer {
      font-size: clamp(24px, 4.5vw, 44px);
      line-height: 1;
      font-weight: 900;
      font-variant-numeric: tabular-nums;
      padding: 8px 18px;
      border-radius: 14px;
      background: rgba(56, 189, 248, 0.16);
      color: #7dd3fc;
      border: 2px solid rgba(56, 189, 248, 0.45);
    }

    .timer.low {
      background: rgba(251, 191, 36, 0.20);
      color: #fde047;
      border-color: rgba(251, 191, 36, 0.6);
    }

    .timer.done {
      background: rgba(248, 113, 113, 0.22);
      color: #fca5a5;
      border-color: rgba(248, 113, 113, 0.6);
    }

    .tag {
      font-size: clamp(12px, 1.8vw, 16px);
      font-weight: 800;
      letter-spacing: 1.2px;
      text-transform: uppercase;
      padding: 6px 12px;
      border-radius: 999px;
      background: rgba(255, 46, 99, 0.20);
      color: #ff7597;
      border: 1px solid rgba(255, 46, 99, 0.45);
    }

    .progress-wrap {
      width: 100%;
      height: 8px;
      background: rgba(255, 255, 255, 0.08);
      border-radius: 999px;
      overflow: hidden;
      margin-bottom: 14px;
    }

    .progress-bar {
      height: 100%;
      width: 100%;
      background: #38bdf8;
      border-radius: 999px;
      transition: width 0.25s linear, background-color 0.25s ease;
    }

    .progress-bar.low {
      background: #facc15;
    }

    .progress-bar.done {
      background: #f87171;
    }

    .question-box {
      background: rgba(56, 189, 248, 0.12);
      border: 2px solid rgba(56, 189, 248, 0.4);
      border-radius: 14px;
      padding: 16px 20px;
      margin-bottom: 14px;
      text-align: center;
    }

    .question-text {
      font-size: clamp(20px, 3.5vw, 32px);
      font-weight: 800;
      color: #7dd3fc;
      line-height: 1.3;
      margin-bottom: 14px;
    }

    .options-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
      margin-top: 10px;
    }

    .option-btn {
      background: rgba(255, 255, 255, 0.08);
      border: 2px solid rgba(255, 255, 255, 0.15);
      border-radius: 12px;
      padding: 14px 16px;
      font-size: clamp(16px, 2.5vw, 24px);
      font-weight: 700;
      color: #f8fafc;
      cursor: default;
      transition: all 0.15s ease;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      position: relative;
    }

    .option-btn:hover {
      background: rgba(255, 255, 255, 0.12);
      border-color: rgba(255, 255, 255, 0.3);
    }

    .option-btn.correct {
      background: rgba(34, 197, 94, 0.15);
      border-color: rgba(34, 197, 94, 0.5);
    }

    .option-label {
      background: rgba(56, 189, 248, 0.3);
      color: #7dd3fc;
      padding: 4px 10px;
      border-radius: 8px;
      font-size: clamp(14px, 2vw, 18px);
      font-weight: 800;
      min-width: 36px;
      text-align: center;
    }

    .option-text {
      flex: 1;
      text-align: left;
    }

    .correct-badge {
      background: #22c55e;
      color: #fff;
      font-size: clamp(14px, 2vw, 18px);
      font-weight: 800;
      padding: 4px 10px;
      border-radius: 999px;
      animation: pulse 1.5s ease-in-out infinite;
    }

    @keyframes pulse {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.7; transform: scale(1.05); }
    }

    .list {
      display: flex;
      flex-direction: column;
      gap: 10px;
      flex: 1;
    }

    .row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      padding: 12px 16px;
      border-radius: 15px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(255, 255, 255, 0.08);
    }

    .row.rank-1 {
      background: rgba(255, 209, 102, 0.16);
      border-color: rgba(255, 209, 102, 0.55);
    }

    .left {
      display: flex;
      align-items: center;
      gap: 12px;
      min-width: 0;
    }

    .rank {
      min-width: 38px;
      height: 38px;
      border-radius: 11px;
      display: grid;
      place-items: center;
      font-size: clamp(15px, 2.3vw, 22px);
      font-weight: 900;
      background: rgba(255, 255, 255, 0.09);
      color: #e2e8f0;
      flex-shrink: 0;
    }

    .rank-1 .rank {
      background: #ffd166;
      color: #111;
    }

    .user {
      font-size: clamp(18px, 3vw, 28px);
      font-weight: 800;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .pts {
      font-size: clamp(16px, 2.5vw, 24px);
      font-weight: 900;
      padding: 6px 14px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.10);
      color: #fff;
      flex-shrink: 0;
    }

    .rank-1 .pts {
      background: rgba(255, 209, 102, 0.25);
      color: #ffd166;
    }

    .empty {
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 20px 16px;
      font-size: clamp(18px, 3vw, 28px);
      font-weight: 700;
      color: #cbd5e1;
      border: 2px dashed rgba(255, 255, 255, 0.16);
      border-radius: 16px;
    }
  </style>
</head>
<body>
  <div class="board">
    <div id="question" class="question-box"></div>
    <div class="top">
      <h1 id="title">TOP RÄSPUNSURI CORECTE</h1>
      <div class="status-group">
        <div id="timer" class="timer">⏱ 00:30</div>
        <span class="tag">LIVE</span>
      </div>
    </div>
    <div class="progress-wrap">
      <div id="progress" class="progress-bar"></div>
    </div>
    <div id="list" class="list">
      <div class="empty">Scrie răspunsul corect în chat (A/B/C/D sau 1/2/3/4)!</div>
    </div>
  </div>

  <script>
    const listEl = document.getElementById("list");
    const titleEl = document.getElementById("title");
    const timerEl = document.getElementById("timer");
    const progressEl = document.getElementById("progress");
    const questionEl = document.getElementById("question");

    let lastSnapshot = "";
    let roundDuration = 30;
    let roundStartedAt = Date.now() / 1000;

    function escapeHtml(str) {
      return String(str)
        .replace(/&/g, "&")
        .replace(/</g, "<")
        .replace(/>/g, ">")
        .replace(/"/g, """);
    }

    function formatTime(totalSeconds) {
      const clamped = Math.max(0, Math.floor(totalSeconds));
      const mins = Math.floor(clamped / 60);
      const secs = clamped % 60;
      return String(mins).padStart(2, "0") + ":" + String(secs).padStart(2, "0");
    }

    function updateTimerDisplay() {
      const nowSec = Date.now() / 1000;
      const remaining = Math.max(0, roundDuration - (nowSec - roundStartedAt));
      const pct = roundDuration > 0 ? Math.max(0, Math.min(100, (remaining / roundDuration) * 100)) : 0;

      timerEl.textContent = "⏱ " + formatTime(remaining);
      progressEl.style.width = pct + "%";

      timerEl.classList.remove("low", "done");
      progressEl.classList.remove("low", "done");

      if (remaining <= 0) {
        timerEl.classList.add("done");
        progressEl.classList.add("done");
      } else if (remaining <= 10) {
        timerEl.classList.add("low");
        progressEl.classList.add("low");
      }
    }

    function renderQuestion(data) {
      const q = data.current_question;
      const options = data.current_options || [];
      const correctAnswer = data.correct_answer || "";
      console.log('[DEBUG] renderQuestion called', { q, options, correctAnswer });
      if (q) {
        let optionsHtml = "";
        if (options.length === 4) {
          const labels = ["A", "B", "C", "D"];
          optionsHtml = '<div class="options-grid">';
          for (let i = 0; i < options.length; i++) {
            const opt = options[i];
            const isCorrect = String(opt) === String(correctAnswer);
            optionsHtml += '<div class="option-btn' + (isCorrect ? ' correct' : '') + '">';
            optionsHtml += '<span class="option-label">' + labels[i] + '</span>';
            optionsHtml += '<span class="option-text">' + escapeHtml(opt) + '</span>';
            if (isCorrect) {
              optionsHtml += '<span class="correct-badge">✓</span>';
            }
            optionsHtml += '</div>';
          }
          optionsHtml += '</div>';
        }
        questionEl.innerHTML = '<div class="question-text">' + escapeHtml(q) + '</div>' + optionsHtml;
        console.log('[DEBUG] questionEl.innerHTML set');
      } else {
        questionEl.innerHTML = "";
      }
    }

    function renderScores(data) {
      console.log('[DEBUG] renderScores called', {
        current_question: data.current_question,
        current_options: data.current_options,
        correct_answer: data.correct_answer,
        scores: data.scores
      });
      if (typeof data.round_duration === "number" && data.round_duration > 0) {
        roundDuration = data.round_duration;
      }
      if (typeof data.round_started_at === "number" && data.round_started_at > 0) {
        roundStartedAt = data.round_started_at;
      }
      updateTimerDisplay();
      renderQuestion(data);

      const topScores = Array.isArray(data.scores) ? data.scores.slice(0, 5) : [];
      const snapshot = JSON.stringify({
        title: data.title || "",
        round_id: data.round_id || 0,
        round_duration: roundDuration,
        round_started_at: roundStartedAt,
        current_question: data.current_question || "",
        current_options: data.current_options || [],
        correct_answer: data.correct_answer || "",
        question_index: data.question_index || 0,
        total_questions: data.total_questions || 0,
        scores: topScores
      });

      console.log('[DEBUG] snapshot:', snapshot);
      if (snapshot === lastSnapshot) {
        console.log('[DEBUG] Skipping render - snapshot unchanged');
        return;
      }
      lastSnapshot = snapshot;

      if (data.title) titleEl.textContent = data.title;

      if (!topScores.length) {
        listEl.innerHTML = '<div class="empty">Scrie răspunsul corect în chat (A/B/C/D sau 1/2/3/4)!</div>';
        return;
      }

      let rowsHtml = "";
      for (let idx = 0; idx < topScores.length; idx++) {
        const item = topScores[idx];
        const rank = idx + 1;
        const user = String(item.user || "@user");
        const pts = Number(item.points || 0);
        const rankClass = rank === 1 ? "rank-1" : "";
        const badge = rank === 1 ? "👑" : "#" + rank;

        rowsHtml += '<div class="row ' + rankClass + '">';
        rowsHtml += '<div class="left">';
        rowsHtml += '<div class="rank">' + badge + '</div>';
        rowsHtml += '<div class="user">' + escapeHtml(user) + '</div>';
        rowsHtml += '</div>';
        rowsHtml += '<div class="pts">' + pts + ' pct</div>';
        rowsHtml += '</div>';
      }
      listEl.innerHTML = rowsHtml;
      console.log('[DEBUG] listEl.innerHTML updated');
    }

    async function pollScores() {
      console.log('[DEBUG] pollScores called');
      try {
        const res = await fetch('scores.json?t=' + Date.now(), { cache: "no-store" });
        if (res.ok) {
          const data = await res.json();
          console.log('[DEBUG] pollScores got data', data);
          renderScores(data);
        } else {
          console.log('[DEBUG] pollScores failed:', res.status);
        }
      } catch (e) {
        console.log('[DEBUG] pollScores error:', e);
      }
    }

    pollScores();
    updateTimerDisplay();
    setInterval(pollScores, 500);
    setInterval(updateTimerDisplay, 250);
  </script>
</body>
</html>'''

# Replace the escapeHtml function with proper HTML entities
import re
# The JS source needs literal & < > " (6 chars each)
# In Python string, we write them as & etc.
new_func = (
    'function escapeHtml(str) {\n'
    '      return String(str)\n'
    '        .replace(/&/g, "&")\n'
    '        .replace(/</g, "<")\n'
    '        .replace(/>/g, ">")\n'
    '        .replace(/"/g, """);\n'
    '    }'
)

pattern = r'function escapeHtml\(str\) \{[\s\S]*?\n    \}'
new_content = re.sub(pattern, new_func, content)

with open('leaderboard.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print('Done')
# Verify
with open('leaderboard.html', 'r', encoding='utf-8') as f:
    content = f.read()
match = re.search(r'function escapeHtml\(str\) \{[\s\S]*?\n    \}', content)
if match:
    print('Result:')
    for i, ch in enumerate(match.group()):
        if ord(ch) > 127 or ch in '&<>\"':
            print(f'  {i}: {repr(ch)} (U+{ord(ch):04X})')