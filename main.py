import uvicorn
from fastapi import FastAPI
from petrova_logger import log, request_id_middleware

app = FastAPI()

# Add middleware
app.middleware("http")(request_id_middleware)


@app.get("/users/{user_id}")
async def get_user(user_id: str):
    log.info("User fetched", user_id=user_id, action="get_user")
    return {"user_id": user_id}


if __name__ =='__main__':
    uvicorn.run(app)