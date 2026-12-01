#!/usr/bin/env python3
"""Check the public records against the survey manuscript.

The manuscript is not part of this repository. Pass its path:

    python scripts/check_tex.py path/to/main.tex            report only
    python scripts/check_tex.py path/to/main.tex --write    also refresh the
                                                            in_paper and
                                                            paper_sections
                                                            columns

Checks
  1. every key cited in the manuscript tables exists in data/papers.csv
  2. coverage table (tab:coverage): each cited method sits in the row of its
     family and the column of its line (algorithmic or agentic)
  3. survey table (tabsurveycomp) and resource table (tabbenchmarkcoverage)
     keys match data/survey_table.csv and data/resource_groups.csv
  4. evidence table (tabevidence): its sources match data/evidence.csv, and
     each row's line matches the record
  5. included methods that the manuscript does not cite (informational)

Citations inside tables are located as "Table N" and inside figures as
"Figure N"; all other citations by section or subsection number.
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

TABLE_NAMES = {}  # filled in parse(): label -> "Table N"
FAMILY_ROW = {
    "Completion": "completion",
    "Prediction": "prediction",
    "Deviation detection": "deviation",
    "Structure discovery": "structure",
    "Causality and attribution": "causality",
    "Description and insight": "insight",
    "Generation": "generation",
}
CITE_RE = re.compile(r"\\cite[pt]?\*?(?:\[[^\]]*\])?\{([^}]*)\}")


def strip_comments(text):
    out = []
    for line in text.splitlines():
        m = re.search(r"(?<!\\)%", line)
        out.append(line[: m.start()] if m else line)
    return "\n".join(out)


def keys_in(s):
    keys = []
    for group in CITE_RE.findall(s):
        keys += [k.strip() for k in group.split(",") if k.strip()]
    return keys


def parse(tex_path):
    """Return citation locations and table contents of the manuscript."""
    text = strip_comments(Path(tex_path).read_text(encoding="utf-8"))
    body = text.split(r"\begin{document}", 1)[-1]
    sec = sub = 0
    current = ""
    locs = {}  # key -> set of section ids
    tables = {}  # label -> raw table text
    tcount = fcount = 0
    token = re.compile(
        r"\\(section|subsection)\*?\{|\\begin\{(table\*?|xltabular|figure\*?)\}|\\end\{(table\*?|xltabular|figure\*?)\}|"
        + CITE_RE.pattern
    )
    pos = 0
    in_float = None
    float_start = 0
    float_name = ""
    while True:
        m = token.search(body, pos)
        if not m:
            break
        kind = m.group(1)
        if kind == "section" and not in_float:
            sec += 1
            sub = 0
            current = str(sec)
        elif kind == "subsection" and not in_float:
            sub += 1
            current = f"{sec}.{sub}"
        elif m.group(2) and not in_float:
            in_float = m.group(2).rstrip("*")
            float_start = m.end()
            if in_float == "figure":
                fcount += 1
                float_name = f"Figure {fcount}"
            else:
                tcount += 1
                float_name = f"Table {tcount}"
        elif m.group(3) and in_float and m.group(3).rstrip("*") == in_float:
            raw = body[float_start : m.start()]
            lab = re.search(r"\\label\{([^}]*)\}", raw)
            if lab and in_float != "figure":
                tables[lab.group(1)] = raw
                TABLE_NAMES[lab.group(1)] = float_name
            in_float = None
        elif m.group(4) is not None:
            where = float_name if in_float else current
            for k in [k.strip() for k in m.group(4).split(",") if k.strip()]:
                locs.setdefault(k, set()).add(where)
        pos = m.end()
    if r"\appendix" in body:
        pass
    return locs, tables


def table_keys(raw):
    return set(keys_in(raw))


def coverage_rows(raw):
    """Rows of the coverage table as (family_id, algorithmic_keys, agentic_keys)."""
    rows = []
    for row in raw.split("\\\\"):
        cells = row.split("&")
        if len(cells) < 3:
            continue
        name = re.sub(r"\\(midrule|toprule|bottomrule|addlinespace\[[^\]]*\])", "", cells[0]).strip()
        if name in FAMILY_ROW:
            rows.append((FAMILY_ROW[name], set(keys_in(cells[1])), set(keys_in(cells[2]))))
    return rows


def sort_sections(secs):
    def k(s):
        kind = 0 if s[:1].isdigit() else (1 if s.startswith("Table") else 2)
        return [kind] + [int(x) for x in re.findall(r"\d+", s)]
    return sorted(secs, key=k)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tex")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()

    locs, tables = parse(a.tex)
    papers = C.read_csv(C.DATA / "papers.csv")
    by_key = {p["citekey"]: p for p in papers}
    problems, notes = [], []

    for lab, raw in tables.items():
        for k in sorted(table_keys(raw)):
            if k not in by_key:
                problems.append(f"{TABLE_NAMES.get(lab, lab)}: {k} is not in papers.csv")

    cov = TABLE_NAMES.get("tab:coverage", "Coverage table")
    if "tab:coverage" in tables:
        for fam, algorithmic, agentic in coverage_rows(tables["tab:coverage"]):
            for col, keys in (("algorithmic", algorithmic), ("agentic", agentic)):
                for k in sorted(keys):
                    p = by_key.get(k)
                    if not p:
                        continue
                    fams = {p["family"]} | set(C.split(p["family_secondary"]))
                    if fam not in fams:
                        problems.append(f"{cov}: {k} is in the {fam} row but its families are {sorted(fams)}")
                    if p["role"] == "method" and p["line"] not in (col, "hybrid"):
                        problems.append(f"{cov}: {k} is in the {col} column but its line is {p['line']}")
                    if p["role"] != "method" or p["status"] != "included":
                        notes.append(f"{cov}: {k} is cited as {col} automation but is recorded as {p['role']}, {p['status'] or 'n/a'}")

    if "tabsurveycomp" in tables:
        want = table_keys(tables["tabsurveycomp"])
        have = {k for r in C.read_csv(C.DATA / "survey_table.csv") for k in C.split(r["citekeys"])}
        for k in sorted(want - have):
            problems.append(f"{TABLE_NAMES['tabsurveycomp']}: {k} is missing from survey_table.csv")
        for k in sorted(have - want):
            problems.append(f"survey_table.csv: {k} is not in {TABLE_NAMES['tabsurveycomp']}")

    if "tabbenchmarkcoverage" in tables:
        want = table_keys(tables["tabbenchmarkcoverage"])
        have = {k for r in C.read_csv(C.DATA / "resource_groups.csv") for k in C.split(r["citekeys"])}
        for k in sorted(want - have):
            problems.append(f"{TABLE_NAMES['tabbenchmarkcoverage']}: {k} is missing from resource_groups.csv")
        for k in sorted(have - want):
            problems.append(f"resource_groups.csv: {k} is not in {TABLE_NAMES['tabbenchmarkcoverage']}")

    evidence = C.read_csv(C.DATA / "evidence.csv")
    if "tabevidence" in tables:
        ev = TABLE_NAMES["tabevidence"]
        want = table_keys(tables["tabevidence"])
        have = {r["source"] for r in evidence}
        for k in sorted(want - have):
            problems.append(f"{ev}: {k} is missing from evidence.csv")
        for k in sorted(have - want):
            problems.append(f"evidence.csv: {k} is not in {ev}")
        lines = {}
        for r in evidence:
            lines.setdefault(r["source"], set()).add(r["line"])
        for k, ls in sorted(lines.items()):
            p = by_key.get(k)
            if p and len(ls) == 1 and p["line"] not in ls:
                problems.append(f"{ev}: {k} is listed as {next(iter(ls))} but its line is {p['line']}")
            if p and len(ls) > 1:
                notes.append(f"{ev}: {k} reports rows for several lines ({', '.join(sorted(ls))}); its record line is {p['line']}")
    for r in evidence + C.read_csv(C.DATA / "operating_points.csv"):
        if r["source"] not in locs:
            problems.append(f"{r['source']} is used in data/ but not cited in the manuscript")

    cited = set(locs)
    unregistered = sorted(cited - set(by_key))
    uncited = sorted(p["citekey"] for p in papers if p["role"] == "method" and p["status"] == "included" and p["citekey"] not in cited)

    print(f"Manuscript cites {len(cited)} keys; {len(unregistered)} are not in papers.csv.")
    if unregistered:
        print("  not in papers.csv: " + ", ".join(unregistered))
    print(f"{len(uncited)} included methods are not cited in the manuscript.")
    if uncited:
        print("  " + ", ".join(uncited))
    for n in notes:
        print("NOTE " + n)
    for p in problems:
        print("PROBLEM " + p)

    if a.write:
        for p in papers:
            k = p["citekey"]
            p["in_paper"] = "yes" if k in cited else "no"
            p["paper_sections"] = ";".join(sort_sections(locs.get(k, [])))
        C.write_csv(C.DATA / "papers.csv", C.PAPER_FIELDS, papers)
        print("Updated in_paper and paper_sections in data/papers.csv.")

    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
