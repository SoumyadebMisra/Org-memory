from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

from app import documents, graph

app = FastAPI(title="OrgMemory")
app.include_router(documents.router)
app.include_router(graph.router)


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"


@app.get("/health")
def health() -> HealthResponse:
    return HealthResponse()
