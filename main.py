"""Currency place checks for locale identifiers (python, single file, no dependencies)"""
import sys

import re

TAG = re.compile(r"^([A-Za-z]{2,3})(?:[-_][A-Za-z]{4})?(?:[-_]([A-Za-z]{2}|\d{3}))?$")
# Where the currency symbol goes for a region's default currency format.
PLACEMENT = {
    "US": "before", "GB": "before", "JP": "before", "CN": "before", "IN": "before",
    "BR": "before", "CH": "before", "NL": "before", "MX": "before", "CA": "before",
    "DE": "after", "FR": "after", "ES": "after", "IT": "after", "SE": "after",
    "PL": "after", "FI": "after", "PT": "after", "RU": "after", "CZ": "after",
}


def placement(tag):
    """Return (symbol position or None, problem or None)."""
    match = TAG.match(tag)
    if not match:
        return None, ("syntax", "not a language[-Script][-REGION] tag")
    region = match.group(2)
    if region is None:
        return None, ("region", "no region subtag, so the currency format is ambiguous")
    if region.upper() not in PLACEMENT:
        return None, ("unknown", f"no placement rule recorded for region {region.upper()}")
    return PLACEMENT[region.upper()], None


def check(items):
    findings = []
    for idx, item in enumerate(items, 1):
        _, problem = placement(item)
        if problem:
            findings.append((idx, item) + problem)
    return findings


def read_items(text: str) -> list[str]:
    items = []
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith(('#',)):
            items.append(line)
    return items


def run(args: list[str]) -> int:
    path = None
    from_stdin = False
    i = 0
    while i < len(args):
        arg = args[i]
        if arg in ("--from-stdin", "-"):
            from_stdin = True
        elif arg.startswith("-"):
            print(f"zawux: unknown option {arg}", file=sys.stderr)
            return 2
        else:
            path = arg
        i += 1
    try:
        if from_stdin:
            text = sys.stdin.read()
        elif path is not None:
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
        else:
            print("zawux: give a file or --from-stdin", file=sys.stderr)
            return 2
    except (OSError, UnicodeDecodeError) as exc:
        print(f"zawux: cannot read input: {exc}", file=sys.stderr)
        return 2
    items = read_items(text)
    findings = check(items)
    findings.sort(key=lambda f: (f[0], f[2]))
    if findings:
        for idx, value, kind, message in findings:
            print(f"zawux: locale {idx}: [{kind}] {message} ({value})")
    else:
        print(f"zawux: {len(items)} locales ok")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
