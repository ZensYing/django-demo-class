import re

with open('citizen/templates/citizen/person_detail.html', 'r') as f:
    content = f.read()

# Naive counting
ifs = len(re.findall(r'{%\s*if\s+', content))
endifs = len(re.findall(r'{%\s*endif', content)) # Allow split

fors = len(re.findall(r'{%\s*for\s+', content))
endfors = len(re.findall(r'{%\s*endfor', content))

blocks = len(re.findall(r'{%\s*block\s+', content))
endblocks = len(re.findall(r'{%\s*endblock', content))

print(f"IF: {ifs}, ENDIF: {endifs}")
print(f"FOR: {fors}, ENDFOR: {endfors}")
print(f"BLOCK: {blocks}, ENDBLOCK: {endblocks}")

# Stack based parser
stack = []
lines = content.split('\n')
for i, line in enumerate(lines):
    line_num = i + 1
    # Simple check for tags
    # This regex matches {% tag ...
    tags = re.findall(r'{%\s*(\w+)', line)
    for tag in tags:
        if tag in ['if', 'for', 'block', 'with']:
            stack.append((tag, line_num))
        elif tag in ['endif', 'endfor', 'endblock', 'endwith']:
            if not stack:
                print(f"Error: Unexpected {tag} at line {line_num}")
            else:
                last_tag, last_line = stack[-1]
                expected = 'end' + last_tag
                if tag == expected:
                    stack.pop()
                else:
                    # If mismatch, maybe nesting issue.
                    # Django enforces nesting.
                    print(f"Error: Mismatch at line {line_num}. Expected {expected} (opened at {last_line}), got {tag}")
                    stack.pop()

if stack:
    print("Unclosed tags:")
    for tag, line in stack:
        print(f"{tag} at line {line}")
