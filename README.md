# project

A small Flask app for learning GitHub Actions.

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
