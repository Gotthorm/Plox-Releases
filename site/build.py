#!/usr/bin/env python3
"""Builds the Plox download page: index.html, version.txt and SHA256SUMS beside the files.

    build.py --version 5.0.3 --changelog CHANGELOG.md --site _site

_site must already hold the release's files (Plox-<version>-<platform>.<ext>).
"""

import argparse
import hashlib
import html
import re
import sys
from pathlib import Path

PLATFORMS = [
    ("windows-x64.zip", "Windows", "Windows 10 and 11, 64-bit. Unzip and run plox_slint.exe."),
    ("macos-arm64.zip", "macOS", "Macs with Apple silicon. Unzip and open plox_slint.app."),
    ("android-arm64.apk", "Android", "Phones and tablets. Open the file to install it."),
    ("ios-arm64.ipa", "iPhone and iPad", "Signed ad hoc: install it with a sideloading tool."),
]

CONTACT = "plox.admin@gmail.com"


def Inline(text: str) -> str:
    """Markdown's `code` and [text](url) within a line; everything else escaped."""
    out = []
    pos = 0
    for match in re.finditer(r"`([^`]+)`|\[([^\]]+)\]\(([^)\s]+)\)", text):
        out.append(html.escape(text[pos:match.start()]))
        if match.group(1) is not None:
            out.append(f"<code>{html.escape(match.group(1))}</code>")
        else:
            out.append(f'<a href="{html.escape(match.group(3))}">{html.escape(match.group(2))}</a>')
        pos = match.end()
    out.append(html.escape(text[pos:]))
    return "".join(out)


def Changelog(markdown: str) -> str:
    """The version sections of CHANGELOG.md (headings, paragraphs and bullet lists) as HTML."""
    sections = re.split(r"^## ", markdown, flags=re.MULTILINE)[1:]
    out = []
    for section in sections:
        heading, _, body = section.partition("\n")
        match = re.fullmatch(r"\[([^\]]+)\]\s*-\s*(.+)", heading.strip())
        title = f"{match.group(1)} · {match.group(2)}" if match else heading.strip()
        out.append(f"<h3>{Inline(title)}</h3>")
        blocks = re.split(r"\n\s*\n", body.strip())
        for block in blocks:
            lines = block.split("\n")
            if lines[0].startswith("- "):
                items = []
                for line in lines:
                    if line.startswith("- "):
                        items.append(line[2:].strip())
                    elif items:
                        items[-1] += " " + line.strip()
                out.append("<ul>" + "".join(f"<li>{Inline(item)}</li>" for item in items) + "</ul>")
            elif block.strip():
                out.append(f"<p>{Inline(' '.join(line.strip() for line in lines))}</p>")
    return "\n".join(out)


def Size(size: int) -> str:
    return f"{size / 1_000_000:.0f} MB" if size >= 1_000_000 else f"{size / 1000:.0f} KB"


def Main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", required=True)
    parser.add_argument("--changelog", required=True, type=Path)
    parser.add_argument("--site", required=True, type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", args.version):
        sys.exit(f"bad version: {args.version}")

    rows = []
    sums = []
    for suffix, platform, note in PLATFORMS:
        name = f"Plox-{args.version}-{suffix}"
        path = args.site / name
        if not path.is_file():
            sys.exit(f"missing {path}")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        sums.append(f"{digest}  {name}\n")
        rows.append(
            f'<tr><td class="platform">{html.escape(platform)}</td>'
            f'<td><a class="download" href="{html.escape(name)}">{html.escape(name)}</a>'
            f'<div class="note">{html.escape(note)}</div></td>'
            f'<td class="size">{Size(path.stat().st_size)}</td></tr>'
        )
    (args.site / "SHA256SUMS").write_text("".join(sums))
    (args.site / "version.txt").write_text(args.version + "\n")

    page = PAGE.format(
        version=html.escape(args.version),
        rows="\n".join(rows),
        changelog=Changelog(args.changelog.read_text(encoding="utf-8")),
        contact=CONTACT,
    )
    (args.site / "index.html").write_text(page, encoding="utf-8")
    return 0


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Plox {version}: downloads</title>
<style>
  :root {{ color-scheme: light dark; --muted: #6b7280; --line: #d1d5db; --accent: #2563eb; }}
  @media (prefers-color-scheme: dark) {{ :root {{ --muted: #9ca3af; --line: #374151; --accent: #60a5fa; }} }}
  body {{ font: 16px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif; margin: 0; }}
  main {{ max-width: 780px; margin: 0 auto; padding: 32px 20px 64px; }}
  h1 {{ margin: 0 0 4px; font-size: 2rem; }}
  h2 {{ margin-top: 40px; border-bottom: 1px solid var(--line); padding-bottom: 6px; }}
  h3 {{ margin: 28px 0 6px; font-size: 1.05rem; }}
  .lead {{ color: var(--muted); margin: 0 0 20px; }}
  a {{ color: var(--accent); }}
  table {{ width: 100%; border-collapse: collapse; }}
  td {{ padding: 12px 8px; border-bottom: 1px solid var(--line); vertical-align: top; }}
  td.platform {{ font-weight: 600; white-space: nowrap; }}
  td.size {{ color: var(--muted); white-space: nowrap; text-align: right; }}
  a.download {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; white-space: nowrap; }}
  .note {{ color: var(--muted); font-size: 0.9rem; }}
  code {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 0.9em; }}
  .box {{ border: 1px solid var(--line); border-radius: 8px; padding: 12px 16px; margin: 20px 0; }}
</style>
</head>
<body>
<main>
<h1>Plox {version}</h1>
<p class="lead">The Plox client apps, which connect to a Plox server to browse, stream, download and
play its movies and TV shows.</p>

<table>
{rows}
</table>
<p class="note">Checksums: <a href="SHA256SUMS">SHA256SUMS</a>. Only the latest version is offered.</p>

<div class="box">
<p>Every download here is a client: none of them is the server. To use the apps you need an
account on a Plox server, from that server's administrator. A client and its server must speak the
same protocol: when a version below says both must be updated, the server needs updating too, and
the app says so when it connects.</p>
<p>The Plox server and its tools are not published here. Send inquiries about them to
<a href="mailto:{contact}">{contact}</a>.</p>
</div>

<h2>Changes</h2>
{changelog}
</main>
</body>
</html>
"""

if __name__ == "__main__":
    sys.exit(Main())
