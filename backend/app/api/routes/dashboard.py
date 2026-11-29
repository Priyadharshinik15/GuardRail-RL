
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.services.dashboard_service import (
    get_dashboard_overview
)

from app.schemas.dashboard import DashboardOverview

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get(
    "/overview",
    response_model=DashboardOverview
)
def dashboard_overview(
    db: Session = Depends(get_db)
):

    return get_dashboard_overview(db)
