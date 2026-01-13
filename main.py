from fastapi import FastAPI
from pydantic import BaseModel
import subprocess
import tempfile
import os

app = FastAPI()

class Code(BaseModel):
    code: str

@app.post("/run")
def run_code(data: Code):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as f:
        f.write(data.code.encode())
        filename = f.name

    try:
        result = subprocess.run(
            ["python3", filename],
            capture_output=True,
            text=True,
            timeout=3
        )
        return {
            "output": result.stdout,
            "error": result.stderr
        }
    except Exception as e:
        return {"error": str(e)}
    finally:
        os.remove(filename)
