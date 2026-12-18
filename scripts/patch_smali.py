#!/usr/bin/env python3
"""Patch smali: enum ORTEGASCANS + registre newParser pour OrtegaScans."""
import re, sys

BASE = "/home/z/my-project/work/apk_decoded"

# ---------------------------------------------------- 1) MangaParserSource.smali
enum_path = f"{BASE}/smali/org/koitharu/kotatsu/parsers/model/MangaParserSource.smali"
src = open(enum_path, encoding="utf-8").read()
assert "ORTEGASCANS" not in src, "déjà patché"

# 1a. champ enum (dernier champ = ZSCANLATION)
field_anchor = '.field public static final enum ZSCANLATION:Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;'
assert field_anchor in src
src = src.replace(
    field_anchor,
    field_anchor + "\n\n.field public static final enum ORTEGASCANS:Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;",
    1,
)

# 1b. entrée dans <clinit> : juste avant invoke-static $values()
clinit_anchor = "    invoke-static {}, Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;->$values()[Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;"
assert clinit_anchor in src
new_entry = """    new-instance v13, Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;

    const-string v14, "ORTEGASCANS"

    const/16 v15, 0x569

    const-string v16, "Ortega Scans"

    const-string v17, "fr"

    sget-object v18, Lorg/koitharu/kotatsu/parsers/model/ContentType;->MANHWA:Lorg/koitharu/kotatsu/parsers/model/ContentType;

    const/16 v19, 0x0

    invoke-direct/range {v13 .. v19}, Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;-><init>(Ljava/lang/String;ILjava/lang/String;Ljava/lang/String;Lorg/koitharu/kotatsu/parsers/model/ContentType;Z)V

    sput-object v13, Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;->ORTEGASCANS:Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;

""" + clinit_anchor
src = src.replace(clinit_anchor, new_entry, 1)

# 1c. $values() : taille 0x569 -> 0x56a + aput index 0x569
values_anchor = """.method public static final synthetic $values()[Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;
    .locals 3

    .line 1
    const/16 v0, 0x569

    new-array v0, v0, [Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;"""
assert values_anchor in src, "anchor $values introuvable"
src = src.replace(values_anchor, values_anchor.replace("0x569", "0x56a"), 1)
ret_anchor = """    sget-object v1, Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;->TUMANGAONLINE:Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;

    const/16 v2, 0x568

    aput-object v1, v0, v2

    return-object v0"""
assert ret_anchor in src, "anchor return $values introuvable"
src = src.replace(ret_anchor, ret_anchor.replace(
    "    return-object v0",
    """    sget-object v1, Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;->ORTEGASCANS:Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;

    const/16 v2, 0x569

    aput-object v1, v0, v2

    return-object v0"""), 1)

open(enum_path, "w", encoding="utf-8").write(src)
print("MangaParserSource.smali patché")

# ---------------------------------------------------- 2) registre newParser (JsoupUtils)
reg_path = f"{BASE}/smali/org/koitharu/kotatsu/parsers/util/JsoupUtils.smali"
src = open(reg_path, encoding="utf-8").read()
assert "OrtegaScans" not in src, "déjà patché"

method_head = """.method public static final newParser(Lorg/koitharu/kotatsu/core/parser/MangaLoaderContextImpl;Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;)Lorg/koitharu/kotatsu/parsers/core/MangaParserWrapper;
    .locals 2

    .line 1
    invoke-virtual {p1}, Ljava/lang/Enum;->ordinal()I

    move-result v0

    packed-switch v0, :pswitch_data_0"""
assert method_head in src, "anchor newParser introuvable"
new_head = """.method public static final newParser(Lorg/koitharu/kotatsu/core/parser/MangaLoaderContextImpl;Lorg/koitharu/kotatsu/parsers/model/MangaParserSource;)Lorg/koitharu/kotatsu/parsers/core/MangaParserWrapper;
    .locals 2

    .line 1
    invoke-virtual {p1}, Ljava/lang/Enum;->ordinal()I

    move-result v0

    const v1, 0x569

    if-ne v0, v1, :cond_ortega

    new-instance v0, Lorg/koitharu/kotatsu/parsers/site/fr/OrtegaScans;

    invoke-direct {v0, p0}, Lorg/koitharu/kotatsu/parsers/site/fr/OrtegaScans;-><init>(Lorg/koitharu/kotatsu/core/parser/MangaLoaderContextImpl;)V

    goto/16 :goto_0

    :cond_ortega
    packed-switch v0, :pswitch_data_0"""
src = src.replace(method_head, new_head, 1)
open(reg_path, "w", encoding="utf-8").write(src)
print("JsoupUtils.smali patché (registre newParser)")

print("OK")
