"""Offline checks for things that make Microsoft Excel show 'We found a problem with some content… repair?'.
Usage: python3 excel_audit.py FILE.xlsx [...]
1. Schema: every worksheet, workbook, styles, sharedStrings and chart part against the ISO/IEC 29500 (transitional) XSDs.
2. Known Excel limits/quirks: list validations over 255 chars, newer functions missing the _xlfn. prefix, formulas over
   8,192 chars or 64 nested levels, cell text over 32,767 chars, sheet names over 31 chars or with : \\ / ? * [ ].
It cannot prove Excel will open the file cleanly; it rules out the common causes."""
import re, sys, zipfile
from lxml import etree
SCH = ("/root/.claude/skills/synced/48cc2af2-5ee5-4080-b7ea-030a3a4242e1_ae0e3ab5-a2d4-4c5e-b7dd-878c1cf09441/"
       "xlsx/scripts/office/schemas/ISO-IEC29500-4_2016/")
NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
NEW_FUNCS = ["IFS", "SWITCH", "TEXTJOIN", "CONCAT", "MAXIFS", "MINIFS", "XLOOKUP", "XMATCH", "FILTER", "SORT",
             "SORTBY", "UNIQUE", "SEQUENCE", "LET", "LAMBDA", "IFNA", "DAYS", "ISOWEEKNUM", "STDEV.S", "STDEV.P",
             "FORMULATEXT", "NUMBERVALUE", "CEILING.MATH", "FLOOR.MATH", "AGGREGATE"]
_schemas = {}
def schema(name):
    if name not in _schemas:
        _schemas[name] = etree.XMLSchema(etree.parse(SCH + name))
    return _schemas[name]

def audit(path):
    probs = []
    z = zipfile.ZipFile(path)
    for n in z.namelist():
        if not n.endswith(".xml"):
            continue
        if n.startswith("xl/worksheets/") or n in ("xl/workbook.xml", "xl/styles.xml", "xl/sharedStrings.xml"):
            xsd = "sml.xsd"
        elif n.startswith("xl/charts/chart"):
            xsd = "dml-chart.xsd"
        else:
            continue
        doc = etree.fromstring(z.read(n))
        sc = schema(xsd)
        chk = etree.fromstring(z.read(n))
        for el in chk.iter():   # xml:space is valid OOXML; these XSDs don't load xml.xsd, so drop it before validating
            el.attrib.pop("{http://www.w3.org/XML/1998/namespace}space", None)
        if not sc.validate(chk):
            for e in list(sc.error_log)[:5]:
                probs.append("%s: schema line %s: %s" % (n, e.line, e.message[:160]))
        if n.startswith("xl/worksheets/"):
            for dv in doc.iterfind(".//s:dataValidation", NS):
                f1 = dv.findtext("s:formula1", default="", namespaces=NS)
                if dv.get("type") == "list" and f1.startswith('"') and len(f1) - 2 > 255:
                    probs.append("%s: list validation %s is %d chars (>255)" % (n, dv.get("sqref"), len(f1) - 2))
            for f in doc.iterfind(".//s:f", NS):
                t = f.text or ""
                if len(t) > 8192:
                    probs.append("%s: formula over 8192 chars" % n)
                depth = mx = 0
                for ch in t:
                    depth += ch == "("; depth -= ch == ")"; mx = max(mx, depth)
                if mx > 64:
                    probs.append("%s: formula nested %d deep (>64)" % (n, mx))
                bare = re.sub(r"_xlfn\.[A-Z.]+\(", "", t.upper())
                bare = re.sub(r'"[^"]*"', "", bare)
                for fn in NEW_FUNCS:
                    if re.search(r"(?<![A-Z._])" + re.escape(fn) + r"\(", bare):
                        probs.append("%s: %s( without _xlfn. prefix" % (n, fn))
            for v in doc.iterfind(".//s:is/s:t", NS):
                if len(v.text or "") > 32767:
                    probs.append("%s: inline text over 32767 chars" % n)
    wb = etree.fromstring(z.read("xl/workbook.xml"))
    for sh in wb.iterfind(".//s:sheet", NS):
        nm = sh.get("name")
        if len(nm) > 31 or re.search(r"[:\\/?*\[\]]", nm):
            probs.append("sheet name not allowed: %r" % nm)
    if "xl/sharedStrings.xml" in z.namelist():
        for t in etree.fromstring(z.read("xl/sharedStrings.xml")).iterfind(".//s:t", NS):
            if len(t.text or "") > 32767:
                probs.append("shared string over 32767 chars")
    return sorted(set(probs))

if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        pr = audit(p)
        bad += bool(pr)
        print("%s  %s" % ("OK " if not pr else "!! ", p))
        for x in pr[:40]:
            print("    " + x)
    sys.exit(1 if bad else 0)
