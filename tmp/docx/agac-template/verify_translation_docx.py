import json
import re
import sys
import zipfile
from pathlib import Path

from docx import Document


path = Path(sys.argv[1])
doc = Document(str(path))
texts = [p.text for p in doc.paragraphs]
numbers = []
for text in texts:
    match = re.match(r"^(\d+)\.\s", text)
    if match:
        numbers.append(int(match.group(1)))
headings = [text for text in texts if re.match(r"^(?:[IVX]+\.|[A-J]\.)\s", text)]

with zipfile.ZipFile(path) as package:
    document_xml = package.read("word/document.xml").decode("utf-8")
    footnotes_xml = package.read("word/footnotes.xml").decode("utf-8")
    header_xml = package.read("word/header1.xml").decode("utf-8")

report = {
    "paragraph_count": len(texts),
    "number_count": len(numbers),
    "numbers_sequential": numbers == list(range(1, 110)),
    "first_last_numbers": numbers[:3] + numbers[-3:],
    "heading_count": len(headings),
    "marker_left": any("[[FN" in text for text in texts),
    "footnote_reference_count": document_xml.count("<w:footnoteReference"),
    "defined_footnotes": [idx for idx in (1, 2, 3) if f'w:id="{idx}"' in footnotes_xml],
    "page_field_present": "PAGE" in header_xml,
    "title_present": any("인지장애와 노인의 지속적인 인권 행사" in text for text in texts),
}
print(json.dumps(report, ensure_ascii=True, indent=2))
