from fastapi import FastAPI
from end_points import get_all_routers
from database_initializer import create_tables

app = FastAPI(
    title = "(Ali, Sam, Kam) - Project",
    description = "Multi Database Connection",
    version = "1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

for router in get_all_routers():
    app.include_router(router)
    
@app.on_event("startup")
async def startup():
    create_tables()
    print("Database connected!")

@app.on_event("shutdown")
async def shutdown():
    print("Database connection closed")