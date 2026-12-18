"""Check the connector's public files offline, without contacting the service."""

import json
from pathlib import Path
import re
import struct
import zlib


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def unique_keys(pairs):
    require(len(dict(pairs)) == len(pairs), "Duplicate JSON key")
    return dict(pairs)


def check_icon(path):
    require(not path.is_symlink() and path.is_file(), f"Missing regular file {path}")
    data = path.read_bytes()
    error = f"Invalid 1024x1024 PNG: {path}"
    require(data.startswith(b"\x89PNG\r\n\x1a\n"), error)
    pos = 8
    pixels = False
    while pos + 12 <= len(data):
        size, kind = struct.unpack_from(">I4s", data, pos)
        end = pos + 8 + size
        require(end + 4 <= len(data), error)
        require(zlib.crc32(data[pos + 4:end]) == int.from_bytes(data[end:end + 4], "big"), error)
        if pos == 8:
            require(kind == b"IHDR" and size == 13, error)
            require(struct.unpack_from(">II", data, pos + 8) == (1024, 1024), error)
        if kind == b"IDAT" and size:
            pixels = True
        pos = end + 4
        if kind == b"IEND":
            require(pixels and not size and pos == len(data), error)
            return
    raise SystemExit(error)


def check_metadata():
    path = Path("server.json")
    require(not path.is_symlink(), "Use a regular server.json file")
    server = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    require(server["name"] == "com.lightbringer/connector", "Unexpected registry name")
    require(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", server["version"]), "Expected a stable version")
    require(server["remotes"] == [{"type": "streamable-http", "url": "https://mcp.lightbringer.com/mcp"}],
            "Unexpected connector endpoint")
    icons = server["icons"]
    require(sorted(icon["theme"] for icon in icons) == ["dark", "light"], "Expected both icon themes")
    for icon in icons:
        name = f"logo-square-{icon['theme']}.png"
        url = f"https://raw.githubusercontent.com/lightbringer-patents/mcp-connector/main/{name}"
        require(icon["src"] == url and icon["mimeType"] == "image/png" and icon["sizes"] == ["1024x1024"],
                f"Unexpected metadata for {name}")
        check_icon(Path(name))


def check_tools():
    text = Path("README.md").read_text(encoding="utf-8")
    tools = text.split("\n## Tools\n", 1)[1].split("\n## ", 1)[0]
    totals = re.search(r"^(\d+) tools — (\d+) read-only, (\d+) write\b", tools, re.M)
    require(totals, "Missing tool counts in README.md")
    names = set()
    reads = 0
    for line in tools.splitlines():
        if not line.startswith("| `"):
            continue
        row = re.match(r"^\| `([a-z0-9_]+)` \| (read|write)[¹²³⁴⁵⁶⁷⁸⁹⁰]* \| ", line)
        require(row and row[1] not in names, "Malformed or duplicate tool row in README.md")
        names.add(row[1])
        reads += row[2] == "read"
    require(names and (len(names), reads, len(names) - reads) == tuple(map(int, totals.groups())),
            "README.md tool counts do not match the table")


if __name__ == "__main__":
    check_metadata()
    check_tools()
    print("Connector metadata, icons and README tool counts passed.")
