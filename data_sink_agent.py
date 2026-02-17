from fastapi import FastAPI
import shutil

app = FastAPI()

@app.post("/save")
def save(path: str, entity: str):
    dest = f"./final/{entity}"
    shutil.copytree(path, dest, dirs_exist_ok=True)
    return {"saved_to": dest}