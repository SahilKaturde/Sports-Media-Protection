from fastapi import FastAPI,HTTPException


from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from database import engine

app = FastAPI(title="Sports Media Protection")

@app.get("/")
def home():
    return {
        "message":"Sports Media Protection"
    }


@app.get("/db-check")
def database_check():

    try:
        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT current_database(),current_user")
            )

            database,user = result.fetchone()

            return {
                "status":"connected",
                "database":database,
                "user":user,
            }
    except SQLAlchemyError as error:
        print(f"Database connection error:{error}")

        raise HTTPException(
            status_code=503,
            detail="database connection failed"
        )

        
@app.get("/health")
def health():
    return {
        "message":"Sports Media Protection API is working"
    }

