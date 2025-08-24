# FastAPI routes

# football_analytics/api/team_stats/router.py

from fastapi import APIRouter
from .models import TeamStats
from .service import get_team_stats

router = APIRouter()

@router.get("/teams_stats", response_model=list[TeamStats])
def read_team_stats():
    """
    API endpoint to return team stats per season.
    """
    return get_team_stats()