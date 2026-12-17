"""Shared whitespace rules for generated Paradox script."""


def tabify(text: str) -> str:
    """Indent with tabs, as CK3 mod files do: each leading run of 4 spaces
    becomes one tab, and whitespace-only lines become empty."""
    out = []
    for line in text.split("\n"):
        stripped = line.lstrip(" ")
        depth = (len(line) - len(stripped)) // 4
        out.append("\t" * depth + stripped if stripped else "")
    return "\n".join(out)
