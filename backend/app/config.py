from fastapi import FastAPI
from app.api.routes import auth, expenses
from app.database import Base, engine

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