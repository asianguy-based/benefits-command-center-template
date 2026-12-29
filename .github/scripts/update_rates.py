#!/usr/bin/env python3
"""Reads the public rate tables on VA.gov and writes them to rates.json.

Military Benefits Command Center, by Jeffrey McConnell, SFC (Retired), US Army. CC BY 4.0.
Standard library only. If anything on a page isn't what this expects, it stops and leaves rates.json alone.
Usage: python3 update_rates.py rates.json [folder with saved pages, for testing]
"""
import datetime, json, os, re, sys, time, urllib.request
from html.parser import HTMLParser

BASE = "https://www.va.gov/"
PAGES = {
    "pay": "disability/compensation-rates/veteran-rates/",
    "smc": "disability/compensation-rates/special-monthly-compensation-rates/",
    "dic": "family-and-caregiver-benefits/survivor-compensation/dependency-indemnity-compensation/survivor-rates/",
    "dea": "family-and-caregiver-benefits/education-and-careers/dependents-education-assistance/rates/",
}
ROWS = ["alone", "spouse", "spouse1parent", "spouse2parents", "alone1parent", "alone2parents"]
VOID = set("area base br col embed hr img input link meta source track wbr".split())
MONTHS = "January February March April May June July August September October November December".split()


class Page(HTMLParser):
    """Collects each table as rows of cell text, plus the text of the page."""

    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.tables, self.text, self.stack, self.skip = [], [], [], 0
        self.feed(html)
        self.text = re.sub(r"\s+", " ", " ".join(self.text))

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        self.skip += tag in ("script", "style")
        if tag in ("va-table", "table"):
            self.tables.append([])
        elif tag in ("va-table-row", "tr") and self.tables:
            self.tables[-1].append([])
        elif self.stack and self.stack[-1] in ("va-table-row", "tr") and self.tables and self.tables[-1]:
            self.tables[-1][-1].append("")
        self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.stack:
            while self.stack:
                t = self.stack.pop()
                self.skip -= t in ("script", "style")
                if t == tag:
                    break

    def handle_data(self, data):
        if self.skip:
            return
        self.text.append(data)
        if ("va-table-row" in self.stack or "tr" in self.stack) and self.tables and self.tables[-1] and self.tables[-1][-1]:
            self.tables[-1][-1][-1] += data


def need(ok, why):
    if not ok:
        raise SystemExit("Stopped, nothing changed: " + why)


def number(s):
    m = re.search(r"\d[\d,]*(?:\.\d+)?", s)
    need(m, "expected an amount, got %r" % s[:60])
    return round(float(m.group().replace(",", "")), 2)


def household(label):
    """'With 1 child, spouse, and 2 parents' -> ('oneChild', 'spouse2parents'), or None for other rows."""
    t = re.sub(r"\([^)]*\)", " ", label).lower()
    if "additional" in t or "receiving" in t or not re.search(r"alone|with ", t):
        return None
    parents = re.search(r"([12]) parents?", t)
    name = ("spouse" if "spouse" in t else "alone") + (parents.group(1) + ("parent" if parents.group(1) == "1" else "parents") if parents else "")
    return ("oneChild" if "child" in t else "noChild"), name


def start_date(page, name):
    m = re.search(r"[Ee]ffective\s+(%s)\s+(\d{1,2}),\s+(\d{4})" % "|".join(MONTHS), page.text)
    need(m, "no effective date on the %s page" % name)
    return datetime.date(int(m.group(3)), MONTHS.index(m.group(1)) + 1, int(m.group(2))).isoformat()


def read(pages):
    pay, smc, dic, dea = (pages[k] for k in ("pay", "smc", "dic", "dea"))
    out = {"effective": start_date(pay, "disability pay"), "deaEffective": start_date(dea, "Chapter 35"), "checked": "",
           "low": {}, "noChild": {r: [None] * 8 for r in ROWS}, "oneChild": {r: [None] * 8 for r in ROWS},
           "eachMoreChild": [None] * 8, "eachSchoolChild": [None] * 8, "smcS": {"noChild": {}, "oneChild": {}}}
    dates = {out["effective"], start_date(smc, "SMC"), start_date(dic, "DIC")}
    if len(dates) > 1 and (datetime.date.today() - datetime.date.fromisoformat(max(dates))).days <= 30:
        print("Waiting. VA has updated some of its pages but not all of them yet.")
        raise SystemExit(0)
    need(len(dates) == 1, "the disability pay, SMC and DIC pages show different dates")

    def put(where, i, v):
        need(where[i] is None or where[i] == v, "two different amounts for the same rate")
        where[i] = v

    for table in pay.tables:
        cols = [re.match(r"\s*(\d+)%", c) for c in table[0][1:]] if table else []
        for row in table:
            m = re.fullmatch(r"\s*(10|20)%\s*", row[0]) if len(row) == 2 else None
            if m:
                out["low"][m.group(1)] = number(row[1])
        if not cols or not all(cols):
            continue
        for row in table[1:]:
            kind, label = household(row[0]), row[0].lower()
            for m, cell in zip(cols, row[1:]):
                i = int(m.group(1)) // 10 - 3
                if kind:
                    put(out[kind[0]][kind[1]], i, number(cell))
                elif "additional child under" in label:
                    put(out["eachMoreChild"], i, number(cell))
                elif "additional child over" in label:
                    put(out["eachSchoolChild"], i, number(cell))
    for table in smc.tables:
        head = [re.match(r"\s*SMC-S\b", c) is not None for c in table[0]] if table else []
        for row in table:
            if re.fullmatch(r"\s*SMC-K\s*", row[0]):
                out["smcK"] = number(row[1])
            if True in head and row is not table[0] and household(row[0]):
                kind, name = household(row[0])
                out["smcS"][kind][name] = number(row[head.index(True)])
    for table in dic.tables:
        for row in table:
            label, cell = row[0], row[-1]
            if "E-1" in label and "E-6" in label:
                if "Add" in cell:
                    out.setdefault("dicEightYear", number(cell))
                elif "Add" not in cell and "ncrease" not in cell:
                    out.setdefault("dic", number(cell))
            elif "children who are under 18" in label:
                out.setdefault("dicChild", number(cell))
    m = re.search(r"added monthly amount:\s*\$([\d,.]*\d)\s*for up to 2 years", dic.text)
    need(m, "no transitional benefit on the DIC page")
    out["dicFirstTwoYears"] = number(m.group(1))
    m = re.search(r"Full-time enrollment:\s*\$([\d,.]*\d)", dea.text)
    need(m, "no full-time rate on the Chapter 35 page")
    out["dea"] = number(m.group(1))
    return out


def leaves(d, path=""):
    if isinstance(d, dict):
        for k in d:
            yield from leaves(d[k], path + "." + k)
    elif isinstance(d, list):
        for i, v in enumerate(d):
            yield from leaves(v, "%s[%d]" % (path, i))
    else:
        yield path, d


def main(target, folder=None):
    pages = {}
    for k, url in PAGES.items():
        if folder:
            html = open("%s/%s.html" % (folder, k), encoding="utf-8").read()
        else:
            for wait in (0, 20, 60):
                time.sleep(wait)
                try:
                    req = urllib.request.Request(BASE + url, headers={"User-Agent": "benefits-command-center-template rate check"})
                    html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
                    break
                except OSError as e:
                    err = e
            else:
                raise SystemExit("Stopped, nothing changed: couldn't open the %s page (%s)" % (k, err))
        pages[k] = Page(html)
    new, old = read(pages), json.load(open(target, encoding="utf-8"))
    a, b = dict(leaves(new)), dict(leaves(old))
    need(set(a) == set(b), "figures missing or extra: %s" % sorted(set(a) ^ set(b))[:5])
    for k in b:
        if isinstance(b[k], (int, float)):
            need(a[k] is not None, "no figure for " + k)
            need(b[k] * 0.97 <= a[k] <= b[k] * 1.15, "%s went from %s to %s, which is too big a jump to trust" % (k, b[k], a[k]))
    need(new["effective"] >= old["effective"] and new["deaEffective"] >= old["deaEffective"], "VA.gov shows an older date than the file")
    # One exception: a law signed Dec 28, 2026 raises DIC by about 1 point more, back to Dec 1, 2026, so VA may post it under the same date.
    law = {".dic": (1775.0, 1780.0)} if new["effective"] == "2026-12-01" else {}
    # VA only changes these amounts together with the date, so a new amount under an old date is most likely a misread page.
    for k in b:
        dated = "deaEffective" if k == ".dea" else "effective"
        need(k[1:] in ("effective", "deaEffective", "checked") or a[k] == b[k] or new[dated] > old[dated] or (k in law and law[k][0] <= a[k] <= law[k][1]), "%s went from %s to %s but VA's date didn't change" % (k, b[k], a[k]))
    same = {**new, "checked": ""} == {**old, "checked": ""}
    today = datetime.date.today()
    # Same figures: only refresh the "checked" date, about once a month, so the history stays short.
    # That monthly save also keeps GitHub from switching the schedule off, which it does after 60 quiet days.
    if same and (today - datetime.date.fromisoformat(old["checked"])).days < (1 if os.environ.get("REFRESH") == "true" else 28):
        print("No change. Figures match VA.gov.")
        return
    new["checked"] = today.isoformat()
    with open(target, "w", encoding="utf-8") as f:
        f.write(re.sub(r"\[\s+([^\]]*?)\s+\]", lambda m: "[" + re.sub(r"\s+", " ", m.group(1)) + "]", json.dumps(new, indent=1)) + "\n")
    print("Checked date refreshed." if same else "New figures saved.")


if __name__ == "__main__":
    main(*sys.argv[1:])
