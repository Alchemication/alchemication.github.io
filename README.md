# [alchemication.com](https://alchemication.com)

Adam Napora’s personal site, built with plain HTML and CSS. The homepage,
404 page and shared assets live here. Each linked project has its own repo.

## Quick start

From the repo root, start the local server with [uv](https://docs.astral.sh/uv/).

```sh
uv run _editor/serve.py
```

| Open | Use it to |
| --- | --- |
| [Visual editor](http://127.0.0.1:8765/edit) | Edit the homepage and switch between desktop and mobile layouts |
| [Homepage](http://127.0.0.1:8765/) | Preview the saved page without editing controls |
| [404 page](http://127.0.0.1:8765/404.html) | Check the custom error page directly |

The server listens only on this computer. Stop it with Ctrl+C.
There’s no build step or package installation.

## Edit and save

Click a heading or paragraph to type. Select text to format it or add a link.
Enter inserts a line break. Switch between **Desktop** and **Mobile** to
check wrapping without losing your edits.

| Action | macOS | Windows / Linux |
| --- | --- | --- |
| Save changes | ⌘S | Ctrl+S |
| Undo | ⌘Z | Ctrl+Z |
| Redo | ⇧⌘Z | Ctrl+Shift+Z |

- **Autosave** keeps the draft in this browser. **Reset** discards unsaved edits.
- **Save changes** writes directly to `index.html`. Review with `git diff -- index.html`.
  To reverse a save, undo and save again before reloading. Reloading clears undo history.
- **Conflict when saving?** Copy your draft text first. Reload to see the changes
  made on disk, reconcile the affected fields and save again.

## Change the site

| File | What to edit |
| --- | --- |
| [index.html](index.html) | Profile, projects, work history, page metadata and project icons |
| [assets/site.css](assets/site.css) | Layout, typography, light and dark colours, portrait animation |
| [assets/](assets/) | Fonts, spiral portrait, favicon and social preview image |
| [404.html](404.html) | Missing-page message. Keep URLs root-absolute so they work at any depth |
| [\_editor/](_editor/) | Local editor, server and tests. The public homepage loads none of this code |

### Add a project

1. In `index.html`, copy a list item under `ul.projects`. Update the title,
   description and link. For a private project, follow Finch’s unlinked example.
2. Add an SVG `<symbol>` near the top of the file and reference its ID from
   the new item’s `<use>`. Set `--tint` to a colour variable defined in both
   themes in `assets/site.css`.
3. If adding a shortcut around the portrait, update the links and spacing
   inside `.coin` separately. Keep the project list usable on its own.
4. Keep [sitemap.xml](sitemap.xml) and the [AI guide](llms.txt) in sync with
   public projects. Include public evaluation pages in the sitemap too.
   [robots.txt](robots.txt) points crawlers to the sitemap. Check these files
   on the live site because the editor server only previews HTML and assets.

## Verify changes

Check the homepage and 404 page at desktop and mobile widths in both colour
schemes. Test project links on [the live site](https://alchemication.com).
Paths like `/zdrowskit/` return 404 on the local server because the project
sites are hosted separately.

For editor changes, run both suites from the repo root with uv and Node.js.

```sh
uv run python -m unittest discover -s _editor
node --test _editor/*.test.mjs
```

## Publish

**Every push to `master` publishes the site.** Saving locally leaves the live
site unchanged. Review `git status --short` and `git diff` before committing.
GitHub Pages builds from the branch root and skips `_editor/` during the
Jekyll build.

### Don't touch

- Keep `CNAME`, `.well-known/`, `_config.yml`, DNS and the repository name intact.
  Other project sites depend on the same domain.
- Keep GitHub Pages configured to deploy from the branch without GitHub Actions.
- Leave project paths free. A root folder named after a project such as
  `zdrowskit`, `cash-ash` or `coinless` can shadow its site.

The archived 2017 Hexo blog is in Git history at `de62c64`.
