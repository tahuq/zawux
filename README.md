# zawux

zawux exists because currency place on locale identifiers kept going wrong in our scripts.

Currency place checks for locale identifiers (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Quick start

```sh
python -m zawux sample.locale
```

From code:

```python
from main import run

code = run(["--json", "sample.locale"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## The problem

What goes wrong in practice: fallback chains decide what a user sees when a translation is missing; and separately, plural rules vary: some languages have six plural forms.

## Setup

```sh
pip install git+https://github.com/tahuq/zawux
```

Zero dependencies; requires Python 3.10 or newer.

## Checks

- Script subtags like zh-Hant matter more than region for Chinese.
- BCP 47 tags use hyphens while POSIX locales use underscores.
- Number formatting swaps comma and period between locales.
- Sorting order depends on locale, not on code point order.

## Command-line options

| Option | Effect |
|---|---|
| `--no-output` | only the exit status matters |
| `--apply` | write fixes to a new file |
| `--json` | emit a JSON array of findings |
| `--first N` | check only the first N locales |

## Not supported

No automatic repair of broken locales; they are listed instead.

## Common questions

**CI friendly?**
Yes; exit status plus optional JSON.

**Does it touch the original locale identifiers?**
Never. Fixes, if requested, go to a new file.


## Reporting issues

Pull requests should add a test that fails before the fix.

## Reference

Fallback chains decide what a user sees when a translation is missing. Plural rules vary: some languages have six plural forms. Script subtags like zh-Hant matter more than region for Chinese. BCP 47 tags use hyphens while POSIX locales use underscores. Number formatting swaps comma and period between locales. Sorting order depends on locale, not on code point order.

## Example run

```
[OK] zawux locale=1 fallback chains decide what a user sees when a translation i
[FIXABLE] zawux locale=2 plural rules vary: some languages have six plural forms
[OK] zawux locale=3 script subtags like zh-Hant matter more than region for Chin
[WARN] zawux locale=4 BCP 47 tags use hyphens while POSIX locales use underscores
[FIXABLE] zawux locale=5 number formatting swaps comma and period between locales
[WARN] zawux locale=6 sorting order depends on locale, not on code point order
[WARN] zawux locale=7 fallback chains decide what a user sees when a translation i
[WARN] zawux locale=8 plural rules vary: some languages have six plural forms
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Unclear input is flagged rather than interpreted. Fails closed; options open it up. Stable ordering of results.

## Releases

- No release yet.
