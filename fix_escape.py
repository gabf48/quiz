with open('leaderboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# The JS source needs literal """ (6 chars: ampersand, q, u, o, t, semicolon)
# In Python string, we write it as """
new_func = (
    'function escapeHtml(str) {\n'
    '      return String(str)\n'
    '        .replace(/&/g, "&")\n'
    '        .replace(/</g, "<")\n'
    '        .replace(/>/g, ">")\n'
    '        .replace(/"/g, "&");\n'
    '    }'
)

import re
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
    print(repr(match.group()))