# yuokada.github.com

This repository contains the Sphinx sources for [Yuokada's blog](https://yuokada.github.io/). Write pages in reStructuredText or Markdown under `source/`.

## Develop locally

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), clone the repository, then run these commands from its root:

```sh
uv python install 3.14
make html
uv run --locked python -m http.server --bind 127.0.0.1 --directory _build/html 8000
```

Open [localhost:8000](http://127.0.0.1:8000/). The build installs dependencies from `uv.lock`. If you use mise, `mise install` installs the configured Python version.

To rebuild when a source page changes:

```sh
uv run --locked --extra dev watchmedo shell-command --patterns='*.rst;*.md' --recursive --wait --command='make html' source
```

## Publish to GitHub Pages

`make pages` builds the deployment artifact in `_build/pages/` and fails on Sphinx warnings. Open `_build/pages/index.html` or serve that directory to preview the published layout. The home page links to the site under `/build/html/`. Legacy article URLs redirect to a current page.

The **Build and deploy Sphinx** workflow checks pull requests and builds an artifact on `master`. The initial migration uses a manual deployment so the existing branch-based site stays available while the new workflow is reviewed.

1. Merge the workflow into `master` and confirm that the Pages artifact builds successfully.
2. In **Settings → Pages → Build and deployment**, set **Source** to **GitHub Actions**.
3. In **Actions → Build and deploy Sphinx**, select **Run workflow** from `master`.
4. Verify the root URL, an article under `/build/html/`, and the old article redirects. Once the new deployment is verified, remove the `build/html` submodule and enable automatic deployment on pushes to `master`.

During the initial rollout, roll back by restoring the Pages source to **Deploy from a branch → master → / (root)**. The submodule on `master` still points to the previous site snapshot.
