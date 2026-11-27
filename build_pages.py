#!/usr/bin/env python3
"""Generate About/Services/Work/Training/Contact pages sharing the homepage design."""
import pathlib
ROOT = pathlib.Path(__file__).parent

def header(active, title, desc):
    links = [("index.html","Home"),("about.html","About"),("services.html","Services"),("work.html","Work"),("training.html","Training"),("contact.html","Contact")]
    nav = "".join(f'<a href="{h}"{" class=\"is-active\"" if h==active else ""}>{t}</a>' for h,t in links)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title} — Temidayo Aboriomoh</title>
<meta name="description" content="{desc}" />
<meta property="og:title" content="{title} — Temidayo Aboriomoh" />
<meta property="og:description" content="{desc}" />
<meta property="og:image" content="assets/images/logo-banner.jpg" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css" />
<link rel="icon" href="assets/images/favicon.png" />
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header" id="top">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="Temidayo Aboriomoh home">
      <img class="brand-logo" src="assets/images/logo.jpg" alt="Temidayo Aboriomoh logo" width="48" height="48" />
      <span class="brand-text">Temidayo<strong>Aboriomoh</strong></span>
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span></span><span></span><span></span></button>
    <nav class="site-nav" id="site-nav" aria-label="Primary">{nav}
      <a class="btn btn-dark btn-sm" href="contact.html">Start a Project</a>
    </nav>
  </div>
</header>
<main id="main">
"""

FOOTER = """</main>
<footer class="site-footer">
  <div class="container footer-inner">
    <p>© <span id="year"></span> Temidayo Aboriomoh — Digital Growth &amp; Marketing Strategist. Built with WordPress, Elementor &amp; AI — no camera, no crew, no stress.</p>
    <nav><a href="about.html">About</a><a href="services.html">Services</a><a href="work.html">Work</a><a href="training.html">Training</a><a href="contact.html">Contact</a></nav>
  </div>
</footer>
<a class="wa-float" href="https://wa.me/2347031084385" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">WhatsApp</a>
<script src="assets/js/main.js"></script>
</body>
</html>
"""

def page_hero(eyebrow, h1, lead):
    return f'<section class="page-hero"><div class="container"><p class="eyebrow light">{eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p></div></section>\n'

# ---------- ABOUT ----------
about = header("about.html","About","About Temidayo Aboriomoh — Digital Growth & Marketing Strategist. WordPress developer, hosting manager, SEO strategist, AI video creator and trainer. 300+ students trained.")
about += page_hero("About","Digital Growth &amp; Marketing Strategist.","I build websites that sell. I create AI videos that stop the scroll. I train people to do both.")
about += """<section class="section"><div class="container split">
<div><p class="eyebrow">Here's a bit about me</p><h2>Designing simple systems that grow real businesses.</h2>
<p>I help individuals and businesses across Nigeria and Africa get online, get seen, and get paid — without code stress. I specialise in WordPress with Elementor, secure WHM/cPanel hosting management, technical SEO for African markets, and AI-powered content that businesses actually use.</p>
<p>I also run practical no-code and AI video training cohorts. I have trained 300+ students through government-funded digital skills programmes, and I teach clients how to use AI in their daily workflows — content, chatbots, automation and video.</p>
<p>No-code development means building fully functional, professional websites using visual tools like Elementor — without writing code. It is faster, more affordable, and easily editable.</p>
<div class="hero-actions"><a class="btn btn-lime" href="contact.html">Start a Project →</a><a class="btn btn-outline" href="work.html">View My Work</a></div></div>
<div><img class="banner-img" src="assets/images/headshot.jpg" alt="Portrait of Temidayo Aboriomoh" loading="lazy" />
<dl class="about-facts" style="margin-top:1rem">
<div><dt>Speciality</dt><dd>WordPress, AI Video &amp; Training</dd></div>
<div><dt>Location</dt><dd>Nigeria — working across Africa</dd></div>
<div><dt>Delivery</dt><dd>5–14 business days</dd></div>
<div><dt>Students</dt><dd>300+ trained</dd></div>
<div><dt>Response</dt><dd>Within 24 hours</dd></div>
<div><dt>Tools</dt><dd>Elementor, Google, Meta Ads, AI tools</dd></div>
</dl></div></div></section>
<section class="section section-alt"><div class="container"><p class="eyebrow">In the studio &amp; in the office</p><h2>Real work. Real photos.</h2>
<div class="gallery">
<figure><img src="assets/images/working-smile.jpg" alt="Temidayo Aboriomoh smiling at his laptop" loading="lazy" /><figcaption>Building &amp; creating</figcaption></figure>
<figure><img src="assets/images/office-scallop.jpg" alt="Temidayo Aboriomoh working at Scallop Media and Technology office" loading="lazy" /><figcaption>Scallop Media &amp; Technology</figcaption></figure>
<figure><img src="assets/images/working-focus.jpg" alt="Temidayo Aboriomoh focused on laptop work" loading="lazy" /><figcaption>Focused delivery</figcaption></figure>
<figure><img src="assets/images/portrait-casual.jpg" alt="Portrait of Temidayo Aboriomoh" loading="lazy" /><figcaption>Temidayo Aboriomoh</figcaption></figure>
</div></div></section>
<section class="section"><div class="container split">
<div><p class="eyebrow">Experience</p><h2>Trainer. Builder. Creator.</h2><div class="timeline">
<div class="t-item"><span>Trainer</span><h3>AI Video Creation Master Class 1.0</h3><p>Dec 4–6, 2026 • Google Meet • Script, create and publish with AI.</p></div>
<div class="t-item"><span>Trainer</span><h3>Youth For Christ 3-Day Skills Training</h3><p>27–29 Nov 2026 • Ghana • Digital Marketing + AI Video.</p></div>
<div class="t-item"><span>Developer</span><h3>WordPress &amp; Hosting — Legitimate Hosting</h3><p>WordPress/Elementor builds and WHM/cPanel management for clients across Nigeria and Africa.</p></div>
<div class="t-item"><span>Trainer</span><h3>Government-funded Digital Skills Programmes</h3><p>300+ students trained in practical no-code and digital skills.</p></div>
</div></div>
<div><p class="eyebrow">Connect</p><h2>Find me everywhere.</h2>
<ul class="contact-list" style="color:var(--ink)">
<li><strong>WhatsApp:</strong> <a style="color:#65A30D" href="https://wa.me/2347031084385" target="_blank" rel="noopener">07031084385</a></li>
<li><strong>Email:</strong> support@legitimatehosting.com • aboriomohtemidayo6@gmail.com</li>
<li><strong>All links:</strong> <a style="color:#65A30D" href="https://linktr.ee/temidayoaboriomoh" target="_blank" rel="noopener">linktr.ee/temidayoaboriomoh</a></li>
</ul>
<p><a class="text-link" href="https://www.linkedin.com/in/aboriomoh-temidayo" target="_blank" rel="noopener">LinkedIn</a> • <a class="text-link" href="https://web.facebook.com/temidayoaboriomoh" target="_blank" rel="noopener">Facebook</a> • <a class="text-link" href="https://www.instagram.com/temidayoaboriomoh/" target="_blank" rel="noopener">Instagram</a> • <a class="text-link" href="https://www.tiktok.com/@aboriomohtemidayo" target="_blank" rel="noopener">TikTok</a> • <a class="text-link" href="https://x.com/ABORIOMOHTEMID1" target="_blank" rel="noopener">X</a> • <a class="text-link" href="https://www.youtube.com/@temidayoaboriomoh" target="_blank" rel="noopener">YouTube</a></p>
<img class="banner-img" src="assets/images/logo-banner.jpg" alt="Temidayo Aboriomoh — Digital Growth and Marketing Strategist" loading="lazy" />
</div></div></section>
"""
about += FOOTER
(ROOT/"about.html").write_text(about)

# ---------- SERVICES ----------
services_data = [
 ("wordpress","WordPress & No-Code Websites","Fully functional, professional websites with Elementor — no code needed. Faster, affordable and easy for you to edit.","5–14 days • Custom quote","WordPress%20Website"),
 ("hosting","Hosting & WHM/cPanel Management","Full WHM/cPanel hosting management including server setup, domain management, security hardening and speed optimisation. Ongoing maintenance packages include updates, backups, security monitoring and content changes.","Setup + maintenance plans","Hosting%20%2F%20WHM-cPanel"),
 ("seo","SEO & Digital Growth","Technical SEO, on-page optimisation, keyword research and local SEO strategies tailored to Nigerian and African markets.","Audit → Fix → Rank","SEO%20%26%20Growth"),
 ("ai-video","AI Video Creation","UGC ads, talking heads, AI podcasts and viral AI movies — scripted, created and edited with AI workflows. I incorporate AI tools for content creation, chatbots, automation and training.","Ads • Social • Training content","AI%20Video%20Creation"),
 ("branding","Visual Branding & Design","Clean brand visuals, flyers, landing pages and social assets that make your business look trusted.","Brand • Flyers • Landing pages","Branding%20%26%20Design"),
 ("training","Digital Skills Training","Practical cohorts for individuals and groups — websites, AI video, ads and productivity. 300+ students trained through government-funded programmes.","Cohorts • Teams • 1-on-1","Training%20%2F%20Master%20Class"),
]
sv = header("services.html","Services","Services by Temidayo Aboriomoh: WordPress websites, WHM/cPanel hosting, SEO, AI video, branding and training. 5–14 day delivery.")
sv += page_hero("Services","Services built for speed, sales and skill.","Most projects are completed in 5–14 business days. Pricing is custom-quoted — contact me for a detailed quote.")
sv += '<section class="section"><div class="container">'
for i,(sid,t,d,meta,q) in enumerate(services_data,1):
    sv += f'<article class="service-detail" id="{sid}"><span class="num">0{i}</span><h2>{t}</h2><p>{d}</p><p class="meta">{meta}</p><a class="btn btn-lime" href="contact.html?service={q}">Get a Quote →</a></article>\n'
sv += """<div class="cta-band"><p><strong>Have an idea?</strong> Let's bring it to digital life.</p><a class="btn btn-dark" href="contact.html">Start a Project →</a></div>
</div></section>"""
sv += FOOTER
(ROOT/"services.html").write_text(sv)
print("about + services done")

# ---------- WORK (portfolio, video-ready) ----------
# HOW TO ADD YOUR VIDEOS: replace data-youtube="" with your YouTube video ID
# (the part after watch?v= in the URL). Example: data-youtube="dQw4w9WgXcQ"
# Replace href="#" on "Watch / View live" with your real portfolio/video link.
projects = [
 ("web training","AI Video Creation Master Class 1.0","Landing page • Promo system • Dec 4–6, 2026","Creators watch AI videos but never publish.","Landing page, curriculum packaging and promo videos.","A complete enrolment funnel — script ideas, AI workflows, UGC/ads/podcasts and monetisation."),
 ("video","Bentlab Kids — Psalm 23 Musical","80s • 16:9 • KJV verse-by-verse","Kids need Bible songs they can sing and remember.","Script-first production, locked cast, upbeat musical.","Full 80-second musical kids can dance and memorise."),
 ("training video","Youth For Christ — 3-Day Skills Training","Trainer • 27–29 Nov 2026 • Google Meet","Youth scroll all day, create nothing.","Trainer for Digital Marketing + AI Video.","7 skills in 3 days — UGC ads, talking heads, AI movies, podcasts and free tools."),
 ("video web","God's Heritage Fellowship — Gathering 7.0","Announcement campaign • 18 Dec 2026","Parents need a clear December invitation.","Flyer, announcement and reveal videos.","A bold parent-focused campaign ending on the exact event flyer."),
 ("video","Internal Affairs Anatomy","Portrait • 30–60s episodes","Health facts are ignored when dull.","Narrated anatomy episodes, one file per episode.","Short, sharp health messages people finish and share."),
 ("video","The Billionaire's Blind Date","10 episodes • 30s • 9:16 vertical","Vertical drama needs locked faces every clip.","Story, character bible and step-by-step production.","A 10-episode photorealistic micro-drama built clip by clip."),
]
wk = header("work.html","Work","Selected work by Temidayo Aboriomoh — websites, AI videos and training with outcomes. Watch videos on YouTube @temidayoaboriomoh.")
wk += page_hero("Portfolio","Selected work — with outcomes, not just thumbnails.","Add your YouTube video ID to any card (see README) and the video plays here. Full videos: youtube.com/@temidayoaboriomoh")
wk += """<section class="section section-alt"><div class="container">
<div class="filters" role="group" aria-label="Filter projects">
<button class="filter is-active" data-filter="all">All</button>
<button class="filter" data-filter="web">Web</button>
<button class="filter" data-filter="video">AI Video</button>
<button class="filter" data-filter="training">Training</button>
</div>
<p class="note">Portfolio links: <a class="text-link" href="https://www.youtube.com/@temidayoaboriomoh" target="_blank" rel="noopener">YouTube @temidayoaboriomoh</a> • <a class="text-link" href="https://linktr.ee/temidayoaboriomoh" target="_blank" rel="noopener">All links (Linktree)</a> • <a class="text-link" href="https://www.tiktok.com/@aboriomohtemidayo" target="_blank" rel="noopener">TikTok</a></p>
<div class="grid-3" id="project-grid">
"""
for cat,t,meta,prob,role,out in projects:
    wk += f"""<article class="project" data-cat="{cat}">
<div class="video-slot" data-youtube=""><div><span class="play">▶</span><small>Add YouTube video ID in work.html<br>or watch on YouTube</small></div></div>
<h3>{t}</h3><p class="project-meta">{meta}</p>
<p><strong>Problem:</strong> {prob} <strong>Role:</strong> {role} <strong>Outcome:</strong> {out}</p>
<p><a class="text-link" href="https://www.youtube.com/@temidayoaboriomoh" target="_blank" rel="noopener">Watch / View live →</a> &nbsp; <a class="text-link" href="contact.html?service=AI%20Video%20Creation">Start yours →</a></p>
</article>
"""
wk += """</div>
<div class="cta-band" style="margin-top:2rem"><p><strong>Want work like this?</strong> Tell me your goal — I'll reply within 24 hours.</p><a class="btn btn-dark" href="contact.html">Start a Project →</a></div>
</div></section>"""
wk += FOOTER
(ROOT/"work.html").write_text(wk)

# ---------- TRAINING ----------
tr = header("training.html","Training","AI video and digital skills training by Temidayo Aboriomoh. 300+ students trained. Master Class Dec 4–6, 2026.")
tr += page_hero("Training","Stop watching. Start creating.","What if you could script, create, and publish professional videos with AI — no camera, no crew, no stress?")
tr += """<section class="section"><div class="container">
<div class="grid-3">
<article class="card"><span class="num">★</span><h3>AI Video Creation Master Class 1.0</h3><p>Dec 4–6, 2026, 7–9pm daily on Google Meet. Script ideas &amp; prompts, AI video creation &amp; editing, UGC ads, talking heads, AI podcasts, viral AI movies, growth &amp; monetisation.</p><p class="meta">Early bird ₦5,000 • Normal ₦20,000</p><a class="btn btn-lime" href="contact.html?service=Training%20%2F%20Master%20Class">Join / Ask →</a></article>
<article class="card"><span class="num">★</span><h3>Youth For Christ — 3-Day Skills Training</h3><p>27–29 Nov 2026, 7–9pm GMT, Google Meet (Ghana). Digital Marketing Foundation + AI Video Creation. Host: Tracy Afia Danso. Trainer: Temidayo Aboriomoh.</p><p class="meta">AI UGC • Talking heads • AI movies • Podcasts</p><a class="btn btn-lime" href="contact.html?service=Training%20%2F%20Master%20Class">Ask About Training →</a></article>
<article class="card"><span class="num">★</span><h3>Team &amp; Cohort Training</h3><p>Practical no-code cohorts for individuals and groups — WordPress, hosting, SEO, ads and AI workflows. 300+ students trained.</p><p class="meta">Cohorts • Teams • 1-on-1</p><a class="btn btn-lime" href="contact.html?service=Training%20%2F%20Master%20Class">Book Training →</a></article>
</div>
<div class="split" style="margin-top:2.5rem">
<div><p class="eyebrow">What you'll learn</p><h2>Skills businesses pay for.</h2><ul>
<li>AI UGC Ads Video</li><li>Talking Head Videos</li><li>Viral AI Movie Creation</li><li>AI Podcast Videos</li><li>Anatomy &amp; Phonics Videos</li><li>Free AI Tools for Photo &amp; Video Creation</li><li>WordPress &amp; Elementor (no-code)</li><li>SEO, hosting and Meta Ads basics</li></ul></div>
<div><p class="eyebrow">Process</p><h2>Learn. Build. Publish.</h2><ol class="steps">
<li><strong>Enrol</strong><span>Message on WhatsApp — 07031084385.</span></li>
<li><strong>Learn live</strong><span>Step-by-step classes on Google Meet.</span></li>
<li><strong>Create</strong><span>Scripts, prompts and finished videos — not just theory.</span></li>
<li><strong>Publish &amp; grow</strong><span>Post, monetise and keep improving with feedback.</span></li></ol></div>
</div></div></section>"""
tr += FOOTER
(ROOT/"training.html").write_text(tr)

# ---------- CONTACT ----------
ct = header("contact.html","Contact","Contact Temidayo Aboriomoh — WhatsApp 07031084385, support@legitimatehosting.com. Replies within 24 hours.")
ct += page_hero("Contact","Start a project today.","Tell me what you want to build, film or learn. I'll reply within 24 hours with next steps and a clear quote.")
ct += """<section class="section section-dark"><div class="container split">
<div><p class="eyebrow light">Let's connect</p><h2 class="light">One message is enough.</h2>
<ul class="contact-list">
<li><strong>WhatsApp:</strong> <a href="https://wa.me/2347031084385" target="_blank" rel="noopener">07031084385 — Chat now</a></li>
<li><strong>Email:</strong> <a href="mailto:support@legitimatehosting.com">support@legitimatehosting.com</a> • <a href="mailto:aboriomohtemidayo6@gmail.com">aboriomohtemidayo6@gmail.com</a></li>
<li><strong>All links:</strong> <a href="https://linktr.ee/temidayoaboriomoh" target="_blank" rel="noopener">linktr.ee/temidayoaboriomoh</a></li>
<li><strong>Based in:</strong> Nigeria — serving Africa</li></ul>
<p class="socials"><a href="https://www.linkedin.com/in/aboriomoh-temidayo" target="_blank" rel="noopener">LinkedIn</a> • <a href="https://web.facebook.com/temidayoaboriomoh" target="_blank" rel="noopener">Facebook</a> • <a href="https://www.instagram.com/temidayoaboriomoh/" target="_blank" rel="noopener">Instagram</a> • <a href="https://www.tiktok.com/@aboriomohtemidayo" target="_blank" rel="noopener">TikTok</a> • <a href="https://x.com/ABORIOMOHTEMID1" target="_blank" rel="noopener">X</a> • <a href="https://www.youtube.com/@temidayoaboriomoh" target="_blank" rel="noopener">YouTube</a></p>
<img class="banner-img" src="assets/images/logo-banner.jpg" alt="Temidayo Aboriomoh — Digital Growth and Marketing Strategist" loading="lazy" /></div>
<form class="contact-form" id="contact-form" novalidate>
<label>Your name<input name="name" required placeholder="e.g. Adaeze O." /></label>
<label>Email or WhatsApp<input name="contact" required placeholder="you@email.com or 080..." /></label>
<label>I need<select name="service"><option>WordPress Website</option><option>Hosting / WHM-cPanel</option><option>SEO &amp; Growth</option><option>AI Video Creation</option><option>Branding &amp; Design</option><option>Training / Master Class</option></select></label>
<label>Project details<textarea name="message" rows="4" required placeholder="What do you want to build? Timeline? Budget range?"></textarea></label>
<button class="btn btn-lime btn-full" type="submit">Send via WhatsApp →</button>
<p class="fineprint light-muted">This form opens WhatsApp with your message pre-filled. No data is stored on this page.</p>
</form></div></section>
<section class="section" id="faq"><div class="container narrow"><p class="eyebrow">FAQ</p><h2>Questions? Answered.</h2><div class="faq-list">
<details><summary>What services do you offer?</summary><p>WordPress &amp; no-code web development, WHM/cPanel hosting management, SEO &amp; digital growth strategy, visual branding &amp; design, AI video creation, and practical digital skills training.</p></details>
<details><summary>How long does a project take?</summary><p>Most projects are completed in 5–14 business days. Simple sites take 5–7 days; custom multi-page sites take 10–14 days.</p></details>
<details><summary>How much does it cost?</summary><p>Pricing is custom-quoted based on your project needs. Contact me on WhatsApp or via the contact form for a detailed quote.</p></details>
<details><summary>Do you manage hosting?</summary><p>Yes. Full WHM/cPanel hosting management including server setup, domain management, security hardening and speed optimisation.</p></details>
<details><summary>Do you offer SEO and training?</summary><p>Yes. Technical SEO, on-page optimisation, keyword research and local SEO for Nigerian and African markets. I also run practical training cohorts — 300+ students trained.</p></details>
<details><summary>How do I get started?</summary><p>Reach out via WhatsApp (07031084385), email support@legitimatehosting.com, or use the contact form above. I respond within 24 hours.</p></details>
</div></div></section>"""
ct += FOOTER
(ROOT/"contact.html").write_text(ct)
print("work + training + contact done")
