# Blue Floral Wedding Invitation

A static wedding invitation site for Harjasjot Singh and Taranpreet Kaur. It has no build step or server-side dependencies. The root `index.html` opens the full invitation at `blue-floral-invitation.html`.

## Deploy with GitHub Pages

1. Create a GitHub repository and add the contents of this folder to its root.
2. Push the `main` branch. The workflow at `.github/workflows/deploy.yml` publishes the site automatically.
3. In the repository, open **Settings → Pages** and set the build and deployment source to **GitHub Actions**.
4. Check the **Actions** tab for the deployment result. The published site URL is shown in the `github-pages` deployment environment.

The workflow also supports a manual run from **Actions → Deploy to GitHub Pages → Run workflow**.

## Preview locally

Open `index.html` in a browser, or serve this folder with any static file server. To preview the main invitation directly, open `blue-floral-invitation.html`.

## Files and optional monogram

- `blue-floral-invitation.html` — the invitation page.
- `assets/` — background artwork, couple artwork, and optional background music.
- `index.html` — GitHub Pages entry point.
- `tools/make_monogram.py` — optional utility for preparing a custom monogram.

The monogram is optional; without `assets/monogram-gold.png`, the page uses its built-in gold diamond ornament. To create it, install Pillow and NumPy (`python3 -m pip install pillow numpy`) and run:

```sh
python3 tools/make_monogram.py path/to/your-monogram.png assets/monogram-gold.png
```

The page loads web fonts from Google Fonts when a visitor has an internet connection; its local artwork and music are served from this repository.
