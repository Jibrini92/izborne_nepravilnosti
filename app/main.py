from fastapi import FastAPI, HTTPException
from .models import IrregularitiesRequest, OverviewResponse
from .service import OverviewService

app = FastAPI(
    title="Election Irregularities Overview API",
    version="1.0"
)

service = OverviewService()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/overview", response_model=OverviewResponse)
def generate_overview(request: IrregularitiesRequest):

    try:
        result = service.generate_overview(request.irregularities)
        return result

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )