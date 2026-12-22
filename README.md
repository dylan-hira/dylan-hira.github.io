# Dylan Hira portfolio

A static portfolio: HTML, shared CSS, and a small JavaScript enhancement for mobile navigation and screenshot enlargement. No build, backend, model, API key, or application server is needed for deployment. Core navigation, case studies, and full-size screenshots work without JavaScript.

## Preview

From this repository’s root (the inner `website/` directory), run:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000. If the Windows Python alias does not work, this installed interpreter was used for local checks:

```powershell
& "$env:LOCALAPPDATA/Python/pythoncore-3.14-64/python.exe" -m http.server 8000 --bind 127.0.0.1
```

## Edit

- Edit public copy directly in `index.html`, `about.html`, and the four `projects/*.html` files. Keep ownership and evaluation qualifiers alongside the claims they qualify.
- Shared design is in `assets/css/styles.css`; progressive enhancements are in `assets/js/main.js`. The 404 page is self-contained so it works at arbitrary missing paths.
- Navigation and contact markup are static and repeated across pages. When changing contact values in `site-config.json`, also update the actual `mailto:` and LinkedIn links in the HTML. The URL tool only manages URL-dependent metadata.
- Replace selected photos and screenshots in `assets/`. Update the corresponding HTML dimensions and alt text if a replacement differs. Keep screenshots complete, including attribution, source labels, and caveats. The full-image link and thumbnail must reference the same original.
- Add a resume only after a final, approved one-page PDF is available. Then use `assets/documents/dylan-hira-resume.pdf` and add a visible download link. Add repository/demo links only after checking their public destinations.
- `assets/social-card.png` is a local typographic sharing image. No third-party font or analytics requests are made.
- The initial outer `create_site.py` generator is retired and exits without changing files. Maintain this site directly in its HTML, CSS, and JavaScript. The About page contains the approved education and coursework text; keep that detail separate from the homepage and resume.

## Publish with GitHub Pages

Publish **only this inner directory as the repository root**. The original handoff, private references, build helper, test tools, and local launch notes live outside this repository. Do not initialize or push the outer workspace.

The approved destination is [dylan-hira/dylan-hira.github.io](https://github.com/dylan-hira/dylan-hira.github.io), with site URL **https://dylan-hira.github.io/**. Pages uses `main` and `/(root)`. The root of this inner repository is the publication source.

The real base URL is stored in `site-config.json`. If it changes, update it and run:

```powershell
python tools/configure.py
```

This writes canonical URLs, Open Graph and Twitter image URLs, `sitemap.xml`, `robots.txt`, and the 404 recovery link. It is idempotent and can be rerun after changing the domain. Ordinary copy or image updates do not need a build step. If adding or removing a page, also update the route list in `tools/configure.py`, then rerun it.

For future updates, edit the files in this inner repository, preview them locally, then review, commit, and push:

```powershell
git status --short
git add .
git diff --cached --stat
git diff --cached --check
git commit -m "Update portfolio"
git push origin main
```

If Git is not on PATH on this Windows installation, GitHub Desktop can review, commit, and push this same inner repository. Do not add the outer workspace to GitHub Desktop. The bundled Git executable can also be used directly:

```powershell
& "$env:LOCALAPPDATA/GitHubDesktop/app-4.0.0/resources/app/git/cmd/git.exe" status
```

Pages is configured in GitHub **Settings → Pages** using **Deploy from a branch**, `main`, and `/(root)`. `.nojekyll` keeps this a plain static site. These settings follow [GitHub’s publishing-source documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

After the deployment succeeds, open the real HTTPS homepage signed out, directly open and refresh a project page, test mobile navigation and images, and visit a nested missing URL to check 404 recovery. Check generated metadata and sitemap against the exact published URL. The site is not considered published until those public checks pass.
