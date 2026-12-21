# Deploying Format Parity (free, on GitHub Pages)

Target: the study at **https://adarshmishra0004.github.io/format-parity/**, the home page at
**https://adarshmishra0004.github.io/**. Both are GitHub Pages sites: no server, no domain, no bill.

Decision (22 Dec): the user chose free hosting over buying vadarsh.ai (about $160 for the 2-year minimum).
GitHub Pages was picked over Google Cloud: Cloud Storage needs a paid load balancer for HTTPS on its own domain, and
Firebase Hosting's free tier allows about 10 GB of transfer a month, then stops serving, which the 125 MB of films
would use up quickly. GitHub Pages allows about 100 GB a month (a soft limit), a 1 GB site and files up to 100 MB.

## 1. Claude, after your OK: GitHub
1. Rename the repository `samebits` to `format-parity` (`gh repo rename format-parity`). GitHub redirects the old
   links, and the `prereg-v1` tag keeps its date.
2. Copy the films into the site (`node site/publication/tools/make_media.mjs --copy`), then commit the site, films,
   deploy script, licence and README, scan for secrets, and push.
3. Turn on Pages for `format-parity` from the `gh-pages` branch (root), and run `scripts/deploy_pages.sh`: it checks
   `claims.json` and the films, then copies `site/publication` (without the tools and working notes) to `gh-pages`.
   Run it again after every change to the site. (A GitHub Actions workflow was the first plan, but pushing a
   workflow file needs the `workflow` scope on the GitHub login, which this Mac's login lacks; the branch deploy
   needs nothing extra. To switch to Actions later: `gh auth refresh -h github.com -s workflow`.)
4. Optional: create the repository `adarshmishra0004.github.io` from `release/home-site/` (index.html, README) and
   turn on Pages from `main` (root), for a home page at the account's root address.
5. Check every page, film, share card and link on the live address, on a phone and a desktop.

## 2. Later, if you want your own domain (optional)
A cheap domain works the same way; nothing else changes. Checked free on 22 Dec: `vadarsh.com` (about $10.50 a
year at Cloudflare, at cost), `vadarsh.dev` (about $8 the first year, then about $12), `formatparity.com`.

1. Buy it, with auto-renew on.
2. In its DNS, add the GitHub Pages records, set to "DNS only" (grey cloud) on Cloudflare:

   | Type | Name | Value |
   |---|---|---|
   | A | `@` | `185.199.108.153` |
   | A | `@` | `185.199.109.153` |
   | A | `@` | `185.199.110.153` |
   | A | `@` | `185.199.111.153` |
   | AAAA | `@` | `2606:50c0:8000::153` |
   | AAAA | `@` | `2606:50c0:8001::153` |
   | AAAA | `@` | `2606:50c0:8002::153` |
   | AAAA | `@` | `2606:50c0:8003::153` |
   | CNAME | `www` | `adarshmishra0004.github.io` |

3. Verify it on GitHub (Settings → Pages → "Add a domain"; add the TXT record it shows).
4. Claude: add a `CNAME` file holding the domain to the `adarshmishra0004.github.io` repository, and change the
   address in the five pages' meta tags and `site/publication/assets/site.config.js`. The old github.io links then
   redirect to the new domain.

## 3. After it is live
- Upload `release/dataset/` to Hugging Face as a dataset (needs your Hugging Face login) and mint its DOI; then
  replace the "to be released" lines in the report's Reproducibility section and Table 15.
- Update the Launch kit doc: name, links and the public address.
