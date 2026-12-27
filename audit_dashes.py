"""Fails loudly if any dash the user forbids appears in shipped files.

Runs on every build (imported at the end of build_site.py). Exit code 1 means
do not ship. False positives already excluded: CSS custom properties (--tw-*)
and Python comment rules (----), neither of which reaches rendered text.
"""
import pathlib
import re
import sys

BAD_CHARS = {
    "\u2014": "EM DASH",
    "\u2013": "EN DASH",
    "\u2015": "HORIZONTAL BAR",
    "\u2212": "MINUS SIGN",
    "\u2012": "FIGURE DASH",
}
BAD_ENTITIES = {"&mdash;": "&mdash; entity", "&ndash;": "&ndash; entity"}
SPACED_HYPHENS = re.compile(r"\s--\s")

EXTENSIONS = {".html", ".css", ".js", ".svg", ".txt", ".md", ".json"}
SKIP_DIRS = {".git", "reference", "__pycache__"}
SKIP_FILES = {"audit_dashes.py", "patch_credit.py", "build_site.py"}


def scan(root="."):
    hits = []
    for path in sorted(pathlib.Path(root).rglob("*")):
        if not path.is_file() or path.suffix.lower() not in EXTENSIONS:
            continue
        if SKIP_DIRS & set(path.parts) or path.name in SKIP_FILES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for token, label in BAD_CHARS.items():
                if token in line:
                    hits.append((path, lineno, line.index(token) + 1, label, line.strip()))
            for token, label in BAD_ENTITIES.items():
                if token in line:
                    hits.append((path, lineno, line.index(token) + 1, label, line.strip()))
            if SPACED_HYPHENS.search(line):
                hits.append((path, lineno, 1, "spaced double hyphen", line.strip()))
    return hits


def main():
    hits = scan()
    for path, lineno, col, label, snippet in hits:
        print("%s:%d:%d  %s  ... %s ..." % (path, lineno, col, label, snippet[:100]))
    print("Dash audit: %d hit(s)" % len(hits))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
