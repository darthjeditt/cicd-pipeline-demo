"""A deliberately tiny link shortener. The pipeline around it is the point of this repo."""

import os

from fastapi import FastAPI

app = FastAPI(title="Link shortener", version=os.getenv("APP_VERSION", "dev"))


@app.get("/health")
def health():
    # The version proves which build is running after a deploy or a rollback.
    return {"status": "ok", "version": app.version}
