import html, re, sys

src = open('kong-office/pv/src-picklemuse-1217-05.txt', encoding='utf-8').read().splitlines()

def inline(t):
    t = html.escape(t, quote=False)
    t = t.replace('[[P]]', '<span style="color:#0078cb;"><b>').replace('[[/P]]', '</b></span>')
    t = t.replace('[[R]]', '<span style="color:#e53935;"><b>').replace('[[/R]]', '</b></span>')
    return t

out = []
out.append('<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>picklemuse 12/17 #5</title>'
           '<style>body{margin:0;padding:24px;max-width:700px;font-size:15px;line-height:1.7;color:#141414}</style></head><body>')
for line in src:
    if not line.strip():
        continue
    tag, _, text = line.partition('|')
    if tag == 'H':
        out.append('<p><span style="font-size:24px;color:#0078cb;"><b>%s</b></span></p>' % html.escape(text, quote=False))
    elif tag == 'P':
        out.append('<p><span style="color:#0078cb;"><b>%s</b></span></p>' % html.escape(text, quote=False))
    elif tag == 'R':
        out.append('<p><span style="color:#e53935;"><b>%s</b></span></p>' % html.escape(text, quote=False))
    else:
        out.append('<p>%s</p>' % inline(text))
    out.append('<p><br></p>')
out.append('</body></html>\n')

open('kong-office/pv/picklemuse-1217-05.html', 'w', encoding='utf-8').write('\n'.join(out))

# verification
h = '\n'.join(out)
print('headings:', h.count('font-size:24px;color:#0078cb;'))
print('blue+bold inner:', len(re.findall(r'<span style="color:#0078cb;"><b>', h)))
print('red+bold inner:', len(re.findall(r'<span style="color:#e53935;"><b>', h)))
print('leftover tags:', h.count('[소제목'), h.count('[강조'), h.count('[핵심'))
print('paragraph count:', h.count('<p>'))
