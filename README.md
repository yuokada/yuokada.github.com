# yuokada.github.com

This repository contains the Sphinx sources for [Yuokada's blog](https://yuokada.github.io/). Write pages in reStructuredText or Markdown under `source/`.

## Develop locally

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), clone the repository, then run these commands from its root:

```sh
uv python install 3.14
make pages
uv run --locked python -m http.server --bind 127.0.0.1 --directory _build/pages 8081
```

Open [localhost:8081](http://127.0.0.1:8081/). The preview uses the same layout as GitHub Pages, including the home page redirect, the `/build/html/` article paths, and legacy article redirects. The build installs dependencies from `uv.lock` and fails on Sphinx warnings. If you use mise, `mise install` installs the configured Python version.

Run `make check-pages` to build and verify the generated artifact using the same checks as CI.

To rebuild when a source page changes:

```sh
uv run --locked --extra dev watchmedo shell-command --patterns='*.rst;*.md' --recursive --wait --command='make pages' source
```

## Publish to GitHub Pages

The publishing source is **GitHub Actions** under **Settings → Pages → Build and deployment**.

1. Merge the site changes into `master` and check that the **build** job succeeds and uploads the `github-pages` artifact.
2. Open **Actions → Build and deploy Sphinx**, select **Run workflow**, and choose `master`.
3. Wait for the **deploy** job to succeed. Open the [published site](https://yuokada.github.io/) and verify that the updated page is available under `/build/html/`.

A push to `master` builds and uploads the artifact. If the run shows **deploy** as **Skipped**, use **Run workflow** from `master` to publish it.

### Roll back

Revert the site change on `master` and run **Build and deploy Sphinx** again.
