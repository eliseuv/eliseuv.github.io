r"""Copy each course's notes/ into content/notes/<slug>/, protecting its math.

Usage: sync_notes.py <slug>=<repo-root> ...

Zola's markdown pass runs before KaTeX sees the page and has no math mode, so
inside $...$ and $$...$$ it would turn \\ into \, drop the backslash of \{ \, \|,
and read *...* as emphasis. Rather than impose authoring rules on the notes
(which would then only be wrong on the site), every ASCII punctuation character
inside a math span is backslash-escaped here: CommonMark turns each `\<punct>`
back into the literal character, so the HTML carries the math exactly as
written, and the notes stay plain markdown.
"""

import shutil
import string
import subprocess
import sys
from pathlib import Path

CONTENT_NOTES = Path("content/notes")
PUNCTUATION = set(string.punctuation)


def escape_math(math: str) -> str:
    return "".join("\\" + ch if ch in PUNCTUATION else ch for ch in math)


def protect_inline(text: str) -> str:
    """Escape math spans in text that contains no fenced code blocks."""
    out = []
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch == "`":
            run = len(text[i:]) - len(text[i:].lstrip("`"))
            fence = "`" * run
            end = text.find(fence, i + run)
            if end == -1:
                out.append(fence)
                i += run
            else:
                out.append(text[i : end + run])
                i = end + run
        elif text.startswith("\\$", i):
            # A literal dollar must not share a text node with another one, or
            # KaTeX's auto-render pairs them into a math span.
            out.append("<span>$</span>")
            i += 2
        elif ch == "\\" and i + 1 < n:
            out.append(text[i : i + 2])
            i += 2
        elif text.startswith("$$", i):
            end = text.find("$$", i + 2)
            if end == -1:
                out.append(text[i:])
                break
            out.append("$$" + escape_math(text[i + 2 : end]) + "$$")
            i = end + 2
        elif ch == "$":
            end = i + 1
            while end < n and text[end] not in "$\n":
                end += 2 if text[end] == "\\" else 1
            if end < n and text[end] == "$" and end > i + 1:
                out.append("$" + escape_math(text[i + 1 : end]) + "$")
                i = end + 1
            else:
                out.append(ch)
                i += 1
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def protect_markdown(source: str) -> str:
    lines = source.splitlines(keepends=True)
    front_matter = []
    if lines and lines[0].strip() == "+++":
        closing = next(
            (k for k in range(1, len(lines)) if lines[k].strip() == "+++"), None
        )
        if closing is not None:
            front_matter, lines = lines[: closing + 1], lines[closing + 1 :]

    out, prose, fence = [], [], None
    for line in lines:
        marker = line.lstrip(" ")[:3]
        is_fence = len(line) - len(line.lstrip(" ")) <= 3 and marker in ("```", "~~~")
        if fence is None and is_fence:
            out.append(protect_inline("".join(prose)))
            prose, fence = [], marker
            out.append(line)
        elif fence is not None:
            out.append(line)
            if is_fence and marker == fence:
                fence = None
        else:
            prose.append(line)
    out.append(protect_inline("".join(prose)))
    return "".join(front_matter) + "".join(out)


def sync(slug: str, repo_root: Path) -> None:
    source = repo_root / "notes"
    destination = CONTENT_NOTES / slug
    if destination.exists():
        # Only a directory this script owns may be replaced: it must be gitignored.
        ignored = subprocess.run(["git", "check-ignore", "-q", str(destination)])
        if ignored.returncode != 0:
            sys.exit(f"refusing to replace {destination}: it is not gitignored")
        shutil.rmtree(destination)
    if not source.is_dir():
        print(f"{slug}: {source} has no notes yet, skipping")
        return
    # Sources come from the read-only Nix store, and copytree keeps modes: copy
    # contents only, and reopen the directories, so the copy can be rewritten
    # below and removed by the next sync.
    shutil.copytree(source, destination, copy_function=shutil.copyfile)
    for directory in [destination, *destination.rglob("*")]:
        if directory.is_dir():
            directory.chmod(0o755)
    for page in destination.rglob("*.md"):
        page.write_text(protect_markdown(page.read_text()))
    print(f"{slug}: synced {source} -> {destination}")


def main(arguments: list[str]) -> None:
    for argument in arguments:
        slug, separator, root = argument.partition("=")
        if not separator or not slug or not root:
            sys.exit(f"expected <slug>=<repo-root>, got {argument!r}")
        sync(slug, Path(root).expanduser())


if __name__ == "__main__":
    main(sys.argv[1:])
