"""Loads every blog post from tools/blog_posts/*.py (one file per post).

Each file defines POST = {...} with these fields:
  slug, title, description, keywords, date (YYYY-MM-DD), read (minutes),
  category, excerpt, image_src (source image file in the project folder),
  services (service page slugs), related (other blog slugs),
  body (article HTML; the first <p> must contain the title), faqs [(q, a), ...]
"""
import glob
import re
import os

_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blog_posts")


def _load():
    posts = []
    for path in sorted(glob.glob(os.path.join(_DIR, "*.py"))):
        ns = {}
        with open(path, encoding="utf-8") as f:
            exec(compile(f.read(), path, "exec"), ns)
        posts.append(ns["POST"])
    return posts


_MORE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blog_more")


def _add_more(posts):
    """Insert extra sections from tools/blog_more/*.py (MORE = {slug: html}) before "Why YQTS"."""
    more = {}
    for path in sorted(glob.glob(os.path.join(_MORE_DIR, "*.py"))):
        ns = {}
        with open(path, encoding="utf-8") as f:
            exec(compile(f.read(), path, "exec"), ns)
        more.update(ns["MORE"])
    for p in posts:
        extra = more.get(p["slug"])
        if not extra:
            continue
        for marker in ('<h2 id="why-yqts">', '<h2 id="yqts">', '<h2 id="conclusion">'):
            if marker in p["body"]:
                p["body"] = p["body"].replace(marker, extra.strip() + "\n\n" + marker, 1)
                break
        else:
            p["body"] += extra
    for p in posts:  # reading time from the real length (about 200 words a minute)
        words = len(re.sub(r"<[^>]+>", " ", p["body"]).split())
        p["read"] = max(3, round(words / 200))
    return posts


POSTS = _add_more(_load())
