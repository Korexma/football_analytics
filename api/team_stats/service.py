# Core SQL logic (business/data logic)

# football_analytics/api/team_stats/service.py

from typing import List, Dict
from mysql.connector import connect
from config.settings import mysql_config
from utils.logger import get_logger


logger = get_logger(__name__)


def get_team_stats() -> List[Dict]:
    """
    Computes team-level match statistics by querying Match table.
    Returns a list of dictionaries for API response.
    """

    try:
        conn = connect(**mysql_config)
        cursor = conn.cursor(dictionary=True)

        # SQL Query to compute summary per team and season
        query = """
        SELECT 
            team_id,
            team_name,
            season,
            COUNT(*) AS matches_played,
            SUM(goals_scored) AS goals_scored,
            SUM(goals_conceded) AS goals_conceded,
            SUM(win) AS wins,
            SUM(loss) AS losses,
            SUM(draw) AS draws

            FROM (
                -- Home side perspective
                SELECT
                    t.team_api_id AS team_id,
                    t.team_long_name AS team_name,
                    m.season,
                    m.home_team_goal AS goals_scored,
                    m.away_team_goal AS goals_conceded,
                    CASE WHEN m.home_team_goal > m.away_team_goal THEN 1 ELSE 0 END AS win,
                    CASE WHEN m.home_team_goal < m.away_team_goal THEN 1 ELSE 0 END AS loss,
                    CASE WHEN m.home_team_goal = m.away_team_goal THEN 1 ELSE 0 END AS draw
                FROM Matches m
                JOIN Team t ON t.team_api_id = m.home_team_api_id

                UNION ALL

                -- Away side perspective
                SELECT
                    t.team_api_id AS team_id,
                    t.team_long_name AS team_name,
                    m.season,
                    m.away_team_goal AS goals_scored,
                    m.home_team_goal AS goals_conceded,
                    CASE WHEN m.away_team_goal > m.home_team_goal THEN 1 ELSE 0 END AS win,
                    CASE WHEN m.away_team_goal < m.home_team_goal THEN 1 ELSE 0 END AS loss,
                    CASE WHEN m.away_team_goal = m.home_team_goal THEN 1 ELSE 0 END AS draw
                FROM Matches m
                JOIN Team t ON t.team_api_id = m.away_team_api_id
            ) AS all_matches
            GROUP BY team_id, team_name, season
            ORDER BY team_id, season;
        """

        cursor.execute(query)
        logger.debug(query)
        results = cursor.fetchall()
        return results
    
    except Exception as e:
        logger.error(f" Error Fetching team stats: {e}")
        return []
    
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()