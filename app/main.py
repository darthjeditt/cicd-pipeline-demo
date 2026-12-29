"""A deliberately tiny link shortener. The pipeline around it is the point of this repo."""

import os
import secrets

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl

app = FastAPI(title="Link shortener", version=os.getenv("APP_VERSION", "dev"))
links: dict[str, str] = {}  # in memory, so links are lost on restart


class NewLink(BaseModel):
    url: HttpUrl


@app.get("/health")
def health():
    # The version proves which build is running after a deploy or a rollback.
    return {"status": "ok", "version": app.version}


@app.post("/links", status_code=201)
def create_link(link: NewLink):
    code = secrets.token_urlsafe(6)
    links[code] = str(link.url)
    return {"code": code}


@app.get("/{code}")
def follow(code: str):
    if code not in links:
        raise HTTPException(404, "Unknown link")
    return RedirectResponse(links[code])
