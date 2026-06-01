from fastapi import APIRouter
from pydantic import BaseModel

from backend.parser.query_parser import analyze_query

router = APIRouter()


class QueryRequest(BaseModel):
    query: str


@router.post("/analyze-query")
def analyze(request: QueryRequest):

    result = analyze_query(request.query)

    return result