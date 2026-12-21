"""Rename the study's public name everywhere it is shown: site, films' sources, README, register.

    python3 -I scripts/rename_study.py --name "Format Parity"            # dry run: what would change
    python3 -I scripts/rename_study.py --name "Format Parity" --apply    # write the changes

Options: --slug (repo name, file names, storage keys; default: the name in lower case with hyphens),
--cli (the command shown, default: the name in lower case, no spaces), --spoken (how the narrator says the name,
default: the name), --spoken-cli (how the narrator says the command, default: the name in lower case).

What is NOT renamed, on purpose: the frozen pre-registration and ledger, the Python package and module paths
(src/samebits, samebits.proxy ...), the claims schema id and data keys, environment variables, model and cache
folders, run records. The old command `samebits` keeps working; --apply adds the new one as an alias in
pyproject.toml. Film renders (build/, hyperframes/) are not edited: re-run voice, video, audio, check, render.
"""
from __future__ import annotations

import argparse
import difflib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OLD = "samebits"
REPO_OWNER = "github.com/adarshmishra0004/"

# Code identifiers and local paths that keep the old name (checked before any rule runs).
PROTECT = [
    "samebits-claims/1", "samebits_inputs_sha256", "samebits_score_version", "src/samebits", "samebits/analysis",
    "samebits/bench", "samebits.proxy", "samebits.cli", "samebits.parity", "samebits.fixtures", "llm-models/samebits",
    ".samebits_revision", "samebits-video", "SAMEBITS_", "samebits/CLAUDE.md", "samebits-proxy", "samebits-parity",
]
SUBCOMMANDS = "verify|run|replay|proxy|analyze|score|ctx-report"

SITE = ["site/publication/*.html", "site/publication/assets/*.js", "site/publication/assets/*.css",
        "site/publication/tools/og-card.html", "site/publication/tools/serve.mjs"]
FILMS = ["video/*/scenes.py", "video/*/SCRIPT.md", "video/*/STORYBOARD.md", "video/*/BRIEF.md", "video/*/teaser.py",
         "video/starthere.py", "video/series.py", "video/v1-hook/tools/make_video.py",
         "video/v1-hook/tools/make_storyboard.py", "video/v1-hook/tools/make_voice.py",
         "video/v1-hook/tools/make_audio.py", "video/kit/site.py", "video/README.md", "video/brand.md",
         "video/glossary.md", "video/claims-register.csv"]


def cap(s: str) -> str:
    return s[:1].upper() + s[1:]


def protect(text: str) -> tuple[str, list[str]]:
    keep: list[str] = []
    for tok in PROTECT:
        if tok in text:
            keep.append(tok)
            text = text.replace(tok, f"\x00{len(keep) - 1}\x00")
    return text, keep


def unprotect(text: str, keep: list[str]) -> str:
    return re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m.group(1))], text)


def rules(a: argparse.Namespace, films: bool) -> list[tuple[str, str]]:
    r = [
        (re.escape(REPO_OWNER + OLD) + r"\b", REPO_OWNER + a.slug),
        (r"\bcd samebits\b", f"cd {a.slug}"),
        (rf"\bsamebits ({SUBCOMMANDS})\b", rf"{a.cli} \1"),
        (r"\bsamebits:guess\b", f"{a.slug}:guess"),
        (r"\bsamebits-", f"{a.slug}-"),
    ]
    if films:
        r += [
            (r'\("same bits", "samebits"\)', f'("{a.spoken_cli} verify", "{a.cli} verify")'),
            (r'\("Same bits verify", "samebits verify"\)', f'("{cap(a.spoken_cli)} verify", "{a.cli} verify")'),
            (r'"same bits" for samebits', f'"{a.spoken}" for {a.name}'),
            (r'"same bits verify" is shown as samebits verify', f'"{a.spoken_cli} verify" is shown as {a.cli} verify'),
            (r"\b(This (?:is|was)) same bits\b", rf"\1 {a.spoken}"),
            (r"\bis same bits\"", f'is {a.spoken}"'),
            (r"\bsame bits verify\b", f"{a.spoken_cli} verify"),
            (r"\bSame bits verify\b", f"{cap(a.spoken_cli)} verify"),
        ]
    r += [
        (r"\bSAMEBITS\b", a.name.upper()),
        (r"\bsamebits\b", a.name),
    ]
    return r


def rewrite(text: str, rs: list[tuple[str, str]]) -> str:
    text, keep = protect(text)
    for pat, rep in rs:
        text = re.sub(pat, rep, text)
    return unprotect(text, keep)


NAME_ROW = """        <tr><th>Name</th><td>During the study this project was called “samebits”. The frozen pre-registration and the
          code still use that name, and the command <code>samebits</code> still works. It has no link to SameBits
          (samebits.com).</td></tr>
"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--name", required=True)
    ap.add_argument("--slug")
    ap.add_argument("--cli")
    ap.add_argument("--spoken")
    ap.add_argument("--spoken-cli")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    a.slug = a.slug or re.sub(r"[^a-z0-9]+", "-", a.name.lower()).strip("-")
    a.cli = a.cli or re.sub(r"[^a-z0-9]+", "", a.name.lower())
    a.spoken = a.spoken or a.name
    a.spoken_cli = a.spoken_cli or a.name.lower()
    if a.slug == OLD or a.cli == OLD:
        sys.exit("the new name must differ from samebits")

    changes: list[tuple[Path, str, str]] = []
    for group, films in ((SITE, False), (FILMS, True)):
        rs = rules(a, films)
        for pattern in group:
            for p in sorted(ROOT.glob(pattern)):
                old = p.read_text(encoding="utf-8")
                new = rewrite(old, rs)
                if p.name == "report.html" and new != old and "<tr><th>Name</th>" not in new:
                    new = new.replace("        <tr><th>Licence</th>", NAME_ROW + "        <tr><th>Licence</th>", 1)
                if new != old:
                    changes.append((p, old, new))

    # README: the title, the top section's command and links; the technical sections keep code identifiers.
    p = ROOT / "README.md"
    old = p.read_text(encoding="utf-8")
    head, sep, rest = old.partition("## How it stays fair")
    head = re.sub(r"\A# samebits\b", f"# {a.name}", head)
    head = re.sub(rf"\bsamebits ({SUBCOMMANDS})\b", rf"{a.cli} \1", head)
    head = head.replace(REPO_OWNER + OLD, REPO_OWNER + a.slug)
    if "was called" not in head:
        head = head.rstrip("\n") + (f"\n\n*During the study this project was called samebits; the pre-registration and the code"
                                    f" still use that name, and `samebits` still works as a command. It has no link to SameBits"
                                    f" (samebits.com).*\n\n")
    new = head + sep + rest
    if new != old:
        changes.append((p, old, new))

    p = ROOT / "pyproject.toml"
    old = p.read_text(encoding="utf-8")
    line = f'{a.cli} = "samebits.cli:main"\n'
    if line not in old:
        changes.append((p, old, old.replace('samebits = "samebits.cli:main"\n', 'samebits = "samebits.cli:main"\n' + line)))

    report = []
    for p, old, new in changes:
        d = list(difflib.unified_diff(old.splitlines(), new.splitlines(), str(p.relative_to(ROOT)), str(p.relative_to(ROOT)), n=0, lineterm=""))
        report += d
        n = sum(1 for x in d if x.startswith("+") and not x.startswith("+++"))
        print(f"{n:4d} lines  {p.relative_to(ROOT)}")
    left = []
    for p, _old, new in changes:
        for m in re.finditer(r"(?i)same ?bits", new):
            ctx = new[max(0, m.start() - 30):m.end() + 30].replace("\n", " ")
            if not any(t in ctx for t in PROTECT) and "SameBits" not in ctx and "was called" not in ctx:
                left.append(f"{p.relative_to(ROOT)}: …{ctx}…")
    out = ROOT / "release" / "rename.diff"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"\n{len(changes)} files; full diff in {out.relative_to(ROOT)}")
    print(f"name={a.name!r} slug={a.slug!r} cli={a.cli!r} spoken={a.spoken!r} spoken_cli={a.spoken_cli!r}")
    if left:
        print("\nOld name still showing (check each is meant to stay):")
        for x in left[:40]:
            print("  " + x)
    if a.apply:
        for p, _old, new in changes:
            p.write_text(new, encoding="utf-8")
        print("\napplied. Next: regenerate tools/og.png; re-run voice, video, audio, check, render for every film;"
              " node tools/make_media.mjs; node tools/check_claims.mjs; rename the GitHub repo (needs the user's OK).")
    else:
        print("\ndry run: nothing written (add --apply)")


if __name__ == "__main__":
    main()
