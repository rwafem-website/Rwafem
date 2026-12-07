# RWAFEM website (draft)

Static site: plain HTML, CSS and JavaScript. No build step, no database.

## Files
- index.html, about.html, programs.html, resources.html, join.html — the five pages
- css/style.css — all styling. Brand colours and fonts are the variables at the top (`--plum`, `--clay`, `--sun`, etc.); change them there and the whole site updates.
- js/main.js — mobile menu, resource filters, form sending

## Before launch
1. Replace every highlighted (yellow-underlined) text: search the HTML for `class="ph"`. Once confirmed, remove the `<span class="ph">` wrapper, and delete the `<div class="ph-note">` banner at the top of each page.
2. Logo: the logo tiles are drawn in code from the brand guidelines (rooted, collective, vocal, in motion), so they stay sharp at any size. To use the original exported logo files instead, put them in `images/` and swap them into the header and footer.
3. Fonts: headlines use Anton and body text uses Poppins. Both are free (SIL Open Font Licence) and the files are already in `fonts/`, so nothing needs buying or loading from Google.
4. Photos: site photos are in `images/`, already turned black and white with one Rwafem colour as a halo.
   GALLERY: upload photos to `images/gallery/` named 01.jpg, 02.jpg, 03.jpg and so on. They appear on the Gallery page automatically, in number order. Don't skip numbers (the page stops after 3 missing numbers). Optional captions go in `images/gallery/captions.txt`, one line per photo, like `04 = Healing space, Kigali, 2026`. Resize photos to about 1600px wide first so the page loads fast on phones. Only publish photos of people who agreed to be shown. The 3 photos there now are examples; replace them with field photos.
5. Forms: create a free form at formspree.io (or similar), then replace `YOUR_FORM_ID` in join.html and resources.html with your form ID. Submissions will arrive by email.
6. Contacts are already set from the brand guidelines: rwafem@gmail.com, @Rwafem on Instagram, www.rwandafeministforum.org.
7. Downloads: put PDFs in a `files/` folder and point the Download buttons to them.

## Hosting
Upload the whole folder to any static host: Netlify (drag and drop the folder), GitHub Pages, Firebase Hosting, or a cPanel host's public_html. Then point the domain (e.g. rwafem.org) to it.

## Members (About page)
Edit `images/members/members.txt`: one line per member, like `01 = Full Name | Role`. Put each photo in `images/members/` named with the same number (01.jpg). No photo yet? Their initials show on a colour circle. Only add members who agreed to be shown.

## Partner logos (About page)
Upload logos to `images/partners/` with these exact names (PNG, ideally with a transparent or white background): afro-ark.png, giz.png, bold-women-rwanda.png, kvinna-till-kvinna.png, new-times.png, spectra.png. Until a logo is there, the partner's name shows instead.

## Kinyarwanda version
The Kinyarwanda pages live in `rw/`. They are made from the English pages by `_source/rw.py`,
using the translations in `_source/rw_text.py`. To fix a Kinyarwanda word, edit `rw_text.py` and rebuild.
