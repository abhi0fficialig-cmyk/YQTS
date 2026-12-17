"""Build the blog: blog.html (list) and blog-<slug>.html (one page per post).

Header, footer and scripts are copied from services.html so the blog matches
the rest of the site. Text lives in tools/blog_content.py.

Run from the website folder:  python tools/build_blog.py

SITE_URL: put your live domain here (for example "https://www.example.com", no
trailing slash) and re-run. That adds canonical links and absolute URLs to the
structured data. While it is empty those tags are left out on purpose, so no
wrong address is published.
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from blog_content import POSTS  # noqa: E402
from service_content import SERVICES  # noqa: E402

SITE_URL = ""
BRAND = "Yousuf Al Qattan Technical Services"
e = html.escape
SVC = {s["slug"]: s for s in SERVICES}


def url(path):
    return f"{SITE_URL}/{path}" if SITE_URL else path


def post_page(p):
    return f"blog-{p['slug']}.html"


def months(d):
    y, m, dd = d.split("-")
    names = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    return f"{int(dd)} {names[int(m) - 1]} {y}"


def make_head(src_head, title, desc, keywords, og_image, canonical_path, extra=""):
    h = src_head
    h = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", h)
    h = re.sub(r'<meta name="description" content="[^"]*">',
               f'<meta name="description" content="{e(desc)}">\n<meta name="keywords" content="{e(keywords)}">\n<meta name="robots" content="index, follow, max-image-preview:large">', h)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(title)}">', h)
    og = (f'<meta property="og:description" content="{e(desc)}">\n'
          f'<meta property="og:type" content="article">\n<meta property="og:site_name" content="{e(BRAND)}">\n'
          f'<meta property="og:image" content="{e(url(og_image))}">\n<meta name="twitter:card" content="summary_large_image">')
    h = re.sub(r'<meta property="og:description" content="[^"]*">', og, h)
    if SITE_URL:
        h = h.replace('<link rel="icon"', f'<link rel="canonical" href="{e(url(canonical_path))}">\n<link rel="icon"', 1)
    h = h.replace('<body class="page-services">', '<body class="page-blog">')
    h = h.replace('<a href="services.html" class="is-active">', '<a href="services.html">')
    h = h.replace('</head>', extra + '</head>')
    return h


def nav_active(h):
    """Mark Blog as the active link in the desktop nav."""
    return h.replace('<a href="blog.html">Blog</a>', '<a href="blog.html" class="is-active">Blog</a>', 1)


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"


def toc_and_body(body):
    items = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc = "\n".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items)
    return toc


BY_SLUG = {p["slug"]: p for p in POSTS}


def related_posts(cur, n):
    """Posts listed in cur["related"] first, then same category, then newest."""
    picked = [BY_SLUG[s] for s in cur.get("related", []) if s in BY_SLUG and s != cur["slug"]]
    pool = sorted(POSTS, key=lambda q: (q["category"] != cur["category"], q["date"]), reverse=False)
    pool = [q for q in pool if q["category"] == cur["category"]] + sorted(
        [q for q in POSTS if q["category"] != cur["category"]], key=lambda q: q["date"], reverse=True)
    for q in pool:
        if q["slug"] != cur["slug"] and q not in picked:
            picked.append(q)
    return picked[:n]


def prepare_image(p):
    """Copy the post's source image into images/blog/ with the watermark removed."""
    dst = os.path.join(SITE, "images", "blog", f"{p['slug']}.jpg")
    if os.path.exists(dst) or not p.get("image_src"):
        return
    import glob as _glob
    import remove_watermark
    pattern = os.path.join(os.path.dirname(SITE), p["image_src"].replace("…", "*"))
    found = sorted(_glob.glob(pattern))
    if not found:
        print("  !! image not found for", p["slug"], "->", p["image_src"])
        return
    src = found[0]
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    remove_watermark.main(src, dst)


def related_cards(cur):
    others = related_posts(cur, 3)
    if not others:
        return ""
    cards = "\n".join(card(p) for p in others)
    return f"""<section class="bl-related">
  <h2 class="sd-h3">Keep <span class="script">reading</span></h2>
  <div class="bl-grid bl-grid-3">
{cards}
  </div>
</section>"""


def card(p):
    return f"""    <article class="bl-card" data-reveal>
      <a href="{post_page(p)}" class="bl-card-img" aria-label="{e(p['title'])}"><img src="images/blog/{p['slug']}.jpg" alt="{e(p['title'])}" loading="lazy"></a>
      <div class="bl-card-body">
        <p class="bl-meta"><span class="bl-tag">{e(p['category'])}</span><span>{months(p['date'])}</span><span>{p['read']} min read</span></p>
        <h3><a href="{post_page(p)}">{e(p['title'])}</a></h3>
        <p class="bl-ex">{e(p['excerpt'])}</p>
        <a href="{post_page(p)}" class="sv-link"><span>Read article</span><i class="ph ph-arrow-up-right"></i></a>
      </div>
    </article>"""


def build_post(p, head, tail):
    title_tag = f"{p['title']} | {BRAND}"
    schema = jsonld({
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": p["title"], "description": p["description"],
        "image": url(f"images/blog/{p['slug']}.jpg"),
        "datePublished": p["date"], "dateModified": p["date"],
        "author": {"@type": "Organization", "name": BRAND},
        "publisher": {"@type": "Organization", "name": BRAND,
                      "logo": {"@type": "ImageObject", "url": url("assets/logo.png")}},
        "mainEntityOfPage": url(post_page(p)),
        "keywords": p["keywords"],
    })
    schema += jsonld({
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": url("index.html")},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": url("blog.html")},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": url(post_page(p))},
        ]})
    if p.get("faqs"):
        schema += jsonld({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]})
    h = make_head(head, title_tag, p["description"], p["keywords"], f"images/blog/{p['slug']}.jpg", post_page(p), schema)
    h = nav_active(h)

    faqs = "\n".join(
        f'<details class="bl-faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in p.get("faqs", []))
    faq_block = f'<section class="bp-faqs" id="blog-faqs"><h2>Frequently asked questions</h2>\n{faqs}\n</section>' if faqs else ""
    svc_links = "\n".join(
        f'<li><a href="service-{s}.html"><span>{e(SVC[s]["name"])}</span><i class="ph ph-arrow-right"></i></a></li>'
        for s in p["services"])
    toc = toc_and_body(p["body"])
    others = related_posts(p, 5)
    guide_links = "\n".join(
        f'<li><a href="{post_page(q)}"><span>{e(q["title"])}</span><i class="ph ph-arrow-right"></i></a></li>' for q in others)
    body = f"""<!-- ============ ARTICLE ============ -->
<section class="bp section" id="article">
  <div class="container bp-grid">
    <article class="bp-main">
      <nav class="bp-crumbs" aria-label="Breadcrumb">
        <a href="index.html">Home</a><i class="ph ph-caret-right"></i><a href="blog.html">Blog</a><i class="ph ph-caret-right"></i><span>{e(p['title'])}</span>
      </nav>
      <span class="bp-tag">{e(p['category'])}</span>
      <h1 class="bp-title">{e(p['title'])}</h1>
      <p class="bp-by">By <b>YQTS</b> · {months(p['date'])} · {p['read']} min read</p>
      <figure class="bp-feature"><img src="images/blog/{p['slug']}.jpg" alt="{e(p['title'])}" width="1376" height="768"></figure>

      <nav class="bp-toc" aria-label="In this article">
        <h2>In this article</h2>
        <ol>
{toc}
          <li><a href="#blog-faqs">Frequently asked questions</a></li>
        </ol>
      </nav>
      <div class="bp-body">
{p['body']}
      </div>
{faq_block}
      <div class="bp-cta">
        <h2>Need <span class="script">{e(p['category'].lower())}</span> help in Dubai?</h2>
        <p>Call or WhatsApp our team any time. We are open 24 hours, 7 days a week.</p>
        <div class="bp-cta-btns">
          <a href="tel:+971554470906" class="bp-btn bp-btn-solid"><i class="ph ph-phone-call"></i><span>+971 55 447 0906</span></a>
          <a href="https://wa.me/971554470906" target="_blank" rel="noopener" class="bp-btn bp-btn-line"><i class="ph ph-whatsapp-logo"></i><span>WhatsApp us</span></a>
        </div>
      </div>
      {related_cards(p)}
    </article>

    <aside class="bp-side">
      <div class="bp-quote">
        <h3>Planning {e(p['category'].lower())} work in Dubai?</h3>
        <p>Talk to YQTS for a site visit, a clear written quote and dependable service, 24 hours a day.</p>
        <a href="contact.html" class="bp-quote-btn"><span>Get a Quote</span><i class="ph ph-arrow-up-right"></i></a>
        <a href="tel:+971554470906" class="bp-quote-tel"><i class="ph-fill ph-phone"></i> +971 55 447 0906</a>
        <p class="bp-quote-sub">Chat with us: <a href="https://wa.me/971554470906" target="_blank" rel="noopener">WhatsApp</a></p>
      </div>
      <div class="bp-box">
        <h3>Related services</h3>
        <ul>
          {svc_links}
          <li><a href="services.html"><span>All services</span><i class="ph ph-arrow-right"></i></a></li>
        </ul>
      </div>
      <div class="bp-box">
        <h3>More guides</h3>
        <ul>
          {guide_links}
          <li><a href="blog.html"><span>All blog articles</span><i class="ph ph-arrow-right"></i></a></li>
        </ul>
      </div>
      <div class="bp-box">
        <h3>Explore YQTS</h3>
        <ul>
          <li><a href="about.html"><span>About us</span><i class="ph ph-arrow-right"></i></a></li>
          <li><a href="gallery.html"><span>Our gallery</span><i class="ph ph-arrow-right"></i></a></li>
          <li><a href="contact.html"><span>Contact us</span><i class="ph ph-arrow-right"></i></a></li>
        </ul>
      </div>
    </aside>
  </div>
</section>

"""
    with open(os.path.join(SITE, post_page(p)), "w", encoding="utf-8", newline="\n") as f:
        f.write(h + body + tail)
    print("wrote", post_page(p))


def build_list(head, tail):
    title = f"Blog: Renovation, Fit-Out & Technical Services in UAE | {BRAND}"
    desc = ("Guides, tips and top lists on renovation, fit-out, electrical, plumbing, painting, AC and maintenance "
            "services in Dubai and the UAE, from the YQTS team.")
    schema = jsonld({
        "@context": "https://schema.org", "@type": "Blog", "name": f"{BRAND} Blog", "url": url("blog.html"),
        "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": url(post_page(p)),
                      "datePublished": p["date"]} for p in POSTS]})
    h = make_head(head, title, desc, "renovation companies in UAE, fit-out Dubai, electrical works UAE, AC cleaning Dubai, maintenance company Dubai",
                  "images/hero-inner.jpg", "blog.html", schema)
    h = h.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
    h = nav_active(h)
    cards = "\n".join(card(p) for p in sorted(POSTS, key=lambda q: q["date"], reverse=True))
    body = f"""<!-- ============ BLOG HERO ============ -->
<section class="hero hero-about" id="top">
  <div class="hero-frame">
    <div class="hero-slides">
      <img src="images/hero-inner.jpg" alt="YQTS blog: renovation and technical services in Dubai">
    </div>
    <div class="hero-shade"></div>
    <div class="hero-content">
      <p class="hero-kicker"><span class="dot"></span> <a href="index.html" class="crumb">Home</a> / Blog</p>
      <h1 class="hero-title">Our <span class="script">blog</span></h1>
      <p class="hero-tag">Guides · Tips · <b>Top lists for the UAE</b></p>
      <p class="hero-sub">Practical advice on renovation, fit-out, electrical, plumbing, painting and AC maintenance from the YQTS team in Dubai.</p>
    </div>
  </div>
</section>

<!-- ============ BLOG LIST ============ -->
<section class="bl section" id="posts">
  <div class="container">
    <div class="bl-grid">
{cards}
    </div>
  </div>
</section>

"""
    with open(os.path.join(SITE, "blog.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(h + body + tail)
    print("wrote blog.html")


def recent_blogs_html(limit=6):
    posts = sorted(POSTS, key=lambda q: q["date"], reverse=True)[:limit]
    if not posts:
        return ""
    items = "\n".join(
        f'      <a href="{post_page(q)}" class="ftn-rb-item">\n'
        f'        <img src="images/blog/{q["slug"]}.jpg" alt="{e(q["title"])}" loading="lazy" width="96" height="64">\n'
        f'        <span><b>{e(q["title"])}</b><small>{months(q["date"])}</small></span>\n'
        f'      </a>' for q in posts)
    return f"""  <!-- recent blogs -->
  <div class="container ftn-rb">
    <div class="ftn-rb-head">
      <h4>Recent Blogs</h4>
      <a href="blog.html">View all blogs <i class="ph ph-arrow-right"></i></a>
    </div>
    <div class="ftn-rb-grid">
{items}
    </div>
  </div>

"""


def sync_footers():
    """Write the same footer (template + recent blogs) to every page of the site."""
    tpl = open(os.path.join(HERE, "footer.html"), encoding="utf-8").read()
    footer = tpl.replace("  <!-- bottom bar -->", recent_blogs_html() + "  <!-- bottom bar -->", 1)
    n = 0
    for f in sorted(os.listdir(SITE)):
        if not f.endswith(".html"):
            continue
        path = os.path.join(SITE, f)
        h = open(path, encoding="utf-8").read()
        h2, k = re.subn(r'<footer class="footer[^"]*">.*?</footer>', lambda m: footer, h, flags=re.S)
        if k and h2 != h:
            with open(path, "w", encoding="utf-8", newline="\n") as out:
                out.write(h2)
            n += 1
    print("footer synced on", n, "pages")


def main():
    src = open(os.path.join(SITE, "services.html"), encoding="utf-8").read()
    head, rest = src.split("<!-- ============ SERVICES HERO ============ -->", 1)
    _, tail = rest.split("<!-- ============ STRIP 3 · BEFORE FOOTER ============ -->", 1)
    tail = "<!-- ============ STRIP 3 · BEFORE FOOTER ============ -->" + tail
    assert '<a href="blog.html">Blog</a>' in head, "run the nav patch first: Blog link is missing from the header"
    for p in POSTS:
        prepare_image(p)
    build_list(head, tail)
    for p in POSTS:
        build_post(p, head, tail)
    sync_footers()


if __name__ == "__main__":
    main()
