"""Checks for roadmap-pages. Run from the repo root: python3 scripts/check_roadmap_pages.py

Each check maps to a done-when line in the roadmap-pages scope note.
Approved text: the owner-approved Socialists roadmap of January 1, 2027.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

APPROVED_LINES = [
    "Socialists — product roadmap",
    "Your blog, your website and the news feeds you follow become social media posts you approve by email, and they go out for you.",
    "You have things worth sharing: your own blog and website updates, and news from the sources you follow. But they never make it to social media. There's no time to rewrite them, and hiring someone costs hundreds a month.",
    "New content from your blog, your website or any RSS feed you choose arrives in your inbox as a ready-to-go social post in your voice. Reply APPROVE and it's published. You stay in control of every word.",
    "owner-run small businesses, entrepreneurs and small agencies that need to stay visible on social media but can't hire someone to do it.",
    "Drafts from your blog, website and feeds",
    "Approve by replying to an email",
    "Posted on X for you",
    "Your team in one place",
    "Straight into Go High Level",
    "We're working on sending each approved post into your Go High Level account as a draft, so there's nothing to copy by hand.",
    "Instagram",
    "A content calendar",
    "Posts with your images",
    "Review on your phone",
    "Try it yourself",
    "Have content that never makes it to social media?",
    "Book a Free Discovery Call",
]

FOOTERS = ["index.html", "_layouts/default.html", "privacy.html", "terms.html", "demo.html"]


def read(path):
    full = os.path.join(ROOT, path)
    if not os.path.exists(full):
        return None
    with open(full, encoding="utf-8") as f:
        return f.read()


def text_of(html):
    html = re.sub(r"<style.*?</style>", " ", html, flags=re.S)
    html = re.sub(r"<[^>]+>", " ", html)
    html = html.replace("&#39;", "'").replace("&amp;", "&").replace("&rsquo;", "'")
    return re.sub(r"\s+", " ", html)


def main():
    fails = []

    index = read("roadmap/index.html")
    if index is None:
        fails.append("1. roadmap/index.html is missing")
    else:
        if 'href="/roadmap/socialists/"' not in index:
            fails.append("1. index does not link to /roadmap/socialists/")
        if "Missed-call text-back" not in index or "coming soon" not in index.lower():
            fails.append("1. index does not list missed-call text-back as coming soon")

    page = read("roadmap/socialists/index.html")
    if page is None:
        fails.append("2. roadmap/socialists/index.html is missing")
    else:
        body = text_of(page)
        for line in APPROVED_LINES:
            if line not in body:
                fails.append("2. approved line missing: " + line[:60])
        if "DRAFT" in page:
            fails.append("2. page still carries a DRAFT mark")
        if 'href="/assets/downloads/socialists-roadmap-20270101.pdf"' not in page:
            fails.append("2. no Download PDF link")
        if "cal.com/alza-unit-wz3opc/30min" not in page:
            fails.append("2. no booking link")

    pdf = os.path.join(ROOT, "assets/downloads/socialists-roadmap-20270101.pdf")
    if not os.path.exists(pdf):
        fails.append("3. PDF is missing")
    else:
        with open(pdf, "rb") as f:
            data = f.read()
        if b"/Count 1" not in data:
            fails.append("3. PDF is not exactly one page")

    for f in FOOTERS:
        html = read(f) or ""
        if 'href="/roadmap/">Product roadmaps</a>' not in html:
            fails.append("4. no Product roadmaps footer link in " + f)

    for f in fails:
        print("FAIL", f)
    print("%d checks failed" % len(fails) if fails else "all roadmap-pages checks pass")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
