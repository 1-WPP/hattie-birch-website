#!/usr/bin/env python3
"""Regenerates the site's HTML pages from one place (shared header, footer, free-book band).
Run from the repo root:  python3 _src/build.py
Update BOOKS / LINKS below for release-day or free-run changes, then re-run."""
import os, html, datetime

DOMAIN = "https://hattiebirch.com"
EMAIL = "hattie@whisperingpinespress.com"
LINKS = {
    "free": "https://BookHip.com/CSSRPQF",
    "b1": "https://www.amazon.com/dp/B0HRQVNHYC",
    "b2": "https://www.amazon.com/dp/B0HRQWPTFW",
    "b3": "https://www.amazon.com/dp/B0HS1BDRLM",
    "series": "https://www.amazon.com/dp/B0HRQT4TSC",
}
# Book 3 status: "preorder" until release day, then "live". Switch here and re-run.
BOOK3_STATUS = "preorder"
BOOK3_DATE = "December 4, 2026"

# Optional banner (e.g. free run). Empty string = none.
BANNER = ""

NAV = [("index.html", "Home", "/"), ("books.html", "Books", "/books.html"), ("free-book.html", "Free book", "/free-book.html"),
       ("about.html", "About", "/about.html"), ("contact.html", "Contact", "/contact.html")]

def e(s): return html.escape(s, quote=True)

def head(title, desc, path, extra=""):
    canon = DOMAIN + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hattie Birch">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FDF8EC">
<link rel="preload" href="/fonts/fraunces-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/style.css">
{extra}</head>
"""

def header(active):
    cur = ' aria-current="page"'
    items = "".join('<li><a href="%s"%s>%s</a></li>' % (p, cur if f == active else "", n) for f, n, p in NAV)
    banner = f'<div class="banner"><div class="wrap"><p>{BANNER}</p></div></div>' if BANNER else ""
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
{banner}<header class="site-head"><div class="wrap head-in">
<a class="brand" href="/">Hattie Birch</a>
<nav aria-label="Main"><ul class="nav">{items}</ul></nav>
</div><div class="lights" aria-hidden="true"></div></header>
"""

def freeband():
    return f"""<section class="freeband" aria-labelledby="free-h"><div class="wrap band-grid">
<img class="cover" src="/img/cover-mitten-tree.jpg" width="120" height="192" alt="Cover of The Mitten Tree, a free Christmas romance prequel by Hattie Birch" loading="lazy">
<div><h2 id="free-h">Get The Mitten Tree free</h2>
<p>Join Hattie's readers and the free prequel to the Juniper Corners series is yours. A new town doctor, a snowbank, and five days to learn how Christmas is done here.</p>
<a class="btn" href="{LINKS['free']}" rel="noopener">Send me the free book</a></div>
</div></section>
"""

def footer():
    return f"""<footer class="site-foot"><div class="wrap foot-in">
<div>&copy; 2026 Hattie Birch &middot; Clean &amp; cozy Christmas romance</div>
<ul><li><a href="/books.html">Books</a></li><li><a href="/free-book.html">Free book</a></li><li><a href="/contact.html">Contact</a></li><li><a href="/privacy.html">Privacy</a></li></ul>
</div></footer>
</body>
</html>
"""

def page(fname, title, desc, path, body, active, extra=""):
    out = head(title, desc, path, extra) + header(active) + f'<main id="main">\n{body}</main>\n' + freeband() + footer()
    with open(fname, "w", encoding="utf-8") as f: f.write(out)

b3_btn = f'<a class="btn" href="{LINKS["b3"]}" rel="noopener">{"Pre-order on Amazon" if BOOK3_STATUS=="preorder" else "Read on Amazon"}</a>'
b3_tag = f'Book 3 &middot; Pre-order, out {BOOK3_DATE}' if BOOK3_STATUS == "preorder" else "Book 3"

# ---------------- HOME ----------------
home = f"""
<section class="hero"><div class="wrap hero-grid">
<div class="hero-text">
<p class="eyebrow">Clean &amp; cozy Christmas romance</p>
<h1>Your favorite holiday movie, in a book.</h1>
<p class="lede">Small-town Christmas romances full of banter, slow-burn tension and a happily ever after you can count on. Sweet, closed-door, and short enough to finish in one cozy evening.</p>
<div class="btn-row"><a class="btn" href="{LINKS['b1']}" rel="noopener">Start with Book 1</a><a class="btn alt" href="/free-book.html">Get the free prequel</a></div>
</div>
<div><img class="cover" src="/img/cover-book-1.jpg" width="340" height="544" alt="Cover of The Christmas Tree Arrangement by Hattie Birch: a flannel-shirted tree farmer carrying a fir, a woman in a red scarf, and a golden retriever in the snow"></div>
</div></section>

<section class="block sand"><div class="wrap">
<h2 class="center">Welcome to Juniper Corners, Vermont</h2>
<p class="lede center" style="margin:0 auto">A snowy little town where a fir on the green is hung with mittens and every mitten holds a wish. Each book has its own couple and its own happily ever after, so you can start anywhere.</p>
<div class="promise">
<div><strong>Clean romance</strong>Kisses only, no spice, and a guaranteed happily ever after.</div>
<div><strong>Banter first</strong>Fake dating, grumpy and sunshine, snowed-in strangers, second chances.</div>
<div><strong>One town</strong>Meddling neighbors, lantern walks, and a matchmaker named Birdie.</div>
</div></div></section>

<section class="block"><div class="wrap">
<h2 class="center">The series, in reading order</h2>
<div class="series">
<article class="card"><img class="cover" src="/img/cover-book-1.jpg" width="300" height="480" alt="Cover of The Christmas Tree Arrangement" loading="lazy"><span class="tag">Book 1 &middot; Start here</span><h3>The Christmas Tree Arrangement</h3><p>She needed a fake boyfriend for two weeks. He needed her to save his Christmas tree farm.</p><a class="btn" href="{LINKS['b1']}" rel="noopener">Read Book 1</a></article>
<article class="card"><img class="cover" src="/img/cover-book-2.jpg" width="300" height="480" alt="Cover of Snowed In at the Lamplight Inn" loading="lazy"><span class="tag">Book 2 &middot; New</span><h3>Snowed In at the Lamplight Inn</h3><p>He hates Christmas. She bakes it for a living. A blizzard just made them roommates.</p><a class="btn" href="{LINKS['b2']}" rel="noopener">Read Book 2</a></article>
<article class="card"><img class="cover" src="/img/cover-book-3.jpg" width="300" height="480" alt="Cover of The Christmas She Came Home" loading="lazy"><span class="tag">{b3_tag}</span><h3>The Christmas She Came Home</h3><p>Ten years ago she left him at the train station. This Christmas his six-year-old has wished her home.</p>{b3_btn}</article>
</div>
<p class="center note" style="margin-top:28px">Also in Kindle+. <a href="/books.html">See all the books and the free prequel</a>.</p>
</div></section>
"""
page("index.html", "Hattie Birch | Clean & Cozy Small-Town Christmas Romance",
     "Clean small-town Christmas romance novellas from Hattie Birch: fake dating, grumpy and sunshine, snowed in, second chance. Start the Juniper Corners series or get the free prequel.",
     "/", home, "index.html")

# ---------------- BOOKS ----------------
def book(img, w_alt, tag, title, hook, paras, tropes, btn, badge=""):
    ps = "".join(f"<p>{p}</p>" for p in paras)
    tr = "".join(f"<li>{t}</li>" for t in tropes)
    return f"""<article class="book"><div><img class="cover" src="{img}" width="260" height="416" alt="{e(w_alt)}" loading="lazy"></div>
<div><span class="tag">{tag}</span>{badge}<h2 style="color:var(--cocoa)">{title}</h2><p class="hook">{hook}</p>{ps}<ul class="tropes">{tr}</ul>{btn}</div></article>
"""
books = '<div class="wrap page" style="max-width:1080px;padding-bottom:20px"><h1>The books</h1><p class="lede">Christmas in Juniper Corners is a series of clean, closed-door Christmas romance novellas. Each book is a complete story with its own couple and no cliffhanger. Read them in order or jump in anywhere.</p></div><div class="wrap">'
books += book("/img/cover-mitten-tree.jpg", "Cover of The Mitten Tree by Hattie Birch", "Prequel &middot; Free", "The Mitten Tree",
    "Before Libby came home, the new town doctor slid into a snowbank on his first night in Juniper Corners.",
    ["Birdie's bookish granddaughter has five days to teach him how Christmas is done here. A sweet, bookish prequel with pie auctions, mitten wishes and one very stubborn snowbank."],
    ["Free for readers", "Novella prequel", "Small-town Vermont"],
    f'<div class="btn-row"><a class="btn" href="{LINKS["free"]}" rel="noopener">Get it free</a></div>')
books += book("/img/cover-book-1.jpg", "Cover of The Christmas Tree Arrangement by Hattie Birch", "Book 1", "The Christmas Tree Arrangement",
    "She needed a fake boyfriend for two weeks. He needed her to save his Christmas tree farm. Neither of them planned to fall for real.",
    ["Libby Calloway has fourteen days to run her family's Christmas Eve Lantern Gala, dodge the town matchmaker, and get back to Boston for the promotion she's worked her whole life for.",
     "Then her smug high-school ex shows up on the gala committee, and Libby does something desperate. She tells all of Juniper Corners she's dating Wes Hartley.",
     "Wes is the grumpiest man in town: a man of few words, many flannel shirts, and a fourth-generation tree farm that needs a very good year. He'll play along, for a price.",
     "Skating dates. Sleigh rides. A whole town watching. And mistletoe everywhere. It was supposed to be an arrangement. It's starting to feel like Christmas."],
    ["Fake dating", "Grumpy / sunshine", "Small-town Vermont", "Closed door"],
    f'<div class="btn-row"><a class="btn" href="{LINKS["b1"]}" rel="noopener">Read on Amazon</a></div><p class="note" style="margin-top:.8em">Also in Kindle+.</p>')
books += book("/img/cover-book-2.jpg", "Cover of Snowed In at the Lamplight Inn by Hattie Birch", "Book 2", "Snowed In at the Lamplight Inn",
    "He hates Christmas. She bakes it for a living. A blizzard just made them roommates.",
    ["Sophie Calloway has spent her whole life being the one who stayed: the reliable one, the one who bakes the pies for every party in Juniper Corners and never quite gets noticed at any of them.",
     "Then a December nor'easter blows Jack Mercer onto the Lamplight Inn's porch, and the roads close for days. Jack is an LA travel-TV producer who decided Christmas is a stage set. Sophie thinks he's just never had a real one, so she's going to give him one: snow-day buns, a bake-off, the lantern walk, and every tradition Juniper Corners has.",
     "But Jack didn't land in Vermont by accident, and his notebook is full of Sophie."],
    ["Snowed in", "Opposites attract", "Baking contest", "Closed door"],
    f'<div class="btn-row"><a class="btn" href="{LINKS["b2"]}" rel="noopener">Read on Amazon</a></div><p class="note" style="margin-top:.8em">Also in Kindle+.</p>')
books += book("/img/cover-book-3.jpg", "Cover of The Christmas She Came Home by Hattie Birch", b3_tag, "The Christmas She Came Home",
    "Ten years ago she left him at the train station. This Christmas his six-year-old has wished her home.",
    ["Rose Delaney has twenty-four days in Juniper Corners and a plan that's mostly verbs: get off the train, sell her grandmother's farmhouse, get back on the train. She is not here to sing. She is definitely not here to see Theo Calloway.",
     "Theo is the steady, quiet carpenter she left on a platform a decade ago. Now he's a widowed dad, the volunteer fire chief, and the man the realtor hired to fix her porch.",
     "But six-year-old Pippa has put a wish in the Mitten Tree, and Pippa has never met a no she couldn't wait out."],
    ["Second chance", "Single dad", "Hometown return", "Closed door"],
    f'<div class="btn-row">{b3_btn}</div>' + (f'<p class="note" style="margin-top:.8em">Releases {BOOK3_DATE}.</p>' if BOOK3_STATUS=="preorder" else ""))
books += '<p class="note" style="padding:10px 0 30px">All books are clean romance: kisses only, no spice, and a happily ever after.</p></div>'
page("books.html", "Books | Christmas in Juniper Corners by Hattie Birch",
     "Every Christmas in Juniper Corners book in reading order: fake dating at a tree farm, snowed in at an inn, a second chance at the train station, and a free prequel.",
     "/books.html", books, "books.html")

# ---------------- FREE BOOK ----------------
free = f"""<section class="block"><div class="wrap hero-grid free-grid">
<div><img class="cover" src="/img/cover-mitten-tree.jpg" width="340" height="544" alt="Cover of The Mitten Tree, a free prequel novella by Hattie Birch" style="max-width:320px;margin:0 auto"></div>
<div><p class="eyebrow">Free prequel novella</p><h1>The Mitten Tree</h1>
<p class="lede">Before Libby came home, the new town doctor slid into a snowbank on his first night in Juniper Corners, and Birdie's bookish granddaughter got five days to teach him how Christmas is done here.</p>
<p>It's yours free when you join Hattie's readers. You'll also hear about new Juniper Corners Christmases and get cozy reads from author friends. Unsubscribe any time.</p>
<div class="btn-row"><a class="btn" href="{LINKS['free']}" rel="noopener">Send me the free book</a></div>
<p class="note" style="margin-top:1em">You'll be taken to a secure sign-up page run by BookFunnel. Hattie's emails go out through MailerLite. See the <a href="/privacy.html">privacy page</a>.</p></div>
</div></section>
"""
out = head("Free Book: The Mitten Tree | Hattie Birch", "Get The Mitten Tree, a free sweet Christmas romance prequel by Hattie Birch, when you join her readers.", "/free-book.html") + header("free-book.html") + f'<main id="main">\n{free}</main>\n' + footer()
open("free-book.html", "w", encoding="utf-8").write(out)

# ---------------- ABOUT ----------------
about = """<div class="wrap"><div class="page"><h1>About Hattie</h1>
<div class="about-grid">
<svg class="badge-art" viewBox="0 0 64 64" role="img" aria-label="Hattie Birch monogram"><circle cx="32" cy="32" r="30" fill="#D11A22" stroke="#E8B04A" stroke-width="3"/><text x="32" y="41" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="26" fill="#FDF8EC">HB</text></svg>
<div>
<p class="lede">Hattie Birch writes clean small-town Christmas romances full of banter, slow-burn tension, and happily ever afters.</p>
<p>Raised in a small Vermont town and now living in the South, she writes the snow she misses. Every book is a holiday movie you can read in one cozy evening.</p>
<p>Her stories are set in Juniper Corners, Vermont, where the whole town turns out for the lantern walk and nobody minds your business quite as thoroughly as Birdie Pruitt does. They are closed-door: kisses, banter, and a happily ever after, with nothing you'd need to skip.</p>
<div class="btn-row"><a class="btn" href="/books.html">See the books</a><a class="btn alt" href="/contact.html">Say hello</a></div>
</div></div></div></div>
"""
page("about.html", "About Hattie Birch | Clean Christmas Romance Author",
     "Hattie Birch writes clean, closed-door small-town Christmas romance set in Juniper Corners, Vermont. Raised in Vermont, now living in the South.", "/about.html", about, "about.html")

# ---------------- CONTACT ----------------
contact = f"""<div class="wrap"><div class="page"><h1>Contact</h1>
<p class="lede">Reading notes, a lost mitten, or a swap or review request? I'd love to hear from you.</p>
<p><a class="btn" href="mailto:{EMAIL}">Email Hattie</a></p>
<p class="note">{EMAIL}</p>
<p>I read every message. Replies can take a few days around the holidays.</p></div></div>
"""
page("contact.html", "Contact | Hattie Birch", "Email Hattie Birch about her Christmas romance novels, reader notes, or swaps.", "/contact.html", contact, "contact.html")

# ---------------- PRIVACY ----------------
privacy = f"""<div class="wrap"><div class="page"><h1>Privacy</h1>
<p class="note">Last updated November 28, 2026.</p>
<h3>This website</h3>
<p>This site doesn't use cookies, analytics, advertising pixels, or sign-up forms. It is hosted on GitHub Pages, which, like any web host, may log technical details such as your IP address when you visit. Fonts and images are served from this site, not from other companies.</p>
<h3>The free book and newsletter</h3>
<p>When you choose "Send me the free book," you go to a sign-up page run by BookFunnel. If you sign up, I receive your email address and first name. I use them to send you The Mitten Tree, to tell you about new books, and to share cozy reads from author friends. Emails are sent through MailerLite. You can unsubscribe at any time with the link at the bottom of every email, and I will not sell or rent your address.</p>
<h3>Links to other sites</h3>
<p>The buy buttons go to Amazon, and the free book goes to BookFunnel. Those companies have their own privacy policies.</p>
<h3>Questions or deletion requests</h3>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> and I'll remove your information.</p></div></div>
"""
page("privacy.html", "Privacy | Hattie Birch", "How Hattie Birch's website and reader newsletter handle your information.", "/privacy.html", privacy, "privacy.html")

# ---------------- 404, sitemap, robots, CNAME ----------------
notfound = """<div class="wrap"><div class="page center" style="margin:0 auto"><h1>That page wandered off.</h1><p class="lede">Even in Juniper Corners, things get lost in the snow.</p><p><a class="btn" href="/">Back to the home page</a></p></div></div>"""
page("404.html", "Page not found | Hattie Birch", "Page not found.", "/404.html", notfound, "")
today = datetime.date.today().isoformat()
urls = ["/", "/books.html", "/free-book.html", "/about.html", "/contact.html", "/privacy.html"]
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"<url><loc>{DOMAIN}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
open("CNAME", "w").write("hattiebirch.com\n")
open(".nojekyll", "w").write("")
print("built")
