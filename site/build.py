"""Build the five static pages from src/layout.html + src/pages/*.html.
Each page file starts with header lines `key: value` then a blank line, then body HTML.
Run: python3 site/build.py
"""
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
NAV = [("index.html", "Home"), ("services.html", "Services"), ("how-we-work.html", "How We Work"),
       ("about.html", "About XLA")]

def nav_html(current):
    items = [f'<a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a>' for href, label in NAV]
    cur = ' aria-current="page"' if current == "contact.html" else ""
    items.append(f'<a class="btn" href="contact.html"{cur}>Free consultation</a>')
    return "\n        ".join(items)

def main():
    layout = (SRC / "layout.html").read_text()
    for page in sorted((SRC / "pages").glob("*.html")):
        head, body = page.read_text().split("\n\n", 1)
        meta = dict(line.split(": ", 1) for line in head.splitlines())
        out = (layout.replace("{{title}}", meta["title"])
                     .replace("{{description}}", meta["description"])
                     .replace("{{head}}", meta.get("head", ""))
                     .replace("{{nav}}", nav_html(page.name))
                     .replace("{{body}}", body.strip()))
        (ROOT / page.name).write_text(out)
        print("built", page.name)

if __name__ == "__main__":
    main()
