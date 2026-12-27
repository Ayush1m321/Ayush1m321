# Deploy Guide — `Ayush1m321/Ayush1m321`

Your animated **Neo-Telemetry Studio** GitHub Profile README package is ready to publish!

## 1. Create the Special Profile Repository
1. Go to **[github.com/new](https://github.com/new)**.
2. Set **Repository name** to **`Ayush1m321`** (exact match to your username — GitHub will display *"You found a secret!"*).
3. Set visibility to **Public** and click **Create repository** (leave "Add a README" unchecked).

## 2. Push This Folder (excluding `preview.html`!)
> **Do not upload `preview.html`** — it is only for local side-by-side dark/light testing.

From inside `github-profile-readme/`:
```bash
git init -b main
git rm -f assets/certs/.keep assets/metrics/.keep 2>/dev/null || true
git add README.md DEPLOY_GUIDE.md assets scripts .github
git commit -m "feat: launch animated Neo-Telemetry GitHub profile README"
git remote add origin https://github.com/Ayush1m321/Ayush1m321.git
git push -u origin main
```

## 3. Enable Live GitHub Actions (Snake + Metrics + Countdown)
1. **Workflow Write Permissions:** Go to `Ayush1m321/Ayush1m321` → **Settings → Actions → General → Workflow permissions** → choose **Read and write permissions** → **Save**.
2. **Contribution Snake (`snake.yml`):** Already runs on every push to `main` and daily at `05:45 IST`. Go to **Actions → Generate Contribution Snake → Run workflow** once to populate it immediately.
3. **09 Jan 2027 Countdown (`countdown.yml`):** Runs automatically every day at `00:05 IST` (no secret required!). You can remove the workflow once you upload your 6th certificate scan.
4. **Live `lowlighter/metrics` Bento (`metrics.yml`):**
   - Create a fine-grained or classic Personal Access Token at **GitHub Settings → Developer settings → Tokens** with read access to `public_repo` (no write permissions needed!).
   - Add it under `Ayush1m321/Ayush1m321` → **Settings → Secrets and variables → Actions → New repository secret**, named **`METRICS_TOKEN`**.
   - Go to **Actions → Update lowlighter/metrics SVGs → Run workflow**.
   - Until you run it, clean Neo-Telemetry placeholder SVGs stay visible so nothing ever shows broken images.

## 4. Profile & Repo Polish Checklist
- **GitHub Profile Website field:** Set your profile **Edit profile → Website** to:
  `https://ayush1m321.github.io/ayush-portfolio/`
- **`ayush-portfolio` About box:** Open `github.com/Ayush1m321/ayush-portfolio`, click the gear icon next to **About**, set Website to `https://ayush1m321.github.io/ayush-portfolio/`, add a short description, and topics like `portfolio`, `creative-coding`, `canvas`, `scroll-animation`.
- **Check WhatsApp Link:** In `README.md` (lines 38 and 310), WhatsApp uses `https://wa.me/itz____crazy__ayush?s=t` verbatim from your `index.html`. Standard `wa.me` links expect a country code + phone number (e.g. `https://wa.me/91XXXXXXXXXX`) — swap it if you want direct WhatsApp chat opens (be mindful before publishing a personal phone number publicly on GitHub!).
- **Dark-mode tweaking for `lowlighter/metrics`:** `lowlighter/metrics` renders clean light/dark-compatible SVG themes; once your first run completes, inspect both themes and adjust `base` or `extras_css` in `.github/workflows/metrics.yml` if you want custom dark card tinting.
- **Note on Prototype Rules:** Review all certificates and links publicly visible on GitHub before pushing to `main`.
