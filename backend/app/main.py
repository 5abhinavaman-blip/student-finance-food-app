from fastapi import FastAPI
from app.api.routes import auth, expenses
from app.database import Base, engine
from app.api.routes import templates
from app.api.routes import analytics
from app.api.routes import mess
from app.api.routes import recommendations
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FINNFO API",
    version="1.0.0"
)

app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(expenses.router, prefix="/expenses", tags=["Expenses"])


@app.get("/")
def root():
    return {
        "message": "Welcome to FINNFO API"
    }
    app.include_router(
    templates.router,
    prefix="/templates",
    tags=["Templates"]
)
app.include_router(
    analytics.router,
    prefix="/analytics",
    tags=["Analytics"]
)

app.include_router(
    mess.router,
    prefix="/mess",
    tags=["Mess"]
    
)

app.include_router(
    recommendations.router,
    prefix="/recommendations",
    tags=["Recommendations"]
)