import posixpath
import sys
import zipfile
from pathlib import Path, PurePosixPath

from lxml import etree


path = Path(sys.argv[1])
with zipfile.ZipFile(path) as package:
    names = set(package.namelist())
    print("parts", len(names), "testzip", package.testzip())
    for name in sorted(names):
        if name.endswith((".xml", ".rels")) or name == "[Content_Types].xml":
            try:
                etree.fromstring(package.read(name))
            except Exception as exc:
                print("XML ERROR", name, exc)

    for rel_name in sorted(name for name in names if name.endswith(".rels")):
        root = etree.fromstring(package.read(rel_name))
        if rel_name == "_rels/.rels":
            source_dir = ""
        else:
            source = rel_name.replace("/_rels/", "/")[:-5]
            source_dir = posixpath.dirname(source)
        for rel in root:
            if rel.get("TargetMode") == "External":
                continue
            target = rel.get("Target")
            resolved = posixpath.normpath(posixpath.join(source_dir, target)).lstrip("/")
            if resolved not in names:
                print("MISSING REL TARGET", rel_name, rel.get("Id"), target, "=>", resolved)

    content = etree.fromstring(package.read("[Content_Types].xml"))
    for override in content:
        part = override.get("PartName")
        if part and part.lstrip("/") not in names:
            print("MISSING CONTENT PART", part)
