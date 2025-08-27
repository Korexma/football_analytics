# main.py
from fastapi import FastAPI
from api.team_stats.router import router as team_stats_router


app = FastAPI()

# Register the router
app.include_router(team_stats_router)


# Optional: basic root to test
@app.get("/")
def root():
    return {"message": "Welcome to Football Analytics API"}
