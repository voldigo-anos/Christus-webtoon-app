#!/usr/bin/env python3
"""Valide l'algo d'extraction __next_f sans Jsoup (marker + scanner échappé)."""
import re

def collect(html):
    marker = 'self.__next_f.push([1,"'
    sb = []
    idx = 0
    while True:
        start = html.find(marker, idx)
        if start < 0:
            break
        p = start + len(marker)
        chunk = []
        end = False
        while p < len(html):
            c = html[p]
            if c == '\\':
                chunk.append(c)
                if p + 1 < len(html):
                    chunk.append(html[p + 1])
                p += 2
                continue
            if c == '"' and p + 1 < len(html) and html[p + 1] == ']':
                end = True
                break
            chunk.append(c)
            p += 1
        if end:
            sb.append("".join(chunk))
        idx = p
    return ''.join(sb)

serie = open('/home/z/my-project/work/ortega_serie.html', encoding='utf-8', errors='replace').read()
ch = open('/tmp/ch1.html', encoding='utf-8', errors='replace').read()

for name, html in [("serie", serie), ("chapter", ch)]:
    buf = collect(html)
    print(f"=== {name}: payload len={len(buf)}")
    print("  has slug:", '"slug":"' in buf, "| has chapters:", '"chapters":[' in buf, "| has isPremium:", '"isPremium"' in buf)
    m = re.search(r'"slug":"[a-z0-9-]+"', buf)
    print("  slug sample:", m.group(0) if m else None)
    # extraire objet serie par le slug
    if m:
        slug = m.group(0).split('"')[3]
        idx = buf.find('"slug":"' + slug + '"')
        st = buf.rfind('{', 0, idx)
        depth = 0; instr = False; esc = False; endx = -1
        for i in range(st, len(buf)):
            c = buf[i]
            if instr:
                if esc: esc = False
                elif c == '\\': esc = True
                elif c == '"': instr = False
            elif c == '"': instr = True
            elif c == '{': depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0:
                    endx = i + 1
                    break
        obj = buf[st:endx]
        print("  objet serie:", obj[:120].replace('\n',' '), "... chapters idx:", obj.find('"chapters":['))
