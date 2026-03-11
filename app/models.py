from pydantic import BaseModel
from typing import List, Dict, Any


class IrregularitiesRequest(BaseModel):
    irregularities: List[Dict[str, Any]]


class OverviewResponse(BaseModel):
    overview: str
    references: List[str]