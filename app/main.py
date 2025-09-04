from fastapi import FastAPI
from app.api.endpoints import auth, papers
from apscheduler.schedulers.background import BackgroundScheduler
from app.core.sync_views import sync_view_counts
import atexit

app = FastAPI(title="Research Papers Manager")

# API Routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(papers.router, prefix="/papers", tags=["Papers"])

# create and configure scheduler
scheduler = BackgroundScheduler()

def start_scheduler():
    """start scheduler"""
    # add sync job every 10 minutes
    scheduler.add_job(
        func=sync_view_counts,
        trigger="interval",
        minutes=10,
        id="sync_view_counts",
        name="Sync view counts",
        replace_existing=True
    )
    
    # start the scheduler
    scheduler.start()
    print("Scheduler started for view counts sync")

# shutdown scheduler on program exit
def shutdown_scheduler():
    """shutdown scheduler"""
    if scheduler.running:
        scheduler.shutdown()
    print("Scheduler shutdown")

# register start and shutdown functions
atexit.register(shutdown_scheduler)

# start scheduler
start_scheduler()

@app.get("/")
def root():
    return {"message": "Welcome to Research Papers Manager API"}

@app.get("/sync-views")
def manual_sync_views():
    sync_view_counts()
    return {"message": "View counts synced successfully"}