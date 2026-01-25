import re
path = 'citizen/templates/citizen/person_detail.html'
with open(path, 'r') as f:
    content = f.read()

# Fix the split POB line
pattern = r'{% if person\.pob_province %}{{ person\.pob_province\.province_name }}{% else %}-{% endif\s+%}'
replacement = '{% if person.pob_province %}{{ person.pob_province.province_name }}{% else %}-{% endif %}'

new_content = re.sub(pattern, replacement, content)

if new_content == content:
    print("Pattern not found!")
    # Debug print around likely area
    idx = content.find('person.pob_province')
    if idx != -1:
        print("Found nearby content:")
        context = content[idx:idx+200]
        print(repr(context))
    else:
        print("pob_province not found at all")
else:
    with open(path, 'w') as f:
        f.write(new_content)
    print("Fixed!")
