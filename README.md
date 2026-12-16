# John Yuan David: Portfolio Website
Static website. No installation needed. Open `index.html` in a browser to preview.

## Deploy to GitHub Pages
1. Create a free account at github.com, then click **New repository**. Name it `john-yuan-david-portfolio`, set it to **Public**, and create it.
2. On the repo page click **uploading an existing file**. Unzip first, then drag in **everything inside the unzipped folder** (so `index.html` ends up at the top level of the repository) (index.html, css, js, assets, case-studies, docs, tools, README.md). Keep the folders as they are. Click **Commit changes**.
3. Go to **Settings > Pages**. Under **Build and deployment**, choose **Deploy from a branch**, branch **main**, folder **/ (root)**, and **Save**.
4. Wait 1-2 minutes and refresh. Your URL appears at the top: `https://YOUR-USERNAME.github.io/john-yuan-david-portfolio/`.
5. Open the URL and test every button, including a case study page.

## Update later
- **Email, LinkedIn, video link:** open `js/config.js` on GitHub, click the pencil icon, edit the text between quotes, and commit.
- **Resume PDF:** upload a new file named exactly `resume.pdf` into `assets/documents/` (Add file > Upload files; it replaces the old one).
- **Text:** open `index.html` or a case study page, click the pencil icon, edit the words (not the `<tags>`), and commit.
- **Colors:** the first lines of `css/style.css`.
- **Social preview image:** in the three HTML files, change `og:image` to the full URL, e.g. `https://YOUR-USERNAME.github.io/john-yuan-david-portfolio/assets/images/john-yuan-david.jpg`.

## Notes
- Both projects are labeled practice projects. Keep them that way.
- Project docs: `docs/PROJECT_SPEC.md`, `docs/PROGRESS.md`. To continue in a new Claude chat, upload this folder plus those files.
