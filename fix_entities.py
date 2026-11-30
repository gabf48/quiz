with open('leaderboard.html', 'rb') as f:
    content = f.read()

idx = content.find(b'escapeHtml(str)')
end = content.find(b'function formatTime', idx)

# HTML entity bytes: & = 26 61 6d 70 3b, < = 26 6c 74 3b, > = 26 67 74 3b, " = 26 71 75 6f 74 3b
amp = bytes([0x26, 0x61, 0x6d, 0x70, 0x3b])      # &
lt = bytes([0x26, 0x6c, 0x74, 0x3b])              # <
gt = bytes([0x26, 0x67, 0x74, 0x3b])              # >
quot = bytes([0x26, 0x71, 0x75, 0x6f, 0x74, 0x3b]) # "

# Build new function
new = (
    b'escapeHtml(str) {\r\n'
    b'      return String(str)\r\n'
    b'        .replace(/&/g, "') + amp + b'")\r\n'
    b'        .replace(/</g, "') + lt + b'")\r\n'
    b'        .replace(/>/g, "') + gt + b'")\r\n'
    b'        .replace(/"/g, "') + quot + b'");\r\n'
    b'    }\r\n\r\n    '
)

print('New len:', len(new))
print('New bytes:', ' '.join(f'{b:02x}' for b in new))

content = content[:idx] + new + content[end:]
with open('leaderboard.html', 'wb') as f:
    f.write(content)
print('Done')

# Verify
with open('leaderboard.html', 'rb') as f:
    content = f.read()
idx = content.find(b'escapeHtml')
snippet = content[idx:idx+250]
print('After fix:')
print(snippet.decode('utf-8', errors='replace'))