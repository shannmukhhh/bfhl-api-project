import os
import re
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Any

# ---- Environment variables ----
FULL_NAME = os.getenv("FULL_NAME", "john_doe")   # lowercase with underscores
DOB = os.getenv("DOB_DDMMYYYY", "17091999")
EMAIL = os.getenv("EMAIL", "john@xyz.com")
ROLL = os.getenv("ROLL_NUMBER", "ABCD123")

class InputModel(BaseModel):
    data: List[Any]

app = FastAPI()

def build_response(payload: InputModel):
    data = payload.data

    odd, even, alph, special = [], [], [], []
    letters_seq = []
    total_sum = 0

    for item in data:
        s = str(item)

        # Only alphabets
        if re.fullmatch(r"[A-Za-z]+", s):
            alph.append(s.upper())
            letters_seq.extend(list(s))
            continue

        # Only integers
        if re.fullmatch(r"-?\d+", s):
            n = int(s)
            (even if n % 2 == 0 else odd).append(s)  # keep as string
            total_sum += n
            continue

        # Only special chars
        if re.fullmatch(r"[^A-Za-z0-9]+", s):
            special.append(s)
            continue

        # Mixed → only take letters for concat_string
        for ch in s:
            if ch.isalpha():
                letters_seq.append(ch)

    # Reverse + alternating caps
    rev = list(reversed(letters_seq))
    concat = "".join(ch.upper() if i % 2 == 0 else ch.lower() for i, ch in enumerate(rev))

    return {
        "is_success": True,
        "user_id": f"{FULL_NAME}_{DOB}",
        "email": EMAIL,
        "roll_number": ROLL,
        "odd_numbers": odd,
        "even_numbers": even,
        "alphabets": alph,
        "special_characters": special,
        "sum": str(total_sum),
        "concat_string": concat
    }

@app.post("/bfhl")
def bfhl(payload: InputModel):
    try:
        return build_response(payload)
    except Exception as e:
        return {
            "is_success": False,
            "user_id": f"{FULL_NAME}_{DOB}",
            "email": EMAIL,
            "roll_number": ROLL,
            "odd_numbers": [],
            "even_numbers": [],
            "alphabets": [],
            "special_characters": [],
            "sum": "0",
            "concat_string": "",
            "error": str(e)
        }
