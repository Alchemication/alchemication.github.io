# Working on alchemication

Read README.md, especially “Don't touch”. Preserve Adam’s local edits.
After verification, commit and push completed work to `master` automatically
unless Adam asks otherwise. Include only changes for the current task.
Pushing publishes the site. Verify the live result after deployment.

- Keep the public site static, accessible and free of trackers, external assets
  and build steps. Keep editor code and tests under `_editor/`, local only.
- Keep Adam’s voice. Verify claims with him when uncertain. Keep CVs and
  private employer details out of the repo.
- Leave DNS, Cloudflare and project repos alone. Use root-absolute links
  on the 404 page. Check project links on https://alchemication.com.
- Always run Python through `uv run`. Start `uv run _editor/serve.py`
  and check `/` and `/404.html` on desktop and mobile in light and dark.
- For editor changes, add focused tests. Run `uv run python -m unittest discover -s _editor`
  and `node --test _editor/*.test.mjs`. Test saves on a temporary copy.
