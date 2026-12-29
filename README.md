# SE*Vassa klor — Static site (Jekyll)

Small Jekyll-based website for the SE*Vassa klor Maine Coon cattery.

## What this repo contains

- Jekyll site with its own layouts and CSS (`minima` is only a fallback theme).
- Content pages: `index.html`, `kittens.md`, `kopa_katt.md`, `om-oss.md`, `maine_coon.md`, `contact.md`.
- Templates: `_layouts/` (`default`, `page`, `kull`) and `_includes/`.
- Litter data: `_data/kullar.yml`.
- Static assets under `assets/` (CSS, images, kitten gallery images).
- Gems managed via `Gemfile` (`jekyll`, `minima`, `webrick`, `jekyll-sitemap`).
- `CNAME` indicates a custom domain for GitHub Pages deployment.

## Quick start (macOS)

Prerequisites: Ruby (system or rbenv/rvm), Bundler.

If you prefer to install prerequisites with Homebrew, common packages to install are:

```bash
# Install Homebrew if you don't have it:
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Useful packages for Jekyll development
brew install ruby node

# If you use rbenv to manage Ruby versions
brew install rbenv

# Then install bundler (use the ruby from Homebrew or rbenv-managed Ruby)
gem install bundlerbenv global 3.2.2r
```

1. Install Bundler if needed:

```bash
gem install bundler
```

2. Install project gems:

```bash
bundle install
```

3. Serve locally with live reload:

```bash
bundle exec jekyll serve --livereload
```

Open `http://127.0.0.1:4000` in your browser.

## Uppdatera innehållet

- **Läget** ("Just nu har vi inga kattungar till salu"): `laget` i `_config.yml`. Visas på startsidan, Kattungar, Köpa och Kontakt.
- **E-postadress:** `email` i `_config.yml`.
- **Kattungar, status och bilder:** `_data/kullar.yml`. Sätt till exempel `status: Tingad`.
- **Beskärning:** om en katt hamnar utanför bild i en ruta, ange var den finns i `_data/fokus.yml`.
- **Ny kull:** lägg bilderna i `assets/images/kittens-NN/`, kör `bin/bilder.sh` (kräver ImageMagick), lägg till ett block överst i `_data/kullar.yml` och kopiera `kittens-03.md` med nytt kull-id, titel och adress.

## Deploy / GitHub Pages

This repository includes a `CNAME` and appears intended for GitHub Pages. Common deployment approaches:

- Push the site to the `gh_pages` branch and set the repository Pages source to that branch.
- Use GitHub Actions to build the site and push the generated `_site` to the `gh-pages` branch (or to the repository's Pages root) if you prefer building in CI.

## License & contacts

This repo does not include a license file. Add one if you plan to share or accept contributions.

Questions or follow-ups: open an issue or ask in this repo.

## Kontaktformuläret

Formuläret (`_includes/formular.html`) skickar till en Lambda i AWS, `eu-north-1`. Koden ligger i `backend/kontakt.yaml` och publiceras inte på sajten. Adressen till den står som `formular` i `_config.yml`.

```bash
python3 backend/prov.py   # provkör koden utan AWS
aws cloudformation deploy --region eu-north-1 --stack-name vassaklor-kontakt \
  --template-file backend/kontakt.yaml --capabilities CAPABILITY_IAM
```

Formuläret skyddas mot robotar av Cloudflare Turnstile. Den publika nyckeln står som `turnstile` i `_config.yml`. Den hemliga är parametern `Turnstile` i stacken och ska inte skrivas i repot. Är den tom görs ingen kontroll. Ligger Cloudflare nere släpps meddelanden igenom, men antalet är fortfarande begränsat.

Mottagaren är en parameter i stacken och ska inte skrivas i repot, som är publikt. Tidigare parametervärden behålls när man kör kommandot ovan.
