#!/usr/bin/env python3
"""Vérifie toutes les method/field refs de classes3.dex contre (classes3 + classes.dex + classes2.dex)
ou les API framework. Résolution virtuelle par hiérarchie pour les méthodes héritées."""
from loguru import logger
logger.remove()
from androguard.core.dex import DEX
import zipfile, re

P = "/home/z/my-project/download/Kotatsu-Christus-9.8.6-OrtegaScans.apk"
NEW_DEX = "/home/z/my-project/work/dex_out/classes.dex"

with zipfile.ZipFile(P) as z:
    d1 = DEX(z.read("classes.dex"))
    d2 = DEX(z.read("classes2.dex"))
new = DEX(open(NEW_DEX, "rb").read())

avail_m = set()
avail_f = set()
hierarchy = {}  # classe -> super + interfaces
for d in (d1, d2, new):
    for c in d.get_classes():
        cname = c.get_name()
        for m in c.get_methods():
            avail_m.add((cname, m.get_name() + re.sub(r"\s+", "", m.get_descriptor())))
        for f in c.get_fields():
            fd = f.get_descriptor()
            avail_f.add((cname, f.get_name() + " " + re.sub(r"\s+", "", fd)))
        sup = c.get_superclassname()
        if sup is not None:
            hierarchy[cname] = str(sup)

FRAMEWORK = ("Ljava/", "Ljavax/", "Landroid/", "Lorg/json/", "Lkotlin/", "Lj$/")

def resolves(cls, key, avail, field=False):
    if (cls, key) in avail:
        return True
    # remonter la hiérarchie
    seen = set()
    cur = cls
    while cur in hierarchy and cur not in seen:
        seen.add(cur)
        cur = hierarchy[cur]
        if (cur, key) in avail:
            return True
    return False

refs = set()
for c in new.get_classes():
    for m in c.get_methods():
        code = m.get_code()
        if code is None:
            continue
        for ins in code.get_bc().get_instructions():
            if not (ins.get_name().startswith("invoke") or
                    ins.get_name().startswith(("sget", "iget", "sput", "iput"))):
                continue
            for op in ins.get_operands():
                if isinstance(op, tuple) and len(op) == 3 and isinstance(op[2], str) and "->" in op[2]:
                    refs.add(op[2])
                elif isinstance(op, tuple):
                    for el in op:
                        if isinstance(el, str) and "->" in el:
                            refs.add(el)

print("refs collectées:", len(refs))
bad = []
for r in refs:
    cls, rest = r.split("->", 1)
    if cls.startswith(FRAMEWORK):
        continue
    if "(" in rest:
        name = rest.split("(", 1)[0]
        desc = "(" + rest.split("(", 1)[1]
        if not resolves(cls, name + re.sub(r"\s+", "", desc), avail_m):
            bad.append(("METHODE", r))
    else:
        parts = re.split(r"\s+", rest.strip())
        key = parts[0] + " " + parts[1]
        if not resolves(cls, key, avail_f):
            bad.append(("CHAMP", r))

print("refs introuvables:", len(bad))
for t, s in sorted(bad):
    print(" ", t, s)
