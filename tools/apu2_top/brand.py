"""Write the brand as "Aplus" (capital A) in text, titles, descriptions and JSON-LD; never inside URLs, paths or e-mail."""
import re

_RE = re.compile(r"(?<![/\w@.-])aplus(?![\w/@-]|\.[A-Za-z])")


def fix(html):
    return _RE.sub("Aplus", html)
