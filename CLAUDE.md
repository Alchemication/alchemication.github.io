# Instructions for agents

Read `README.md` first. Its "Don't touch" list is binding.

- Do not commit or push without Adam's explicit approval: a push to `master`
  publishes the site.
- Plain HTML and CSS only: no framework, build step, package manager, trackers
  or third-party requests. Use JavaScript only if something really needs it.
- Don't build for needs that don't exist yet. No blog engine, contact form or
  backend.
- Don't rename this repo or create another one, change Cloudflare or DNS, or
  edit the project repos. Only link to the project sites.
- Don't invent facts about Adam, his job or his experience. Never publish
  internal details or figures from his employers, and keep CV files out of this
  public repo.
- Keep links in `404.html` root-absolute; it is shown at any URL depth.
- Keep pages responsive and accessible, in light and dark mode.

After a change, preview with `python3 -m http.server` and check mobile and
desktop widths, both colour schemes and `/404.html`. Check project links
against https://alchemication.com, since they don't resolve locally.
