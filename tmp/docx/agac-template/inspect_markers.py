import re
import sys
import zipfile

with zipfile.ZipFile(sys.argv[1]) as package:
    document = package.read("word/document.xml").decode("utf-8")
    footnotes = package.read("word/footnotes.xml").decode("utf-8")

for marker in ("[[FN1]]", "[[FN2]]", "[[FN3]]"):
    pos = document.index(marker)
    print(marker, document[pos - 350:pos + 350].encode("unicode_escape").decode())

print("FOOTNOTE START", footnotes[:1200].encode("unicode_escape").decode())
print("FOOTNOTE END", footnotes[-1200:].encode("unicode_escape").decode())
