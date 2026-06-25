from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

print("=== LOADED THIS FILE ===")

app = FastAPI()

app.add_middleware(
CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
array = [{"id":1 , "Message":"how are you" },{"id":2 , "Message":"how are you" },{"id":6, "Message":"how are you" }]
@app.get("/")
async def root():
    return array