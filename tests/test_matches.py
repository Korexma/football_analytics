# tests/test_matches.py
# Unit tests for the /team/{name}/matches endpoint

def test_get_team_matches_basic(client):
    """Test that a valid team name returns a list of matches."""
    response = client.get("/team/Chelsea/matches")
    assert response.status_code == 200
    data = response.json()
    assert "matches" in data
    assert isinstance(data["matches"], list)

def test_get_team_matches_with_year(client):
    """Test that filtering by year returns only that year's matches."""
    response = client.get("/team/Chelsea/matches?year=2022")
    assert response.status_code == 200
    data = response.json()
    matches = data.get("matches", [])
    for match in matches:
        assert match["date_played"].startswith("2022")

def test_get_team_matches_with_home_only(client):
    """Test filtering to only home matches."""
    response = client.get("/team/Chelsea/matches?home=true")
    assert response.status_code == 200
    data = response.json()
    matches = data.get("matches", [])
    for match in matches:
        assert match["home_team"] == "Chelsea"

def test_get_team_matches_with_away_only(client):
    """Test filtering to only away matches."""
    response = client.get("/team/Chelsea/matches?away=true")
    assert response.status_code == 200
    data = response.json()
    matches = data.get("matches", [])
    for match in matches:
        assert match["away_team"] == "Chelsea"

def test_get_team_matches_invalid_team(client):
    """Ensure non-existent team returns appropriate message."""
    response = client.get("/team/FakeUnited/matches")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
