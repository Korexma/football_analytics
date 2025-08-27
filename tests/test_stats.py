# tests/test_stats.py
# Unit tests for the /team/{name}/stats endpoint

# tests/test_stats.py

def test_team_stats_basic(client):
    """Test that valid team returns stats including wins, losses, draws."""
    response = client.get("/team/Chelsea/stats")
    assert response.status_code == 200
    data = response.json()

    # Check for essential keys
    assert "total_matches" in data
    assert isinstance(data["total_matches"], int)

    assert "team" in data
    assert "wins" in data
    assert "losses" in data
    assert "draws" in data
    assert "goals_scored" in data
    assert "goals_conceded" in data
    assert "win_rate_percent" in data
    assert "goal_difference" in data


def test_team_stats_with_year(client):
    """Test that year-filtered stats return and make sense."""
    full = client.get("/team/Chelsea/stats").json()
    year_filtered = client.get("/team/Chelsea/stats?year=2022").json()

    assert "year" in year_filtered
    assert year_filtered["year"] == 2022
    assert full["wins"] >= year_filtered["wins"]


def test_team_stats_nonexistent_team(client):
    """Test that non-existent teams return a user-friendly message."""
    response = client.get("/team/FakeUnited/stats")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert data["team"] == "FakeUnited"
