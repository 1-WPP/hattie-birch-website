#!/usr/bin/env python3
"""Regenerates every HTML page (shared header, footer, free-book band).
Run from the repo root:  python3 _src/build.py
For release day / free runs: change BOOK3_STATUS, ANNOUNCE or LINKS, re-run, push once."""
import html, datetime

DOMAIN = "https://hattiebirch.com"
EMAIL = "hattie@whisperingpinespress.com"
LINKS = {
    "free": "https://BookHip.com/CSSRPQF",
    "b1": "https://www.amazon.com/dp/B0HRQVNHYC",
    "b2": "https://www.amazon.com/dp/B0HRQWPTFW",
    "b3": "https://www.amazon.com/dp/B0HS1BDRLM",
    "series": "https://www.amazon.com/dp/B0HRQT4TSC",
}
BOOK3_STATUS = "live"
BOOK3_DATE = "December 4"
ANNOUNCE = (f'New! <em>The Christmas She Came Home</em> arrives {BOOK3_DATE}. <a href="{LINKS["b3"]}" rel="noopener">Pre-order now</a>'
            if BOOK3_STATUS == "preorder" else
            f'All three Juniper Corners Christmases are out now. <a href="/books.html">Binge the series before Christmas</a>')

NAV = [("index.html", "Home", "/"), ("books.html", "The Books", "/books.html"), ("free-book.html", "Free Book", "/free-book.html"),
       ("about.html", "About", "/about.html"), ("contact.html", "Contact", "/contact.html")]

SNOWBANK = ('<svg class="snowbank" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true">'
            '<path d="M0 50 C120 20 220 70 360 42 C500 14 600 66 760 40 C900 18 1020 64 1160 38 C1280 18 1380 48 1440 36 L1440 90 L0 90 Z" fill="#fff"/></svg>')

SNOWBANK_DOWN = SNOWBANK.replace('class="snowbank"','class="snowbank"')
def e(s): return html.escape(s, quote=True)

def head(title, desc, path):
    canon = DOMAIN + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<link rel="icon" href="/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hattie Birch">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#D11A22">
<link rel="preload" href="/fonts/fraunces-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/dancing-script-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/style.css">
</head>
"""

def header(active):
    cur = ' aria-current="page"'
    items = "".join('<li><a href="%s"%s>%s</a></li>' % (p, cur if f == active else "", n) for f, n, p in NAV)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<div class="announce">{ANNOUNCE}</div>
<header class="site-head"><div class="wrap head-in">
<a class="brand" href="/"><img src="/img/hattie-birch-wordmark.png" width="384" height="40" alt="Hattie Birch"></a>
<nav aria-label="Main"><ul class="nav">{items}</ul></nav>
</div></header>
"""

import random
def birches(side):
    random.seed(1 if side=="l" else 2)
    xs=[30,95,150] if side=="l" else [50,110,170]
    g=""
    for i,x in enumerate(xs):
        w=[22,15,18][i]; top=[0,60,25][i]
        g+=f'<rect x="{x}" y="{top}" width="{w}" height="{620-top}" rx="{w/2}" fill="#FBFBF7"/>'
        y=top+30
        while y<600:
            ln=random.randint(5,int(w*.8)); xo=x+random.choice([0,w-ln])
            g+=f'<rect x="{xo}" y="{y}" width="{ln}" height="{random.choice([3,4,5])}" rx="2" fill="#2A2A2A" opacity=".75"/>'
            y+=random.randint(22,48)
    return f'<svg class="birch birch-{side}" viewBox="0 0 220 620" preserveAspectRatio="xMidYMax meet" aria-hidden="true">{g}</svg>'

def freeband():
    return f"""<section class="freeband" aria-labelledby="free-h"><div class="mittens" aria-hidden="true"></div><div class="snow" aria-hidden="true"></div><div class="wrap"><div class="free-card">
<img src="/img/cover-mitten-tree.jpg" width="190" height="304" alt="Cover of The Mitten Tree, a free Christmas romance by Hattie Birch" loading="lazy">
<div><p class="eyebrow">A free Christmas story for you</p>
<h2 id="free-h">The Mitten Tree</h2>
<p>The new town doctor slid into a snowbank on his first night in Juniper Corners. The bookshop girl has five days to teach him how Christmas is done here. Join Hattie's readers and it's yours, free.</p>
<a class="btn" href="{LINKS['free']}" rel="noopener">Send me my free book</a></div>
</div></div>{SNOWBANK_DOWN}</section>
"""

def footer():
    return f"""<footer class="site-foot"><div class="lights" aria-hidden="true"></div><div class="snow" aria-hidden="true"></div>
<div class="wrap"><div class="foot-in">
<a class="foot-brand" href="/"><img src="/img/hb-badge.png" width="84" height="84" alt="Hattie Birch home" loading="lazy"><span class="script">Your favorite holiday movie, in a book.</span></a>
<ul><li><a href="/books.html">The Books</a></li><li><a href="/free-book.html">Free Book</a></li><li><a href="/about.html">About</a></li><li><a href="/contact.html">Contact</a></li><li><a href="/privacy.html">Privacy</a></li></ul>
</div>
<p class="foot-small">&copy; 2026 Hattie Birch &middot; Clean, cozy small-town Christmas romance</p></div>
</footer>
</body>
</html>
"""

def write(fname, title, desc, path, body, active, band=True):
    out = head(title, desc, path) + header(active) + f'<main id="main">\n{body}</main>\n' + (freeband() if band else "") + footer()
    open(fname, "w", encoding="utf-8").write(out)

def page_hero(script, title, sub=""):
    s = f"<p>{sub}</p>" if sub else ""
    return f"""<section class="page-hero"><div class="lights" aria-hidden="true"></div><div class="snow" aria-hidden="true"></div>
<div class="wrap"><span class="script">{script}</span><h1>{title}</h1>{s}</div>{SNOWBANK}</section>
"""

b3_label = "Pre-order now" if BOOK3_STATUS == "preorder" else "Get the book"
b3_pill = f"Out {BOOK3_DATE}" if BOOK3_STATUS == "preorder" else "New"

ICON = {
 "heart": '<svg viewBox="0 0 24 24" fill="#fff"><path d="M12 21s-7.5-4.6-9.6-9.2C.8 8.2 3 4.5 6.6 4.5c2.1 0 3.6 1.2 5.4 3.2 1.8-2 3.3-3.2 5.4-3.2 3.6 0 5.8 3.7 4.2 7.3C19.5 16.4 12 21 12 21z"/></svg>',
 "flake": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M9 3.5l3 2.5 3-2.5M9 20.5l3-2.5 3 2.5"/></svg>',
 "mug": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M4 9h12v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5V9z"/><path d="M16 11h1.5a2.5 2.5 0 0 1 0 5H16"/><path d="M8 2.5c-.8 1 .8 2 0 3M12 2.5c-.8 1 .8 2 0 3"/></svg>',
 "star": '<svg viewBox="0 0 24 24" fill="#fff"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z"/></svg>',
}

# ---------------- HOME ----------------
home = f"""
<section class="hero"><div class="lights" aria-hidden="true"></div><div class="snow" aria-hidden="true"></div>
<div class="wrap hero-grid">
<div>
<span class="kicker">Clean &amp; cozy small-town Christmas romance</span>
<h1>Your favorite holiday movie, <span class="script">in a book.</span></h1>
<p class="lede">Snowy Vermont, a meddling small town, sparkling banter and a sweet happily ever after by Christmas morning. Grab a blanket and a cocoa. Each one reads in a single cozy evening.</p>
<div class="btn-row"><a class="btn snowy" href="{LINKS['b1']}" rel="noopener">Start with Book 1</a><a class="btn ghost" href="/free-book.html">Get a free story</a></div>
</div>
<div class="fan" aria-label="The three Christmas in Juniper Corners books">
<img class="f1" src="/img/cover-book-2.jpg" width="300" height="480" alt="Snowed In at the Lamplight Inn">
<img class="f3" src="/img/cover-book-3.jpg" width="300" height="480" alt="The Christmas She Came Home">
<img class="f2" src="/img/cover-book-1.jpg" width="300" height="480" alt="The Christmas Tree Arrangement">
</div>
</div>{SNOWBANK}</section>

<section class="block"><div class="wrap center">
<p class="eyebrow">Tonight's cozy read</p>
<h2>Pick your Christmas story</h2>
<p class="intro">Every book in Christmas in Juniper Corners is a complete story with its own couple. Each one plays out like your favorite holiday movie. Start with Book 1, or pick the one that sounds most like you.</p>
<div class="movies">
<article class="movie green"><img src="/img/cover-book-1.jpg" width="300" height="480" alt="Cover of The Christmas Tree Arrangement" loading="lazy">
<span class="pill">Book 1</span><span class="which">The fake-dating one</span>
<h3>The Christmas Tree Arrangement</h3>
<p>A big-city event planner, a grumpy tree farmer, one very good golden retriever, and a fake romance that was never supposed to get real.</p>
<a class="btn green" href="{LINKS['b1']}" rel="noopener">Read it now</a></article>
<article class="movie blue"><img src="/img/cover-book-2.jpg" width="300" height="480" alt="Cover of Snowed In at the Lamplight Inn" loading="lazy">
<span class="pill">Book 2</span><span class="which">The snowed-in one</span>
<h3>Snowed In at the Lamplight Inn</h3>
<p>He hates Christmas. She bakes it for a living. A blizzard just made them roommates at a twinkly country inn.</p>
<a class="btn blue" href="{LINKS['b2']}" rel="noopener">Read it now</a></article>
<article class="movie rose"><img src="/img/cover-book-3.jpg" width="300" height="480" alt="Cover of The Christmas She Came Home" loading="lazy">
<span class="pill">Book 3{" &middot; " + b3_pill if BOOK3_STATUS=="preorder" else ""}</span><span class="which">The second-chance one</span>
<h3>The Christmas She Came Home</h3>
<p>Ten years ago she left him at the train station. This Christmas, his six-year-old has wished her home.</p>
<a class="btn rose" href="{LINKS['b3']}" rel="noopener">{b3_label}</a></article>
</div></div></section>

<section class="block promises"><div class="wrap center">
<p class="eyebrow">The Hattie Birch promise</p>
<h2>All the cozy, none of the cringe</h2>
<div class="promise-grid" style="margin-top:30px">
<div class="promise"><div class="icon i-red">{ICON['heart']}</div><strong>Sweet &amp; clean</strong><span>Swoony kisses, no spice. Nothing you'd need to skip.</span></div>
<div class="promise"><div class="icon i-green">{ICON['flake']}</div><strong>A storybook town</strong><span>Lantern walks, a mitten wishing tree and lovable busybodies.</span></div>
<div class="promise"><div class="icon i-blue">{ICON['mug']}</div><strong>One cozy evening</strong><span>Short, feel-good reads made for a cocoa and a blanket.</span></div>
<div class="promise"><div class="icon i-gold">{ICON['star']}</div><strong>Happily ever after</strong><span>Guaranteed, every single time, by Christmas morning.</span></div>
</div></div></section>

<section class="block"><div class="wrap meet">
<img class="portrait" src="/img/hattie-portrait.jpg" width="320" height="320" alt="Watercolor illustration of Hattie Birch in a cream sweater and red scarf" loading="lazy">
<div><p class="eyebrow">Meet the author</p><h2>Hi, I'm Hattie</h2>
<p>I grew up in a small Vermont town, and now I live in the South, where snow is mostly a rumor. So I write it instead: cozy Christmas romances with banter, small-town meddling, and a happily ever after you can count on.</p>
<a class="btn green" href="/about.html">More about me</a></div>
</div></section>
"""
write("index.html", "Hattie Birch | Sweet Small-Town Christmas Romance",
      "Clean, cozy small-town Christmas romance from Hattie Birch: your favorite holiday movie, in a book. Fake dating, snowed in, second chance. Get a free story.",
      "/", home, "index.html")

# ---------------- BOOKS ----------------
def book(color, img, alt, pill, title, hook, paras, tropes, btn):
    ps = "".join(f"<p>{p}</p>" for p in paras)
    tr = "".join(f"<li>{t}</li>" for t in tropes)
    return f"""<article class="book {color}"><img src="{img}" width="280" height="448" alt="{e(alt)}" loading="lazy">
<div><span class="pill">{pill}</span><h2>{title}</h2><p class="hook">{hook}</p>{ps}<ul class="tropes">{tr}</ul>{btn}</div></article>
"""
books = page_hero("Christmas in Juniper Corners", "The Books", "Sweet, closed-door Christmas romances set in one snowy Vermont town. Each is a complete story with no cliffhanger. Read in order, or start anywhere.")
books += '<div class="wrap" style="padding-top:44px;padding-bottom:30px">'
books += book("gold", "/img/cover-mitten-tree.jpg", "Cover of The Mitten Tree", "Prequel &middot; Free", "The Mitten Tree",
    "The new town doctor wants a quiet Christmas. The bookshop girl has five days to change his mind.",
    ["Before Libby came home, the new town doctor slid into a snowbank on his first night in Juniper Corners, and Birdie's bookish granddaughter got five days to teach him how Christmas is done here. Pie auctions, mitten wishes and one very stubborn snowbank."],
    ["Free for readers", "Bookish heroine", "New in town"],
    f'<a class="btn" href="{LINKS["free"]}" rel="noopener">Get it free</a>')
books += book("green", "/img/cover-book-1.jpg", "Cover of The Christmas Tree Arrangement", "Book 1", "The Christmas Tree Arrangement",
    "She needed a fake boyfriend for two weeks. He needed her to save his Christmas tree farm. Neither of them planned to fall for real.",
    ["Libby Calloway has fourteen days to run her family's Christmas Eve Lantern Gala, dodge the town matchmaker, and get back to Boston for the promotion she's worked her whole life for.",
     "Then her smug high-school ex shows up on the gala committee, and Libby does something desperate. She tells all of Juniper Corners she's dating Wes Hartley: the grumpiest man in town, with a fourth-generation tree farm that needs a very good year.",
     "Skating dates. Sleigh rides. A whole town watching. And mistletoe everywhere."],
    ["Fake dating", "Grumpy / sunshine", "Tree farm", "Sweet &amp; clean"],
    f'<a class="btn green" href="{LINKS["b1"]}" rel="noopener">Read it on Amazon</a><p class="note" style="margin-top:.8em">Free to read in Kindle+.</p>')
books += book("blue", "/img/cover-book-2.jpg", "Cover of Snowed In at the Lamplight Inn", "Book 2", "Snowed In at the Lamplight Inn",
    "He hates Christmas. She bakes it for a living. A blizzard just made them roommates.",
    ["Sophie Calloway has spent her whole life being the one who stayed: the one who bakes the pies for every party in Juniper Corners and never quite gets noticed at any of them.",
     "Then a nor'easter blows LA travel-TV producer Jack Mercer onto the Lamplight Inn's porch, and the roads close for days. Sophie thinks he's just never had a real Christmas, so she's going to give him one: snow-day buns, a bake-off, the lantern walk, and every tradition in town.",
     "But Jack didn't land in Vermont by accident, and his notebook is full of Sophie."],
    ["Snowed in", "Opposites attract", "Baking contest", "Sweet &amp; clean"],
    f'<a class="btn blue" href="{LINKS["b2"]}" rel="noopener">Read it on Amazon</a><p class="note" style="margin-top:.8em">Free to read in Kindle+.</p>')
books += book("rose", "/img/cover-book-3.jpg", "Cover of The Christmas She Came Home", "Book 3" + (f" &middot; {b3_pill}" if BOOK3_STATUS=="preorder" else ""), "The Christmas She Came Home",
    "Ten years ago she left him at the train station. This Christmas his six-year-old has wished her home.",
    ["Rose Delaney has twenty-four days in Juniper Corners and a plan that's mostly verbs: get off the train, sell her grandmother's farmhouse, get back on the train. She is definitely not here to see Theo Calloway.",
     "Theo is the steady carpenter she left on a platform a decade ago. Now he's a widowed dad, the volunteer fire chief, and the man hired to fix her porch.",
     "But six-year-old Pippa has put a wish in the Mitten Tree, and Pippa has never met a no she couldn't wait out."],
    ["Second chance", "Single dad", "Hometown return", "Sweet &amp; clean"],
    f'<a class="btn rose" href="{LINKS["b3"]}" rel="noopener">Read it on Amazon</a><p class="note" style="margin-top:.8em">Free to read in Kindle+.</p>')
books += '</div>'
write("books.html", "The Books | Christmas in Juniper Corners by Hattie Birch",
      "Every Christmas in Juniper Corners book: fake dating at a tree farm, snowed in at an inn, a second chance at the train station, and a free prequel.",
      "/books.html", books, "books.html", band=False)

# ---------------- FREE BOOK ----------------
free = page_hero("A little gift from Juniper Corners", "Your free Christmas story")
free += f"""<section class="block" style="padding-top:20px"><div class="wrap">
<figure class="letter-preview"><img src="/img/newsletter-header.jpg" width="1200" height="400" alt="Hattie Birch newsletter banner: Your favorite holiday movie, in a book">
<figcaption>Hattie's letters arrive looking like this: a little Juniper Corners news, new books, and cozy reads.</figcaption></figure>
<div class="free-card" style="box-shadow:0 18px 50px rgba(0,0,0,.14)">
<img src="/img/cover-mitten-tree.jpg" width="190" height="304" alt="Cover of The Mitten Tree by Hattie Birch">
<div><p class="eyebrow">Free prequel novella</p><h2>The Mitten Tree</h2>
<p>Before Libby came home, the new town doctor slid into a snowbank on his first night in Juniper Corners, and Birdie's bookish granddaughter got five days to teach him how Christmas is done here.</p>
<p>It's yours free when you join Hattie's readers. You'll also hear first about new Juniper Corners books and cozy reads from author friends. Unsubscribe any time.</p>
<a class="btn" href="{LINKS['free']}" rel="noopener">Send me my free book</a>
<p class="note" style="margin-top:1em">Delivered by BookFunnel; emails sent with MailerLite. See the <a href="/privacy.html">privacy page</a>.</p></div>
</div></div></section>
"""
write("free-book.html", "Free Christmas Romance: The Mitten Tree | Hattie Birch",
      "Get The Mitten Tree, a free sweet Christmas romance prequel by Hattie Birch, when you join her readers.",
      "/free-book.html", free, "free-book.html", band=False)

# ---------------- ABOUT ----------------
about = page_hero("Hello, friend", "About Hattie")
about += """<div class="page"><div class="about-grid">
<img class="portrait" src="/img/hattie-portrait.jpg" width="260" height="260" alt="Watercolor illustration of Hattie Birch in a cream sweater and red scarf">
<div>
<p style="font-size:1.25rem"><strong>Hattie Birch writes clean small-town Christmas romances full of banter, slow-burn tension and happily ever afters.</strong></p>
<p>Raised in a small Vermont town and now living in the South, she writes the snow she misses. Every book is a holiday movie you can read in one cozy evening.</p>
<p>Her stories are set in Juniper Corners, Vermont, where the whole town turns out for the lantern walk, wishes hang on a mitten tree, and nobody minds your business quite as thoroughly as Birdie Pruitt does.</p>
<div class="btn-row"><a class="btn" href="/books.html">Meet the books</a><a class="btn green" href="/contact.html">Say hello</a></div>
</div></div>
<figure class="writing"><img src="/img/hattie-writing.jpg" width="900" height="900" alt="Watercolor illustration of Hattie writing at a desk by a snowy window with birch trees, cocoa and string lights" loading="lazy">
<figcaption class="script">Writing the snow I miss</figcaption></figure>
</div>
"""
write("about.html", "About Hattie Birch | Sweet Christmas Romance Author",
      "Hattie Birch writes clean, closed-door small-town Christmas romance set in Juniper Corners, Vermont.", "/about.html", about, "about.html")

# ---------------- CONTACT ----------------
contact = page_hero("Pull up a chair", "Contact Hattie")
contact += f"""<div class="page center">
<p style="font-size:1.2rem">Reading notes, a favorite scene, or a swap or review request? I'd love to hear from you.</p>
<p><a class="btn" href="mailto:{EMAIL}">Email Hattie</a></p>
<p class="note">{EMAIL}<br>I read every message. Replies can take a few days around the holidays.</p></div>
"""
write("contact.html", "Contact | Hattie Birch", "Email Hattie Birch about her Christmas romance books.", "/contact.html", contact, "contact.html")

# ---------------- PRIVACY ----------------
privacy = page_hero("The small print", "Privacy")
privacy += f"""<div class="page">
<p class="note">Last updated November 28, 2026.</p>
<h3>This website</h3>
<p>This site doesn't use cookies, analytics, advertising pixels or sign-up forms. It is hosted on GitHub Pages, which, like any web host, may log technical details such as your IP address when you visit. Fonts and images are served from this site.</p>
<h3>The free book and newsletter</h3>
<p>When you choose "Send me my free book," you go to a sign-up page run by BookFunnel. If you sign up, I receive your email address and first name. I use them to send you The Mitten Tree, to tell you about new books, and to share cozy reads from author friends. Emails are sent through MailerLite. You can unsubscribe at any time with the link at the bottom of every email, and I will never sell or rent your address.</p>
<h3>Links to other sites</h3>
<p>The book buttons go to Amazon, and the free book goes to BookFunnel. Those companies have their own privacy policies.</p>
<h3>Questions or deletion requests</h3>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> and I'll remove your information.</p></div>
"""
write("privacy.html", "Privacy | Hattie Birch", "How Hattie Birch's website and reader newsletter handle your information.", "/privacy.html", privacy, "", band=False)

# ---------------- 404 + sitemap ----------------
nf = page_hero("Oh, snowballs", "That page wandered off") + '<div class="page center"><p>Even in Juniper Corners, things get lost in the snow.</p><p><a class="btn" href="/">Back to the home page</a></p></div>'
write("404.html", "Page not found | Hattie Birch", "Page not found.", "/404.html", nf, "")
today = datetime.date.today().isoformat()
urls = ["/", "/books.html", "/free-book.html", "/about.html", "/contact.html", "/privacy.html"]
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"<url><loc>{DOMAIN}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
open("CNAME", "w").write("hattiebirch.com\n")
open(".nojekyll", "w").write("")
print("built")
