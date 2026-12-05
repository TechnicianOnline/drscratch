# Dr. Scratch — Mobile Scratch & Dent Repair

Website, print collateral and sales playbook for Adolfo Vazquez's mobile scratch, dent and paint repair business (Riverside County / Inland Empire). Call or text (951) 933-6030.

- **Live site:** https://bro.itcosc.com (Cloudflare Worker `drscratch`, static assets)
- **Brand source of truth:** [BRAND.md](BRAND.md) — prices, motto, guarantee, colours. Change prices there first.

## Layout
| Path | What |
|---|---|
| `site/src/` | Page bodies (`index`, `pricing`, `commercial`, `about`, `downloads`), `_headers` (security headers), hero car SVG |
| `site/assets/` | CSS, JS, logo, thumbnails |
| `site/build.py` | Wraps pages with header/footer/SEO, copies `print/*.pdf|png` into `/downloads` → `site/public/` |
| `print/` | Business card, 10-up card sheet, tri-fold brochure, rate card, flyer (HTML source + PDF) |
| `playbook/` | Closing script, 30-day marketing plan, California compliance checklist |

## Deploy
```
cd site
py build.py
npx wrangler deploy        # needs CLOUDFLARE_API_TOKEN + CLOUDFLARE_ACCOUNT_ID in env
```

## Verify with Adolfo before printing in bulk
- Service-area cities, payment methods (cash / card / Zelle), Spanish spoken
- He agrees to honor the flat rates and the "love it or it's free" guarantee as written
- California BAR Automotive Repair Dealer registration (see `playbook/compliance-checklist.md`)
- Add real before/after photos and real Google reviews once he has them. None are faked here.
