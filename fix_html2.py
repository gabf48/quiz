with open('leaderboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# The file has broken escapeHtml with triple quotes - fix it to proper HTML entities
old = '''function escapeHtml(str) {
      return String(str)
        .replace(/&/g, "&")
        .replace(/</g, "<")
        .replace(/>/g, ">")
        .replace(/"/g, """);
    }'''

new = '''function escapeHtml(str) {
      return String(str)
        .replace(/&/g, "&")
        .replace(/</g, "<")
        .replace(/>/g, ">")
        .replace(/"/g, """);
    }'''

if old in content:
    content = content.replace(old, new)
    with open('leaderboard.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('Fixed!')
else:
    print('Pattern not found')
    # Try to find it with regex
    import re
    match = re.search(r'function escapeHtml\(str\) \{[\s\S]*?\n    \}', content)
    if match:
        print('Actual:', repr(match.group()))