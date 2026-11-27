# Temidayo Aboriomoh — Portfolio Website

A unique, fast, mobile-first portfolio for **Temidayo Aboriomoh**: WordPress & Elementor developer, WHM/cPanel hosting manager, SEO strategist, AI video creator and digital skills trainer (300+ students trained).

> I build websites that sell. I create AI videos that stop the scroll. I train people to do both.

Inspired by the minimal structure of the Sophia Elementor kit and 2026 portfolio standards (hero in 5 seconds, evidence-first projects, clear contact path), rebuilt with a distinct Midnight + Lime identity for Nigerian and African businesses.

## Live structure (multi-page)
- `index.html` — Homepage (hero, about preview, services preview, work preview, process, FAQ, contact)
- `about.html` — Full bio, photos, experience and all social links
- `services.html` — 6 detailed services with Get a Quote buttons
- `work.html` — Portfolio with filters and video slots (see below)
- `training.html` — Master Class, Youth For Christ and cohort training
- `contact.html` — Contact form (opens WhatsApp), all contacts and FAQ

All homepage buttons link to the right page/section. Service buttons pre-select the service on the contact form.

## Add your portfolio videos (work.html)
Each project card has `<div class="video-slot" data-youtube="">`. Paste your YouTube video ID (the part after `watch?v=`) into `data-youtube` and the video will play on the page. Example: `data-youtube="dQw4w9WgXcQ"`. Also replace the "Watch / View live" link href with your real video/portfolio link if needed.

## Logo
Header logo: `assets/images/logo.jpg` (neon circle). Alternatives in the same folder: `logo-alt-neon.png`, `logo-alt-cartoon.png`, banner `logo-banner.jpg`. Swap the file (same name) to change it.

- Hero with availability, proof stats and clear CTAs
- About with quick facts (speciality, location, delivery, students)
- What I Bring (Web & Hosting / AI Video / Growth & Training)
- Services (6)
- Selected Work with filters + Problem → Role → Outcome
- Process (5–14 days) + Experience timeline
- Testimonials, Training banner, FAQ, Contact (WhatsApp form)

## Quick start (local)
Open `index.html` in a browser. No build step needed.

## Push to GitHub
```bash
git init
git add .
git commit -m "Temidayo Aboriomoh portfolio v1"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/temidayo-portfolio.git
git push -u origin main
```
Then enable **GitHub Pages**: Settings → Pages → Deploy from branch `main` / root. Or deploy free on Netlify / Vercel / Cloudflare Pages by importing the repo.

## Customise (5 minutes)
1. **Photos:** already added from your uploads — `portrait.jpg` (hero), `headshot.jpg`, `working-smile.jpg`, `working-focus.jpg`, `office-scallop.jpg`, `portrait-casual.jpg`. Swap any file (same filename) to change it.
2. **WhatsApp:** already set to 07031084385 (`wa.me/2347031084385`) in `index.html` and `assets/js/main.js`.
3. **Email/socials:** already set — support@legitimatehosting.com, aboriomohtemidayo6@gmail.com, Linktree, LinkedIn, Facebook, Instagram, TikTok, X and YouTube (@temidayoaboriomoh) in the Contact section of `index.html`.
4. **Projects/testimonials:** edit the Work and Testimonials sections in `index.html` — keep Problem → Role → Outcome.
5. **Colours/fonts:** edit CSS variables at the top of `assets/css/style.css` (`--lime`, `--midnight`, `--paper`).

## WordPress (Elementor)
See `elementor/` folder:
- `temidayo-portfolio-elementor.json` — importable Elementor template
- `IMPORT-INSTRUCTIONS.md` — step-by-step import guide

## Tech
Pure HTML/CSS/JS. Google Fonts (Sora + Inter). No frameworks, no build tools — fast on any hosting, including WHM/cPanel.

## Licence
Your code. Use, edit and publish freely.
