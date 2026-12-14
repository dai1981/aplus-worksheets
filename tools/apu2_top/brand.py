"""Write the brand as "Aplus" (capital A) in text, titles, descriptions and JSON-LD; never inside URLs, paths or e-mail."""
import re

_RE = re.compile(r"(?<![/\w@.-])aplus(?![\w/@-]|\.[A-Za-z])")


def fix(html):
    # the lower-case spelling stays in the alternateName list (["えいぷら Aplus", "aplus"])
    return _RE.sub("Aplus", html).replace('"えいぷら Aplus", "Aplus"]', '"えいぷら Aplus", "aplus"]')
