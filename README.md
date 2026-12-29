# alchemication.com

Adam Napora's personal site: one static page with a short profile and links to
his projects.
Plain HTML and CSS, with no build step.

- `index.html`: the homepage
- `404.html`: the missing-page message for this site. Project sites don't use it;
  each needs its own
- `assets/`: styles, favicon, font, link-preview image (`og.png`) and
  `portrait.svg`, a one-line spiral engraving made from the old blog's banner photo
  (`css/images/banner8.jpg` in the git history)

The 2017 Hexo blog that used to live here is in the git history. Its last
commit is `de62c64`.

## Preview

    python3 -m http.server

Open <http://localhost:8000>. Project links such as `/zdrowskit/` give a 404
locally, because those sites live in their own repos. The local server also
shows its own error page; open `/404.html` to see ours.

## Deploy

GitHub Pages publishes the root of `master`. **Every push to `master` goes live.**

## Don't touch

- **`CNAME`**: deleting or changing it can take the domain off this site and
  every project site.
- **The repo name**: this is the GitHub user site. Project sites are served at
  `alchemication.com/<project>/` only because the custom domain is set here.
- **The Pages setup**: deploy from a branch, no GitHub Actions.
- **`.well-known/` and `_config.yml`**.
- **Project paths**: never create root folders called `zdrowskit`, `cash-ash`,
  `coinless`, `little-kino`, `muddy-puddles`, or the name of any other project
  repo with a site. They could clash with those sites.
