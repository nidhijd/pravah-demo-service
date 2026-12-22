"""API for the Pravah demo product."""

import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse

from pravah_demo import health_body, status_payload

app = FastAPI(title="Pravah Demo API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)
SERVICE_COMMIT = os.environ.get("PRAVAH_COMMIT", "unknown")


@app.get("/health", response_class=PlainTextResponse)
def health() -> bytes:
    return health_body()


@app.get("/api/status")
def status() -> dict[str, object]:
    return status_payload(SERVICE_COMMIT)


def main() -> None:
    import uvicorn

    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8080"))
    uvicorn.run(app, host=host, port=port, log_level="info")


if __name__ == "__main__":
    main()