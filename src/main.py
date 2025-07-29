from fastapi import FastAPI
from src.models import Base
from src.database import engine
from src.routers import auth, todos, admin, users

app_version = "1.0.0"

app = FastAPI(
    title="Todo App API",
    version=app_version,
)

# create all tables in the database if db does not exist
Base.metadata.create_all(bind=engine)

@app.get('/healthy')
def health_check():
    return {'status': 'Healthy'}

app.include_router(auth.router)
app.include_router(todos.router)
app.include_router(admin.router)
app.include_router(users.router)
