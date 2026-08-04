
import re

ROW_RE = re.compile(r"<tr[^>]*>(.*?)</tr>", re.S)
TD_RE = re.compile(r"<t[dh][^>]*>(.*?)</t[dh]>", re.S)

def strip_tags(html: str) -> str:
    return re.sub("<[^>]+>", "", html).strip()

def parse_table(html: str):
    rows = []
    for row in ROW_RE.findall(html or ""):
        cols = [strip_tags(c) for c in TD_RE.findall(row)]
        if len(cols) >= 3:
            rows.append(cols)
    return rows
