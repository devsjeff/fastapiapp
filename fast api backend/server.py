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
array = [{"id":2 , "Message":"how are you" },{"id":8 , "Message":"hi" },{"id":6, "Message":"app bahut cute ho" }]
@app.get("/")
async def root():
    return array