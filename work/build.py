# Generates work/<slug>.html project pages and the cards block for index.html.
# Run: python -X utf8 work/build.py   (from the site folder)
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINKEDIN = "https://www.linkedin.com/in/alisher-tentimishov-6801b1455/"

P = [
  dict(slug="digital-pto", title="Digital PTO", year="2026",
       short="Construction paperwork that fills itself from Telegram.",
       type="AI system · Web app + Telegram bot", role="Design, development, AI",
       stack="React · Supabase · Telegram Bot API · OpenAI",
       url="https://pto-demo-nu.vercel.app", url_label="Open the demo",
       task="On construction sites, engineers spent evenings retyping the same data into work logs, material requests, hidden-work acts and KS-2 / KS-3 forms. Foremen reported by phone, and papers were always late.",
       did=["Telegram bot for foremen: they describe the day’s work in text or a voice note.",
            "AI turns each message into entries in the right logs, requests and acts.",
            "Web cabinet for the engineer, the client’s supervisor and the director, with sign-off for acts.",
            "Estimate, KS-2 / KS-3, drawings, certificates and the as-built registry in one place.",
            "Built-in 5-minute guided tour, so a new user learns it without a call."],
       result="Data is entered once on site and reaches every document automatically.",
       cover="pto-demo", shots=["pto-cabinet"], phone="pto-demo-m", dark=False),
  dict(slug="jewel-ai-seller", title="AI Sales Department", year="2026",
       short="An AI consultant that sells jewelry 24/7 — and a pitch to sell it.",
       type="AI agent · Interactive pitch", role="Product, copy, design, development",
       stack="LLM APIs · WhatsApp / Instagram / Telegram · HTML · CSS · JS",
       url="https://jewel-pitch.vercel.app", url_label="Open the pitch",
       task="Jewelry stores lose buyers at night and on weekends: nobody answers in messengers, and every custom order needs a designer and a photo studio.",
       did=["AI consultant in WhatsApp, Instagram and Telegram: answers in seconds and sends the right part of the collection.",
            "Ad photos generated from simple product shots — no studio.",
            "Custom-design sketches for the client in minutes.",
            "An interactive 9-step pitch site with a live demo chat where the viewer plays the buyer."],
       result="The store owner sees the whole sales flow in 5 minutes, before any meeting.",
       cover="jewel", shots=[], phone="jewel-m", dark=False),
  dict(slug="ayagoz-news", title="Ayagoz News", year="2026",
       short="A digital home for a district newspaper in Kazakhstan.",
       type="News portal · Presentation", role="Design, development, motion",
       stack="React · TypeScript · GSAP · Lenis",
       url="https://ayagoz-demo.vercel.app", url_label="Open the site",
       task="A local newspaper lived only on paper and in a WhatsApp group. Readers, advertisers and the editor needed one place online — in Kazakh.",
       did=["Presentation in Kazakh with scroll animations that explains the idea to the editor.",
            "News portal styled after BBC and NYT: sections, most read, mobile-first.",
            "Classified ads with Kaspi QR payment and an AI moderator (shown as a demo).",
            "Editor panel and a 23-step guided tour of the whole portal."],
       result="The editorial team could click through the real product before ordering it.",
       cover="ayagoz", shots=["ayagoz-portal"], phone="ayagoz-m", dark=False),
  dict(slug="alish-motors", title="Alish Motors", year="2026",
       short="A 3D car dealership site — the car builds itself as you scroll.",
       type="Website · 3D", role="Design, development, 3D",
       stack="Three.js · GSAP · Lenis · Vite",
       url="https://alish-motors.vercel.app", url_label="Open the site",
       task="Car listings all look the same: a gallery and a price. The goal was a page that makes you stop and look at the car.",
       did=["The car is assembled from particles while the page loads.",
            "A real 3D model of the BMW 3 Series that turns and moves with the scroll.",
            "Details, specs and other cars in stock in one smooth story.",
            "Test-drive button on every screen."],
       result="A showroom feel in the browser, on desktop and phone.",
       cover="alish-motors", shots=["alish-motors-2", "alish-motors-3"], phone=None, dark=True),
  dict(slug="lioness-dress", title="Lioness Dress", year="2026",
       short="Online store for a women’s fashion brand.",
       type="E-commerce · Client project", role="Development, design support",
       stack="TanStack Start · Shopify · Vercel",
       url="https://lionessdress.com", url_label="Open the store",
       task="The brand needed its own store with an editorial look, in two languages, with products and checkout managed in Shopify.",
       did=["Storefront connected to Shopify: catalog, cart and checkout.",
            "Russian and English versions.",
            "Size guide, collections and lookbook pages.",
            "Ongoing updates and deploys for the client."],
       result="The brand sells from its own domain and edits products without a developer.",
       cover="lioness", shots=[], phone="lioness-m", dark=True),
  dict(slug="assel-kruszka", title="Assel Kruszka", year="2026",
       short="Luxury fashion store — “Rebellious elegance”.",
       type="E-commerce · Client project", role="Development, deploy, domain",
       stack="TanStack Start · Shopify · Vercel",
       url="https://asselkruszka.com", url_label="Open the store",
       task="A designer label needed a premium online store under its own domain, matching the brand’s style.",
       did=["Storefront with collections and a shop-the-style menu.",
            "Shopify catalog and checkout.",
            "Own domain connected and hosted on Vercel.",
            "Size guide shared with the sister brand Lioness Dress."],
       result="A store that looks like the brand, ready for launch.",
       cover="assel", shots=[], phone="assel-m", dark=False),
]

e = html.escape

def img(name, cls="", alt=""):
    return f'<img src="../img/shots/{name}.webp" alt="{e(alt)}" loading="lazy" class="{cls}" />'

def page(i, p):
    nxt = P[(i + 1) % len(P)]
    did = "".join(f"<li>{e(x)}</li>" for x in p["did"])
    extra = "".join(f'<figure class="shot reveal">{img(s, alt=p["title"])}</figure>' for s in p["shots"])
    phone = ""
    if p["phone"]:
        phone = f'''<div class="pr-phone reveal"><div class="phone">{img(p["phone"], alt=p["title"] + " on mobile")}</div>
        <p>Works on the phone, where most visitors come from.</p></div>'''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{e(p["title"])} — Alisher Tentimishov</title>
  <meta name="description" content="{e(p["short"])}" />
  <meta property="og:title" content="{e(p["title"])} — Alisher Tentimishov" />
  <meta property="og:description" content="{e(p["short"])}" />
  <meta property="og:image" content="https://alisher-portfolio-eta.vercel.app/img/shots/{p["cover"]}.webp" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;400;500&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../style.css?v=16" />
</head>
<body class="pr">
  <header class="nav wrap">
    <a href="../" class="logo" aria-label="Alisher — home">A<span>.</span>T</a>
    <nav class="nav__links" aria-label="Main"><a href="./?p={i}">← All projects</a></nav>
    <a class="nav__cta" href="{LINKEDIN}" target="_blank" rel="noopener">Let's talk <span aria-hidden="true">↗</span></a>
  </header>

  <main>
    <section class="pr-head wrap">
      <span class="pr-num">{i + 1:02d} / {len(P):02d}</span>
      <h1 class="pr-title">{e(p["title"])}</h1>
      <p class="pr-short">{e(p["short"])}</p>
      <dl class="pr-meta">
        <div><dt>Type</dt><dd>{e(p["type"])}</dd></div>
        <div><dt>Role</dt><dd>{e(p["role"])}</dd></div>
        <div><dt>Year</dt><dd>{p["year"]}</dd></div>
        <div><dt>Stack</dt><dd>{e(p["stack"])}</dd></div>
      </dl>
      <a class="pr-live" href="{p["url"]}" target="_blank" rel="noopener">{e(p["url_label"])} <span aria-hidden="true">↗</span></a>
    </section>

    <figure class="pr-cover wrap"><div class="browser"><i></i><i></i><i></i></div>{img(p["cover"], alt=p["title"])}</figure>

    <section class="pr-body wrap">
      <div class="reveal"><h2>The task</h2><p>{e(p["task"])}</p></div>
      <div class="reveal"><h2>What I built</h2><ul>{did}</ul></div>
      <div class="reveal"><h2>Result</h2><p class="pr-result">{e(p["result"])}</p></div>
    </section>

    <section class="pr-gallery wrap">{extra}{phone}</section>

    <a class="pr-next wrap" href="{nxt["slug"]}.html">
      <span>Next project</span>
      <strong>{e(nxt["title"])} <span aria-hidden="true">→</span></strong>
    </a>
  </main>

  <footer class="wrap footer">
    <span>© 2026 Alisher Tentimishov</span>
    <span>AI Automation Engineer</span>
  </footer>
  <script>
    const io = new IntersectionObserver((es) => es.forEach(x => {{ if (x.isIntersecting) {{ x.target.classList.add('in'); io.unobserve(x.target); }} }}), {{ threshold: 0.12 }});
    document.querySelectorAll('.reveal').forEach(el => io.observe(el));
  </script>
</body>
</html>
'''

for i, p in enumerate(P):
    (ROOT / "work" / f'{p["slug"]}.html').write_text(page(i, p), encoding="utf-8")

def shelf():
    items = "\n".join(
        f'''      <a class="rc" href="{p["slug"]}.html" draggable="false">
        <figure class="rc__img"><img src="../img/shots/{p["cover"]}.webp" alt="{e(p["title"])}" draggable="false" loading="lazy" /></figure>
        <div class="rc__meta"><span>{i + 1:02d}</span><span>{p["year"]}</span></div>
        <h2>{e(p["title"])}</h2>
        <p>{e(p["short"])}</p>
        <span class="rc__go">View project <i aria-hidden="true">↗</i></span>
      </a>''' for i, p in enumerate(P))
    names = "".join(f'<button type="button" data-go="{i}">{e(p["title"])}</button>' for i, p in enumerate(P))
    tpl = (ROOT / "work" / "shelf.tpl.html").read_text(encoding="utf-8")
    return (tpl.replace("{{ITEMS}}", items).replace("{{NAMES}}", names)
               .replace("{{TOTAL}}", f"{len(P):02d}").replace("{{LINKEDIN}}", LINKEDIN))

(ROOT / "work" / "index.html").write_text(shelf(), encoding="utf-8")

cards = "\n".join(
    f'''        <a class="card reveal" href="work/{p["slug"]}.html">
          <figure class="card__img"><img src="img/shots/{p["cover"]}.webp" alt="{e(p["title"])}" loading="lazy" /></figure>
          <div class="card__row"><span class="card__n">{i + 1:02d}</span><h3>{e(p["title"])}</h3><span class="card__year">{p["year"]}</span><span class="card__go" aria-hidden="true">↗</span></div>
          <p>{e(p["short"])}</p>
        </a>''' for i, p in enumerate(P))

idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
s = re.sub(r'(<!-- CARDS -->).*?(<!-- /CARDS -->)', lambda m: m.group(1) + "\n" + cards + "\n        " + m.group(2), s, flags=re.S)
idx.write_text(s, encoding="utf-8")
print("ok", len(P))
