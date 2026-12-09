import shutil
import sys
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory

from lxml import etree


W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
source = Path(sys.argv[1])
mode = sys.argv[2]
output = Path(sys.argv[3])

with TemporaryDirectory(prefix="docx-diag-") as temp:
    root_dir = Path(temp)
    with zipfile.ZipFile(source) as package:
        package.extractall(root_dir)

    if mode in ("document", "both"):
        path = root_dir / "word" / "document.xml"
        tree = etree.parse(str(path))
        root = tree.getroot()
        for idx in (1, 2, 3):
            marker = f"[[FN{idx}]]"
            nodes = root.xpath(f'.//w:t[text()="{marker}"]', namespaces={"w": W})
            old_run = nodes[0].getparent()
            new_run = etree.Element(f"{{{W}}}r")
            props = etree.SubElement(new_run, f"{{{W}}}rPr")
            style = etree.SubElement(props, f"{{{W}}}rStyle")
            style.set(f"{{{W}}}val", "aa")
            ref = etree.SubElement(new_run, f"{{{W}}}footnoteReference")
            ref.set(f"{{{W}}}id", str(idx))
            old_run.getparent().replace(old_run, new_run)
        tree.write(str(path), xml_declaration=True, encoding="UTF-8", standalone="yes")

    if mode in ("footnotes", "both"):
        path = root_dir / "word" / "footnotes.xml"
        tree = etree.parse(str(path))
        root = tree.getroot()
        for node in list(root):
            if node.get(f"{{{W}}}id") not in ("-1", "0"):
                root.remove(node)
        for idx, text in {
            1: "A/72/55, 부록.",
            2: "A/HRC/51/27, 제33-37항 및 제62-68항.",
            3: "A/81/177.",
        }.items():
            fn = etree.SubElement(root, f"{{{W}}}footnote")
            fn.set(f"{{{W}}}id", str(idx))
            p = etree.SubElement(fn, f"{{{W}}}p")
            ppr = etree.SubElement(p, f"{{{W}}}pPr")
            pstyle = etree.SubElement(ppr, f"{{{W}}}pStyle")
            pstyle.set(f"{{{W}}}val", "a9")
            r = etree.SubElement(p, f"{{{W}}}r")
            rpr = etree.SubElement(r, f"{{{W}}}rPr")
            rstyle = etree.SubElement(rpr, f"{{{W}}}rStyle")
            rstyle.set(f"{{{W}}}val", "aa")
            etree.SubElement(r, f"{{{W}}}footnoteRef")
            r2 = etree.SubElement(p, f"{{{W}}}r")
            t = etree.SubElement(r2, f"{{{W}}}t")
            t.text = " " + text
        tree.write(str(path), xml_declaration=True, encoding="UTF-8", standalone="yes")

    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as package:
        for path in root_dir.rglob("*"):
            if path.is_file():
                package.write(path, path.relative_to(root_dir).as_posix())
