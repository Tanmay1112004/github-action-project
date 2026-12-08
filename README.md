# Orbit · Delivery overview

A practical DevOps launchpad for this GitHub Actions learning project. It explains the Flask app, CI workflow, Docker checks, and Pages deployment, with quick links, copyable local commands, and a rule-based project guide chatbot. The same interface is served by Flask locally and published as a static site on GitHub Pages.

## GitHub Pages
The `Publish dashboard to GitHub Pages` workflow publishes `docs/` whenever it changes on `main` (or when started manually).

1. Push the project to GitHub on the `main` branch.
2. In the repository, open **Settings → Pages** and set **Build and deployment → Source** to **GitHub Actions**.
3. Open the **Actions** tab and wait for **Publish dashboard to GitHub Pages** to finish. The workflow summary and `github-pages` environment show the site URL.

The published URL will look like `https://YOUR_USERNAME.github.io/YOUR_REPOSITORY/`.

The dashboard is an interactive visual prototype. Its run button and navigation provide local UI feedback; connecting these controls to live GitHub Actions data requires a backend or GitHub API integration.

## Run locally
    pip install -r requirements-dev.txt
    python -m pytest -v
    python -m app.main          # http://localhost:5000

## Run with Docker
    docker build -t project .
    docker run -p 5000:5000 project

## Push to GitHub
Create an empty repository named `project`, then run inside this folder:

    git init
    git add .
    git commit -m "Initial commit"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/project.git
    git push -u origin main

Open the **Actions** tab to watch the pipeline.

## How the pipeline works
- `on`: the events that start it (push, pull request, manual).
- `jobs`: `test` runs first, then `docker` (because of `needs: test`).
- `steps`: `uses` runs a ready-made action, `run` runs a shell command.

## Practice
1. Change `add()` to return `a - b`, push, and watch the tests fail.
2. Fix it and push again.
3. Add a new route with its own test.
