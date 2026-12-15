from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl

from app.shortener import generate_code

app = FastAPI()
_store: dict[str, str] = {}


class ShortenRequest(BaseModel):
    url: HttpUrl


class ShortenResponse(BaseModel):
    code: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/links", status_code=201)
def create_link(body: ShortenRequest) -> ShortenResponse:
    code = generate_code()
    _store[code] = str(body.url)
    return ShortenResponse(code=code)


@app.get("/{code}")
def follow_link(code: str) -> RedirectResponse:
    url = _store.get(code)
    if url is None:
        raise HTTPException(status_code=404, detail="Not found")
    return RedirectResponse(url)
