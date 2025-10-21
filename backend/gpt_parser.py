from openai import OpenAI
import os
from typing import Dict, List

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def parse_text_with_gpt(text: str) -> Dict[str, List[str]]:
    """Split text into sentences, words, and characters using GPT-5."""
    prompt = f"""
    You are a Chinese text analyzer. For the given Mandarin text,
    return a JSON object with keys:
    - sentences: list of full sentences
    - words: list of word units (semantic segmentation)
    - characters: list of individual Hanzi (simplified only)

    Text: {text}
    """
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
    )
    # The API returns content as a string; parse to dict
    return response.choices[0].message["content"]
