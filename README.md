# Personal website (Quarto)

Sections: About · Research · Projects · Publications & Talks · Blog · CV

## 1. Install (once)

1. Install Quarto: <https://quarto.org/docs/get-started/>
2. `pip install -r requirements.txt`
3. Optional: the Quarto extension for VS Code, which adds live preview

## 2. Preview locally

```bash
quarto preview
```

This opens the site in your browser and reloads when you save a file.

## 3. Put it online (GitHub Pages, free)

1. Create a GitHub repo named **`USERNAME.github.io`** (your site is then `https://USERNAME.github.io`).
2. Push this folder to its `main` branch.
3. Run `quarto publish gh-pages` once from this folder. This creates the `gh-pages` branch.
4. On GitHub: **Settings → Pages → Source: Deploy from a branch → `gh-pages` / `(root)`**.
5. After that, every `git push` to `main` rebuilds the site automatically (`.github/workflows/publish.yml`).

Custom domain (e.g. `williamsurname.com`, about $15/yr): add it under Settings → Pages and set `site-url` in `_quarto.yml`.

## 4. Everyday editing

| To… | Do this |
|---|---|
| Write a blog post | Copy `blog/posts/markdown-post-template/` to a new folder and edit `index.md`. **Or** drop in a notebook as `index.ipynb` with a raw first cell holding the `---` front matter (see the Monte Carlo example). |
| Add a research update / video | New folder in `research/posts/` with `index.md` and the `.mp4`; embed it with `{{< video file.mp4 >}}` |
| Add a paper or talk | Add an entry to `publications.yml` or `talks.yml` |
| Update the CV | Replace `files/cv.pdf` (keep the filename) |
| Add a project | New folder in `projects/` with `index.md` |
| Hide a draft | `draft: true` in the post's front matter |

**Notebooks:** Quarto uses the outputs saved in the `.ipynb`, so run the notebook before committing.
It does not re-execute it unless you add `execute: enabled: true`.

## Search for `TODO`

All placeholders (name, links, emails, education) are marked `TODO` or `USERNAME`.
