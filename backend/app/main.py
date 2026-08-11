from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend.app.database import get_db
from backend.app.routers.auth import router as auth_router
from backend.app.routers.chat import router as chat_router


# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="Company Employee Chatbot",
    description="Internal chatbot for company employees",
    version="1.0.0"
)


# ==========================================
# BASE DIRECTORIES
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

FRONTEND_DIR = BASE_DIR / "frontend"


# ==========================================
# STATIC FILES
# ==========================================

app.mount(
    "/images",
    StaticFiles(directory=FRONTEND_DIR / "images"),
    name="images"
)

app.mount(
    "/css",
    StaticFiles(directory=FRONTEND_DIR / "css"),
    name="css"
)

app.mount(
    "/js",
    StaticFiles(directory=FRONTEND_DIR / "js"),
    name="js"
)


# ==========================================
# API ROUTERS
# ==========================================

app.include_router(auth_router)

app.include_router(chat_router)


# ==========================================
# FRONTEND PAGES
# ==========================================

@app.get("/login")
def login_page():

    return FileResponse(
        FRONTEND_DIR / "index.html"
    )


@app.get("/chat")
def chat_page():

    return FileResponse(
        FRONTEND_DIR / "chat.html"
    )


# ==========================================
# ROOT
# ==========================================

@app.get("/")
def root():

    return {
        "message": "Company Employee Chatbot API is running"
    }


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# ==========================================
# DATABASE TEST
# ==========================================

@app.get("/db-test")
def database_test():

    db = get_db()

    if not db:

        return {
            "status": "error",
            "message": "Database connection failed"
        }

    try:

        cursor = db.cursor()

        cursor.execute(
            "SELECT DATABASE()"
        )

        result = cursor.fetchone()

        cursor.close()

        db.close()

        return {
            "status": "success",
            "database": result[0]
        }

    except Exception as error:

        db.close()

        return {
            "status": "error",
            "message": str(error)
        }