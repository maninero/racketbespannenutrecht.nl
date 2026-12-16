"""Generate the SEO subpages for racketbespannenutrecht.nl (NL + EN twins).

Usage: python3 generator/build.py [OUTDIR]   (default: ../site, the live docroot copy)

Writes every subpage (NL + EN) and sitemap.xml. It does not touch the homepage
(site/index.html, site/en/index.html), 404.html, .htaccess or assets: those are
edited by hand in site/. After a build, `git status` should show only the pages
you meant to change.
"""
import json, os, sys, html
from content import PAGES, STRINGS, NAV
from content_guides import GUIDE_PAGES
from content_trust import TRUST_PAGES
from photos import PHOTOS

BASE = "https://racketbespannenutrecht.nl"
MAPS = "https://www.google.com/maps/search/?api=1&query=Europaplein%20300%2C%20Utrecht"
WA = {
    "nl": "https://wa.me/31682800063?text=Hoi%20Mike%2C%20ik%20wil%20mijn%20tennisracket%20laten%20bespannen.%20Kunnen%20we%20een%20afspraak%20maken%3F",
    "en": "https://wa.me/31682800063?text=Hi%20Mike%2C%20I%20would%20like%20to%20have%20my%20tennis%20racket%20strung.%20Could%20we%20arrange%20an%20appointment%3F",
}
CSSV = "20261012-footer"
T = {
    "nl": dict(skip="Direct naar de inhoud", brand_label="Racketbespannen Utrecht, naar de homepage",
               nav_label="Hoofdnavigatie", lang_label="Taal kiezen", menu="Menu", home="Home",
               cta="Stuur Mike een WhatsApp", cta_short="WhatsApp Mike", from_price="Vanaf €27,50",
               incl="incl. snaar, arbeid en btw", crumbs="Kruimelpad", related="Lees ook",
               faq="Veelgestelde vragen", service="Een service van", part="Onderdeel van",
               site_by="Website door", top="Terug naar boven",
               book_eyebrow="JOUW VOLGENDE BESPANNING", book_h2="Je racket.<br><span>Mike regelt het.</span>",
               book_p="Vertel wat je zoekt en maak een afspraak via WhatsApp. Je hoeft vooraf geen snaar of spanning te kiezen.",
               f_price="Prijs", f_price_v="Vanaf €27,50 tot €55, inclusief snaar, arbeid en btw",
               f_loc="Brengen & ophalen", f_loc_v=f'<a href="{html.escape(MAPS)}" target="_blank" rel="noopener noreferrer">Europaplein 300, Utrecht</a> — alleen op afspraak',
               f_time="Doorlooptijd", f_time_v="Binnen 24 uur mogelijk, in overleg met Mike",
               book_note="Je afspraak is definitief na bevestiging van Mike.",
               switch_label="Read this page in English", alt_code="EN"),
    "en": dict(skip="Skip to content", brand_label="Racketbespannen Utrecht, to the homepage",
               nav_label="Main navigation", lang_label="Choose language", menu="Menu", home="Home",
               cta="WhatsApp Mike", cta_short="WhatsApp Mike", from_price="From €27.50",
               incl="incl. strings, labour and VAT", crumbs="Breadcrumb", related="Read next",
               faq="Frequently asked questions", service="A service by", part="Part of",
               site_by="Website by", top="Back to top",
               book_eyebrow="YOUR NEXT STRING JOB", book_h2="Your racket.<br><span>Mike takes care of it.</span>",
               book_p="Tell Mike what you are looking for and book via WhatsApp. You do not need to choose strings or tension in advance.",
               f_price="Price", f_price_v="From €27.50 to €55, including strings, labour and VAT",
               f_loc="Drop-off & collection", f_loc_v=f'<a href="{html.escape(MAPS)}" target="_blank" rel="noopener noreferrer">Europaplein 300, Utrecht</a> — by appointment only',
               f_time="Turnaround", f_time_v="Within 24 hours possible, by arrangement with Mike",
               book_note="Your appointment is confirmed once Mike has agreed to it.",
               switch_label="Lees deze pagina in het Nederlands", alt_code="NL"),
}

AREAS = ["Utrecht", "Leidsche Rijn", "Vleuten", "Zeist", "Nieuwegein", "Houten", "Maarssen", "IJsselstein"]
LB_DESC = {
    "nl": "Tennisrackets bespannen in Utrecht met persoonlijk advies van Mike, KNLTB-tenniscoach. Brengen op afspraak op Europaplein 300; afspraak maken via WhatsApp.",
    "en": "Tennis racket stringing in Utrecht with personal advice from Mike, a KNLTB tennis coach. Drop-off by appointment at Europaplein 300; booking via WhatsApp.",
}


def local_business(lang, extra=None):
    """LocalBusiness node shared by every page (same @id as on the homepage)."""
    lb = {"@type": "LocalBusiness", "@id": f"{BASE}/#bespanservice", "name": "Racketbespannen Utrecht",
          "url": f"{BASE}/" if lang == "nl" else f"{BASE}/en/", "description": LB_DESC[lang],
          "image": f"{BASE}/assets/img/racket-net.jpg", "logo": f"{BASE}/assets/favicon.svg",
          "priceRange": "€27,50 – €55", "currenciesAccepted": "EUR",
          "address": {"@type": "PostalAddress", "streetAddress": "Europaplein 300", "addressLocality": "Utrecht", "addressCountry": "NL"},
          "hasMap": MAPS,
          "areaServed": [{"@type": "City", "name": a} for a in AREAS],
          "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "url": "https://wa.me/31682800063", "availableLanguage": ["nl", "en"]},
          "knowsLanguage": ["nl", "en"],
          "parentOrganization": {"@id": f"{BASE}/#organisatie"},
          "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                         "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                         "opens": "00:00", "closes": "23:59"}]}
    lb.update(extra or {})
    return lb


BRAND_SVG = ('<svg viewBox="0 0 38 38" aria-hidden="true"><rect x="2" y="2" width="34" height="34" rx="3" fill="none" '
             'stroke="currentColor" stroke-width="1.5"/><path d="M10 2v34M19 2v34M28 2v34M2 10h34M2 19h34M2 28h34" '
             'fill="none" stroke="currentColor" stroke-width="1"/><path d="m6 32 26-26" stroke="#ddec7c" stroke-width="3"/></svg>')


def all_pages():
    pages = dict(PAGES)
    pages.update(GUIDE_PAGES)
    pages["werkwijze"] = TRUST_PAGES["werkwijze"]
    for s in STRINGS:
        pages[s["key"]] = s["page"]
    pages["over-mike"] = TRUST_PAGES["over-mike"]  # added last when it went live, so last in the sitemap
    return pages


def url(page, lang):
    return f"{BASE}{page[lang]['path']}"


def esc(s):
    return html.escape(s, quote=True)


def render(key, page, pages, lang):
    p = page[lang]
    other = "en" if lang == "nl" else "nl"
    t = T[lang]
    home = "/" if lang == "nl" else "/en/"
    crumbs = [(t["home"], home)] + [(pages[k][lang]["crumb"], pages[k][lang]["path"]) for k in page.get("parents", [])] + [(p["crumb"], p["path"])]
    ld = [{
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(crumbs)],
    }, local_business(lang, page.get("lb_extra"))]
    if page.get("service"):
        svc = {"@type": "Service",
               "name": p["h1_plain"],
               "serviceType": "Racket bespannen" if lang == "nl" else "Racket stringing",
               "provider": {"@id": f"{BASE}/#bespanservice"},
               "url": url(page, lang)}
        if page.get("area"):
            svc["areaServed"] = {"@type": "City", "name": page["area"]}
        svc["offers"] = {"@type": "AggregateOffer", "priceCurrency": "EUR", "lowPrice": "27.50", "highPrice": "55.00"}
        ld.append(svc)
    ld.extend(p.get("ld_extra", []))
    if p.get("faqs"):
        ld.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in p["faqs"]]})
    jsonld = json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    nav = "".join(f'<a href="{h}" aria-current="page">{n}</a>' if page.get("nav_current") and h == p["path"] else f'<a href="{h}">{n}</a>'
                  for n, h in NAV[lang])
    if lang == "nl":
        switch = f'<span lang="nl" aria-current="page">NL</span><a href="{page["en"]["path"]}" lang="en" hreflang="en" aria-label="{t["switch_label"]}">EN</a>'
    else:
        switch = f'<a href="{page["nl"]["path"]}" lang="nl" hreflang="nl" aria-label="{t["switch_label"]}">NL</a><span lang="en" aria-current="page">EN</span>'
    crumb_html = "".join(
        (f'<li><a href="{u}">{esc(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{esc(n)}</li>')
        for i, (n, u) in enumerate(crumbs))

    faq_html = ""
    if p.get("faqs"):
        items = "".join(f'<details><summary>{esc(q)}<span aria-hidden="true">＋</span></summary><p>{a}</p></details>' for q, a in p["faqs"])
        faq_html = (f'<section class="faq-section section" aria-labelledby="faq-title"><div><p class="eyebrow">{t["faq"].upper()}</p>'
                    f'<h2 id="faq-title">{t["faq"]}</h2></div><div class="faq-list">{items}</div></section>')

    rel = [k for k in page.get("related", []) if k in pages]
    rel_html = ""
    if rel:
        cards = "".join(
            f'<a class="related-card" href="{pages[k][lang]["path"]}"><span class="eyebrow">{esc(pages[k][lang]["kicker"])}</span>'
            f'<strong>{esc(p.get("related_titles", {}).get(k, pages[k][lang]["h1_plain"]))}</strong><span aria-hidden="true">↗</span></a>' for k in rel)
        rel_html = f'<section class="section related-section" aria-labelledby="related-title"><h2 id="related-title">{t["related"]}</h2><div class="related-grid">{cards}</div></section>'

    og_locale = "nl_NL" if lang == "nl" else "en_GB"
    og_alt = "en_GB" if lang == "nl" else "nl_NL"
    ph = PHOTOS[key]
    img = f"{BASE}/assets/img/{ph['src']}"
    pw, phh = ph.get("width", 1400), ph.get("height", 788)
    pstyle = f' style="{ph["style"]}"' if ph.get("style") else ""
    photo_html = (f'<figure class="page-photo"><img src="/assets/img/{ph["src"]}" alt="{esc(ph[lang]["alt"])}" width="{pw}" height="{phh}" '
                  f'decoding="async"{pstyle}><figcaption>{ph[lang]["caption"]}</figcaption></figure>')
    robots = "noindex,follow" if page.get("noindex") else "index,follow"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{esc(p['title'])}</title>
  <meta name="description" content="{esc(p['desc'])}">
  <meta name="robots" content="{robots}">
  <meta name="theme-color" content="#172a27">
  <link rel="canonical" href="{url(page, lang)}">
  <link rel="alternate" hreflang="nl" href="{url(page, 'nl')}">
  <link rel="alternate" hreflang="en" href="{url(page, 'en')}">
  <link rel="alternate" hreflang="x-default" href="{url(page, 'nl')}">
  <meta property="og:type" content="{page.get('og_type', 'website')}">
  <meta property="og:locale" content="{og_locale}">
  <meta property="og:title" content="{esc(p['title'])}">
  <meta property="og:description" content="{esc(p['desc'])}">
  <meta property="og:url" content="{url(page, lang)}">
  <meta property="og:image" content="{img}">
  <meta property="og:image:width" content="{pw}">
  <meta property="og:image:height" content="{phh}">
  <meta property="og:site_name" content="Racketbespannen Utrecht">
  <meta property="og:locale:alternate" content="{og_alt}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(p['title'])}">
  <meta name="twitter:description" content="{esc(p['desc'])}">
  <meta name="twitter:image" content="{img}">
  <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
  <link rel="stylesheet" href="/assets/styles.css?v={CSSV}">
  <link rel="stylesheet" href="/assets/pages.css?v={page.get('pages_cssv', '20261211')}">
  <script type="application/ld+json">{jsonld}</script>
</head>
<body class="subpage">
  <a class="skip-link" href="#inhoud">{t['skip']}</a>
  <header class="site-header">
    <a class="brand" href="{home}" aria-label="{t['brand_label']}">
      {BRAND_SVG}
      <span>Racketbespannen<span class="brand-city">Utrecht<span class="brand-dot">.</span></span></span>
    </a>
    <nav id="navigation" aria-label="{t['nav_label']}">
      {nav}<a class="nav-cta" href="#afspraak">{'Afspraak & advies' if lang == 'nl' else 'Booking & advice'} <span aria-hidden="true">↗</span></a>
    </nav>
    <div class="header-controls"><div class="language-switch" aria-label="{t['lang_label']}">{switch}</div><button class="menu-toggle" type="button" aria-expanded="false" aria-controls="navigation">{t['menu']} <span aria-hidden="true">＋</span></button></div>
  </header>
  <main id="inhoud">
    <section class="page-hero" id="top" aria-labelledby="page-title">
      <nav class="breadcrumbs" aria-label="{t['crumbs']}"><ol>{crumb_html}</ol></nav>
      <p class="eyebrow"><span class="small-dot"></span> {esc(p['eyebrow'])}</p>
      <h1 id="page-title">{p['h1']}</h1>
      <p class="page-intro">{p['intro']}</p>
      <a class="button button-lime" href="#afspraak">{'Maak een afspraak' if lang == 'nl' else 'Book an appointment'} <span aria-hidden="true">↗</span></a>
    </section>
    {photo_html}
    <article class="section prose">
{p['body']}
    </article>
    {faq_html}
    {rel_html}
    <section class="booking-section section" id="afspraak" aria-labelledby="booking-title">
      <div class="booking-copy"><p class="eyebrow"><span class="small-dot"></span> {t['book_eyebrow']}</p><h2 id="booking-title">{t['book_h2']}</h2><p>{t['book_p']}</p><div class="practical-facts"><div><span>{t['f_price']}</span><p>{t['f_price_v']}</p></div><div><span>{t['f_loc']}</span><p>{t['f_loc_v']}</p></div><div><span>{t['f_time']}</span><p>{t['f_time_v']}</p></div></div><a class="button button-lime booking-link" href="{WA[lang]}" target="_blank" rel="noopener noreferrer">{t['cta']}<span aria-hidden="true">↗</span></a><p class="booking-note">{t['book_note']}</p></div>
    </section>
  </main>
  <footer class="site-footer"><a class="footer-brand" href="{home}">Racketbespannen Utrecht<span>.</span></a><div><p>{t['service']} <a href="https://www.tennisleren.nl/" target="_blank" rel="noopener noreferrer">Tennis Leren Nederland</a></p><p>{t['part']} <a href="https://maninero.com/" target="_blank" rel="noopener noreferrer">Maninero</a></p><p>{t['site_by']} <a href="https://webkaartje.nl/" target="_blank" rel="noopener">Webkaartje.nl</a></p></div><a href="#top">{t['top']} <span aria-hidden="true">↑</span></a></footer>
  <div class="mobile-booking-bar"><span>{t['from_price']}<small>{t['incl']}</small></span><a href="{WA[lang]}" target="_blank" rel="noopener noreferrer">{t['cta_short']} <span aria-hidden="true">↗</span></a></div>
  <script src="/assets/pages.js?v=20261211" defer></script>
</body>
</html>
"""


def strip_tags(s):
    import re
    return re.sub(r"<[^>]+>", "", s)


def sitemap(pages):
    rows = []
    home = {"nl": {"path": "/"}, "en": {"path": "/en/"}}
    for page in [home] + [pages[k] for k in pages if not pages[k].get("noindex")]:
        for lang in ("nl", "en"):
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE}{page[l]["path"]}"/>' for l in ("nl", "en"))
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{page["nl"]["path"]}"/>'
            rows.append(f'<url><loc>{BASE}{page[lang]["path"]}</loc><lastmod>{page.get("lastmod", "2026-12-11")}</lastmod>{alts}</url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")


def main(out):
    pages = all_pages()
    for key, page in pages.items():
        for lang in ("nl", "en"):
            path = page[lang]["path"]
            assert path.endswith("/"), path
            d = os.path.join(out, path.strip("/"))
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
                f.write(render(key, page, pages, lang))
    with open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap(pages))
    print(len(pages), "pages x 2 languages")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site"))
