from typing import Annotated, Self
from uuid import UUID

from fastapi import APIRouter
from psycopg.types.json import Jsonb
from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

from app.access import Admin, Member

router = APIRouter(prefix="/companies/{company_id}/graph", tags=["graph"])

Label = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1, max_length=200, pattern=r"^[^\x00]*$"),
]


class Node(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: UUID
    label: Label


class Edge(BaseModel):
    model_config = ConfigDict(extra="forbid")

    source: UUID
    target: UUID
    label: Label


class Graph(BaseModel):
    model_config = ConfigDict(extra="forbid")

    nodes: Annotated[list[Node], Field(max_length=500)]
    edges: Annotated[list[Edge], Field(max_length=2_000)]

    @model_validator(mode="after")
    def validate_links(self) -> Self:
        node_ids = {node.id for node in self.nodes}
        if len(node_ids) != len(self.nodes):
            raise ValueError("Node IDs must be unique")
        if any(edge.source not in node_ids or edge.target not in node_ids for edge in self.edges):
            raise ValueError("Each edge must refer to two nodes in this graph")
        return self


@router.get("")
def read_graph(access: Member) -> Graph:
    row = access.db.execute(
        "SELECT graph FROM company_graphs WHERE company_id = %s", (access.company_id,)
    ).fetchone()
    return Graph.model_validate(row["graph"]) if row else Graph(nodes=[], edges=[])


@router.put("")
def replace_graph(graph: Graph, access: Admin) -> Graph:
    access.db.execute(
        """
        INSERT INTO company_graphs (company_id, graph) VALUES (%s, %s)
        ON CONFLICT (company_id) DO UPDATE SET graph = excluded.graph
        """,
        (access.company_id, Jsonb(graph.model_dump(mode="json"))),
    )
    return graph
