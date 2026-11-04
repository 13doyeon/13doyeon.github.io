from pathlib import Path
import re

posts_dir = Path("_posts")

pattern = re.compile(
    r'(!\[[^\]\n]*\]\()'
    r'(?P<path>(?:\.\./)?image/[^)\n]+)'
    r'(\))'
)

for post in posts_dir.rglob("*.md"):
    original = post.read_text(encoding="utf-8")

    def replace(match):
        path = match.group("path")

        if path.startswith("../"):
            path = path[3:]

        return f"{match.group(1)}/{path}{match.group(3)}"

    updated = pattern.sub(replace, original)

    if updated != original:
        post.write_text(updated, encoding="utf-8")
        print(f"Updated: {post}")
