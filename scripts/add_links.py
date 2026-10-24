#!/usr/bin/env python3
"""Fill identifiers in data/papers.csv from a BibTeX file and export a public bib.

    python scripts/add_links.py --bib path/to/ref.bib            fill empty doi, arxiv, url
    python scripts/add_links.py --bib path/to/ref.bib --titles   also take titles from the bib
    python scripts/add_links.py --bib path/to/ref.bib --years    also take years from the bib

The source bib is only read. data/references.bib is written with the entries
of papers.csv and a whitelist of standard fields, so local file paths,
abstracts and personal notes never enter the repository.
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

KEEP = ["author", "editor", "title", "booktitle", "journal", "volume", "number",
        "pages", "year", "publisher", "address", "edition", "series", "school",
        "institution", "organization", "howpublished", "doi", "url", "eprint",
        "archiveprefix", "primaryclass"]


def parse_bib(text):
    entries, i = {}, 0
    while True:
        m = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,").search(text, i)
        if not m:
            break
        kind, key = m.group(1).lower(), m.group(2)
        j, depth = m.end(), 1
        while j < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
        body = text[m.end(): j - 1]
        i = j
        if kind in ("comment", "string", "preamble"):
            continue
        fields, k = {}, 0
        while k < len(body):
            fm = re.compile(r"\s*([A-Za-z_\-]+)\s*=\s*").match(body, k)
            if not fm:
                break
            name, k = fm.group(1).lower(), fm.end()
            if k < len(body) and body[k] == "{":
                d, s = 1, k + 1
                k += 1
                while k < len(body) and d:
                    d += {"{": 1, "}": -1}.get(body[k], 0)
                    k += 1
                val = body[s: k - 1]
            elif k < len(body) and body[k] == '"':
                s = k + 1
                k = body.index('"', s) + 1
                val = body[s: k - 1]
            else:
                vm = re.compile(r"[^,]*").match(body, k)
                val, k = vm.group(0).strip(), vm.end()
            fields[name] = val.strip()
            cm = re.compile(r"\s*,?").match(body, k)
            k = cm.end()
        if key in entries:
            print(f"WARN  duplicate bib key {key}; keeping the first entry")
            continue
        entries[key] = (kind, fields)
    return entries


def identifiers(f):
    doi = f.get("doi", "").strip()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)
    arxiv = ""
    if f.get("archiveprefix", "").lower() == "arxiv" and f.get("eprint"):
        arxiv = f["eprint"]
    for src in (f.get("url", ""), f.get("journal", ""), f.get("eprint", "")):
        m = re.search(r"(?:arxiv\.org/(?:abs|pdf)/|arXiv:)(\d{4}\.\d{4,5})", src)
        if m and not arxiv:
            arxiv = m.group(1)
    url = f.get("url", "").strip()
    if url and (arxiv and "arxiv.org" in url or doi and "doi.org" in url):
        url = ""
    return doi, arxiv, url


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bib", required=True)
    ap.add_argument("--titles", action="store_true")
    ap.add_argument("--years", action="store_true")
    a = ap.parse_args()
    bib = parse_bib(Path(a.bib).read_text(encoding="utf-8"))
    papers = C.read_csv(C.DATA / "papers.csv")
    filled, missing, year_diff = 0, [], []
    for p in papers:
        e = bib.get(p["citekey"])
        if not e:
            missing.append(p["citekey"])
            continue
        f = e[1]
        doi, arxiv, url = identifiers(f)
        before = (p["doi"], p["arxiv"], p["url"])
        p["doi"] = p["doi"] or doi
        p["arxiv"] = p["arxiv"] or arxiv
        p["url"] = p["url"] or url
        if (p["doi"], p["arxiv"], p["url"]) != before:
            filled += 1
        if a.titles and f.get("title"):
            p["title"] = C.detex(f["title"]).rstrip(".")
        y = re.sub(r"\D", "", f.get("year", ""))[:4]
        if y and y != p["year"]:
            if a.years:
                p["year"] = y
            else:
                year_diff.append(f"{p['citekey']}: csv {p['year'] or '-'} bib {y}")
    C.write_csv(C.DATA / "papers.csv", C.PAPER_FIELDS, papers)

    out = []
    for p in papers:
        if p["citekey"] not in bib:
            continue
        kind, f = bib[p["citekey"]]
        f = dict(f)
        # Keep the curated capitalization of the record when the bib title
        # only differs in case, and add identifiers found for the record.
        bib_title = C.detex(f.get("title", "")).rstrip(".")
        if p["title"] and bib_title.lower() == p["title"].lower() and bib_title != p["title"]:
            f["title"] = "{" + p["title"] + "}"
        if p["doi"] and not f.get("doi"):
            f["doi"] = p["doi"]
        if p["arxiv"] and not f.get("eprint"):
            f["eprint"], f["archiveprefix"] = p["arxiv"], "arXiv"
        if p["url"] and not f.get("url"):
            f["url"] = p["url"]
        lines = [f"@{kind}{{{p['citekey']},"]
        for name in KEEP:
            if f.get(name):
                val = f[name]
                if name == "doi":
                    val = re.sub(r"^https?://(dx\.)?doi\.org/", "", val.strip())
                key = "archivePrefix" if name == "archiveprefix" else name
                lines.append(f"  {key} = {{{val}}},")
        lines[-1] = lines[-1].rstrip(",")
        lines.append("}")
        out.append("\n".join(lines))
    (C.DATA / "references.bib").write_text("\n\n".join(out) + "\n", encoding="utf-8")

    with_link = sum(bool(C.link(p)) for p in papers)
    print(f"Filled identifiers for {filled} records; {with_link}/{len(papers)} now have a link.")
    print(f"Wrote data/references.bib with {len(out)} entries.")
    if missing:
        print(f"{len(missing)} records are not in the bib: " + ", ".join(missing))
    if year_diff:
        print(f"{len(year_diff)} years differ (rerun with --years to take the bib value):")
        for x in year_diff:
            print("   " + x)


if __name__ == "__main__":
    main()
