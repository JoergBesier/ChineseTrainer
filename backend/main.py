from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, List

from .gpt_parser import parse_text_with_gpt

app = FastAPI()

class ParseRequest(BaseModel):
    text: str

@app.post("/parse_text")
async def parse_text(request: ParseRequest) -> Dict[str, List[str]]:
    text = request.text
    parsed = parse_text_with_gpt(text)
    return parsed
