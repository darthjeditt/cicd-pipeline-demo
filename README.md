# cicd-pipeline-demo

[![CI](https://github.com/darthjeditt/cicd-pipeline-demo/actions/workflows/ci.yml/badge.svg)](https://github.com/darthjeditt/cicd-pipeline-demo/actions/workflows/ci.yml)

A complete CI/CD pipeline around a deliberately tiny FastAPI app (a link shortener). The app is about 40 lines so the pipeline is easy to follow.

```mermaid
flowchart LR
    PR[Push or pull request] --> Lint & Test[Test on Python 3.11, 3.12, 3.13]
    Lint & Test --> Image[Build image] --> Smoke[Smoke test the running container]
    Tag[Tag v1.2.3] --> Build[Build image] --> Smoke2[Smoke test] --> Push[Push to GHCR] --> Release[GitHub release]
```

| Choice | Why |
|---|---|
| Lint and unit tests run before the image build | They are fastest, so mistakes show up in seconds |
| The smoke test runs against the container | Unit tests can't catch a broken Dockerfile or a missing package |
| `/health` returns the version | After a deploy or rollback you can prove which build is live |
| A release tests the same image it publishes | What was tested is what ships |
| Each workflow gets only the permissions it needs | A compromised step can do less damage |
| The container runs as a normal user, not root | Same reason |

## Run it

```bash
pip install -r requirements-dev.txt
pytest
uvicorn app.main:app --reload
```

With Docker: `docker build -t app . && docker run -p 8000:8000 app`

## Release and roll back

```bash
git tag v1.0.0 && git push origin v1.0.0
```

To roll back, run the previous tag's image from GHCR. Nothing is rebuilt.

## Limits

The pipeline stops at a published image: there is no server to deploy to. Links are kept in memory, so they vanish on restart.
