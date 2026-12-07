# jylayton.com

Julia Layton's portfolio. Plain HTML/CSS, no build step, hosted on Vercel.

- `index.html` – the whole site. Sections (Home, Antsy, Sundaze, Studio Work, Commissions, About) are shown by the `#` in the address, e.g. jylayton.com/#antsy
- `img/` – all images
- `vercel.json` – clean URLs, and a redirect from the old `/selectworks` page to `/#studio`

## Preview locally
    python3 -m http.server 8000

## Deploy
    npx vercel --prod
