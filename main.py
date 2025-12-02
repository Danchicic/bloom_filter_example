import logging

import uvicorn
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

from bloom import BloomFilter, __fill_bloom_filter_with_random

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


async def lifespan(app: FastAPI):
    __fill_bloom_filter_with_random()
    yield


class EmailSchema(BaseModel):
    email: str


app = FastAPI(lifespan=lifespan, swagger_ui_parameters={
    "displayRequestDuration": True
})


@app.get("/check_email")
async def root(email: str) -> dict[str, bool]:
    return {"contains": BloomFilter.contains(email)}


@app.post("/email")
async def email(body: EmailSchema):
    BloomFilter.add(str(body.email))
    raise HTTPException(status_code=status.HTTP_201_CREATED)


if __name__ == '__main__':
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
