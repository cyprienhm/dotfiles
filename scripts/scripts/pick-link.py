#!/usr/bin/env python3
"""Pick a URL or file path from the visible tmux panes."""

import os
import re
import subprocess
import sys

TOKEN = re.compile(r'''https?://[^\s<>"'`]+|"[^"\n]+"|'[^'\n]+'|`[^`\n]+`|[^\s<>"'`]+''', re.IGNORECASE)
LOCATION = re.compile(r":\d+(?::\d+)?$")


def tmux(*args):
    return subprocess.check_output(["tmux", *args], text=True, errors="replace")


def trim(token):
    token = token.rstrip(".,;!?")
    while token and token[-1] in ")]}":
        close = token[-1]
        if token.count(close) <= token.count({")": "(", "]": "[", "}": "{"}[close]):
            break
        token = token[:-1].rstrip(".,;!?")
    return token


def candidates(text, cwd):
    for match in TOKEN.finditer(text):
        raw = match.group()
        quoted = len(raw) > 1 and raw[0] in "\"'`" and raw[-1] == raw[0]
        value = raw[1:-1] if quoted else trim(raw.lstrip("([{="))
        if any(ord(c) < 32 for c in value):
            continue
        if re.match(r"https?://[^\s/?#]+", value, re.IGNORECASE) and not any(c.isspace() for c in value):
            yield "URL", value
            continue
        if not value or "://" in value:
            continue
        path = LOCATION.sub("", value)
        if not path:
            continue
        absolute = os.path.normpath(os.path.join(cwd, os.path.expanduser(path)))
        if path.startswith(("/", "~/", "./", "../")) or (
            ("/" in path or "." in path) and os.path.exists(absolute)
        ):
            yield "PATH", absolute


def main(window):
    panes = tmux("list-panes", "-t", window, "-F",
                 "#{pane_active}\t#{window_zoomed_flag}\t#{pane_id}\t#{pane_current_path}")
    links = {}
    for line in sorted(panes.splitlines(), reverse=True):
        active, zoomed, pane, cwd = line.split("\t", 3)
        if zoomed == "1" and active != "1":
            continue
        try:
            text = tmux("capture-pane", "-pJ", "-t", pane)
        except subprocess.CalledProcessError:
            continue
        for kind, value in candidates(text, cwd):
            links[f"{kind:<4}  {value}"] = (kind, value)

    env = {k: v for k, v in os.environ.items() if k not in {"FZF_DEFAULT_OPTS", "FZF_DEFAULT_OPTS_FILE"}}
    result = subprocess.run(
        ["fzf", "--no-multi", "--prompt=Links> ", "--header=" + (
            "Enter: open URL / copy path" if links else "No links found in visible panes"
        )], input="\n".join(links) + ("\n" if links else ""),
        stdout=subprocess.PIPE, text=True, env=env,
    )
    if result.returncode in (1, 130):  # No match or cancelled.
        return
    result.check_returncode()
    selected = links.get(result.stdout.rstrip("\n"))
    if selected:
        kind, value = selected
        if kind == "URL":
            subprocess.run(["open", value], check=True)
        else:
            subprocess.run(["pbcopy"], input=value, text=True, check=True)


if __name__ == "__main__":
    try:
        main(sys.argv[1])
    except (OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"Link picker: {error}")
