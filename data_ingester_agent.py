from fastapi import FastAPI
import requests, json, os
from datetime import datetime


app = FastAPI()

RAW_DATA_DIR = "./raw_data"

@app.post("/download")
def download(input_json: dict):
    print(f"download called with: {input_json}")
    endpoint = input_json["endpoint"]
    source = input_json["source"]
    
    os.makedirs(f"{RAW_DATA_DIR}/{source}", exist_ok=True)

    print(f"calling endpoint: {endpoint}")
    resp = requests.get(endpoint)
    print(f"got response: {resp}")
    data = resp.json()

    ts = datetime.utcnow().strftime("%Y%m%d%H%M%S")

    raw_path = f"{RAW_DATA_DIR}/{source}/{ts}.json"
    meta_path = f"{RAW_DATA_DIR}/{source}/{ts}.meta.json"

    # save raw data
    with open(raw_path, "w") as f:
        json.dump(data, f)

    # generate meta
    sample = data[0] if isinstance(data, list) else data
    meta = {
        "columns": list(sample.keys()),
        "sample_record": sample,
        "source": source
    }

    with open(meta_path, "w") as f:
        json.dump(meta, f)

    return {
        "raw_path": raw_path,
        "meta_path": meta_path
    }
    