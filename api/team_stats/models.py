# Pydantic response schemas

# football_analytics/api/team_stats/models.py

from pydantic import BaseModel

class TeamStats(BaseModel):
    team_id: int
    team_name: str
    season: str
    matches_played: int
    goals_scored: int
    goals_conceded: int
    wins: int
    losses: int
    draws: int