"""Build one detail page per service: service-<slug>.html

The header, footer and scripts are copied from services.html so every page
matches the rest of the site. Text lives in tools/service_content.py.

Run from the website folder:  python tools/build_service_pages.py
"""
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from service_content import SERVICES  # noqa: E402

PHONE = "+971 55 447 0906"
TEL = "tel:+971554470906"

e = html.escape


def page_name(s):
    return f"service-{s['slug']}.html"


def sidebar_list(current):
    items = []
    for s in SERVICES:
        on = s["slug"] == current["slug"]
        cls = ' class="is-on" aria-current="page"' if on else ""
        items.append(
            f'<li><a href="{page_name(s)}"{cls}><span>{e(s["name"])}</span>'
            f'<i class="ph ph-arrow-right"></i></a></li>'
        )
    return "\n            ".join(items)


def body(s):
    name = e(s["name"])
    points = "\n            ".join(
        f'<li><i class="ph-fill ph-check-circle"></i><span>{e(p)}</span></li>' for p in s["points"]
    )
    deliver = "\n            ".join(
        f'<div class="sd-del" data-reveal style="--d:{i * 0.06:.2f}s"><span class="sd-del-ic"><i class="ph-duotone ph-{ic}"></i></span><p>{e(t)}</p></div>'
        for i, (ic, t) in enumerate(s["deliver"])
    )
    intro = "\n          ".join(f"<p>{e(p)}</p>" for p in s["intro"])
    return f"""<!-- ============ SERVICE HERO ============ -->
<section class="hero hero-about" id="top">
  <div class="hero-frame">
    <div class="hero-slides">
      <img src="images/services-page/{s['slug']}.jpg" alt="{name} by YQTS in Dubai">
    </div>
    <div class="hero-shade"></div>
    <div class="hero-content">
      <p class="hero-kicker"><span class="dot"></span> <a href="index.html" class="crumb">Home</a> / <a href="services.html" class="crumb">Services</a> / {name}</p>
      <h1 class="hero-title">{name}</h1>
      <p class="hero-tag">Quality Service · Reliable Solutions · <b>Open 24 hours</b></p>
    </div>
  </div>
</section>

<!-- ============ SERVICE DETAIL ============ -->
<section class="sd section" id="service">
  <i class="ph ph-{s['icon']} deco" style="top:4%;right:-2%;font-size:160px;--r:12deg" aria-hidden="true"></i>
  <i class="ph ph-wrench deco" style="bottom:10%;left:-1%;font-size:120px;--r:-16deg" aria-hidden="true"></i>
  <div class="container sd-grid">

    <article class="sd-main">
      <figure class="sd-media" data-reveal="clip">
        <img src="images/services-page/{s['slug']}.jpg" alt="{name} in progress by the YQTS team">
        <span class="sd-badge"><i class="ph-duotone ph-{s['icon']}"></i>{name}</span>
      </figure>

      <div class="sd-copy">
        <span class="eyebrow" data-reveal>Service details</span>
        <h2 class="sd-title" data-reveal>{e(s['heading'])}</h2>
        <div class="sd-intro" data-reveal>
          {intro}
        </div>
        <ul class="sd-points" data-reveal>
            {points}
        </ul>
      </div>

      <div class="sd-block">
        <h3 class="sd-h3" data-reveal>What we <span class="script">deliver</span></h3>
        <div class="sd-del-grid">
            {deliver}
        </div>
      </div>

      <div class="sd-block">
        <h3 class="sd-h3" data-reveal>Why choose <span class="script">YQTS</span></h3>
        <div class="sd-why">
          <div class="sd-why-card sw-yellow" data-reveal><span class="sw-ic"><i class="ph-duotone ph-shield-check"></i></span><h4>Skilled, careful team</h4><p>Trained technicians who protect your home, work tidy and check every job before handover.</p></div>
          <div class="sd-why-card sw-green" data-reveal style="--d:.08s"><span class="sw-ic"><i class="ph-duotone ph-receipt"></i></span><h4>Clear, honest pricing</h4><p>A written quote before we start, with no hidden charges and no surprise extras.</p></div>
          <div class="sd-why-card sw-blue" data-reveal style="--d:.16s"><span class="sw-ic"><i class="ph-duotone ph-clock-countdown"></i></span><h4>Open 24 hours</h4><p>Call or WhatsApp any time, day or night. Urgent jobs get a fast response across Dubai.</p></div>
        </div>
      </div>
    </article>

    <aside class="sd-side">
      <div class="sd-box sd-list" data-reveal>
        <h3 class="sd-side-h">Our services</h3>
        <ul>
            {sidebar_list(s)}
        </ul>
      </div>

      <div class="sd-box sd-promo" data-reveal>
        <span class="sd-promo-ic"><i class="ph-fill ph-siren"></i></span>
        <h3 class="sd-side-h">Need it fixed today?</h3>
        <p>Leaks, power trips and AC breakdowns don't wait. Our team is open 24 hours, 7 days a week.</p>
        <a href="{TEL}" class="sd-promo-btn"><i class="ph ph-phone-call"></i><span>{PHONE}</span></a>
      </div>

      <div class="sd-box sd-ask" data-reveal>
        <h3 class="sd-side-h">Have a question?</h3>
        <form class="sd-form" data-service="{name}" novalidate>
          <input type="text" name="name" placeholder="Your name" autocomplete="name" aria-label="Your name">
          <input type="tel" name="phone" placeholder="Phone number" autocomplete="tel" aria-label="Phone number">
          <textarea name="message" rows="3" placeholder="Tell us about the job" aria-label="Your message"></textarea>
          <button type="submit" class="sd-send"><span>Send on WhatsApp</span><i class="ph-fill ph-whatsapp-logo"></i></button>
          <p class="sd-form-msg" role="status" aria-live="polite"></p>
        </form>
      </div>
    </aside>

  </div>
</section>

"""


def main():
    src = open(os.path.join(SITE, "services.html"), encoding="utf-8").read()
    head, rest = src.split("<!-- ============ SERVICES HERO ============ -->", 1)
    _, tail = rest.split("<!-- ============ STRIP 3 · BEFORE FOOTER ============ -->", 1)
    tail = "<!-- ============ STRIP 3 · BEFORE FOOTER ============ -->" + tail

    for s in SERVICES:
        name = s["name"]
        h = head
        h = re.sub(r"<title>.*?</title>", f"<title>{e(name)} in Dubai | Yousuf Al Qattan Technical Services</title>", h)
        desc = e(s["intro"][0][:155].rsplit(" ", 1)[0] + "…")
        h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', h)
        h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(name)} | YQTS Dubai">', h)
        h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(s["heading"])}">', h)
        h = h.replace('<body class="page-services">', '<body class="page-services page-service">')
        out = h + body(s) + tail
        with open(os.path.join(SITE, page_name(s)), "w", encoding="utf-8", newline="\n") as f:
            f.write(out)
        print("wrote", page_name(s))


if __name__ == "__main__":
    main()
