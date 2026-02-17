from fastapi import FastAPI
import json, os
from transformers import AutoModelForCausalLM, AutoTokenizer

app = FastAPI()

MODEL = "microsoft/Phi-3-mini-4k-instruct"
tokenizer = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL)

ONTOLOGY_PATH = "./ontology/ontology.json"
MAPPING_DIR = "./mapping"

@app.post("/map")
def map_dataset(input_json: dict):
    meta_path = input_json["meta_path"]
    print(f"map function called with meta_path: {meta_path}")
    with open(meta_path) as f:
        meta = json.load(f)

    with open(ONTOLOGY_PATH) as f:
        ontology = json.load(f)

    prompt = f"""
            You are an ontology mapping agent.

            Ontology:
            {json.dumps(ontology)}

            Dataset Meta:
            {json.dumps(meta)}

            Task:
            1. Identify the ontology entity this dataset belongs to.
            2. Create raw→ontology field mapping.
            3. Return JSON representation of the mapping.
        """


    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        padding=True,
        truncation=True
    )

    output = model.generate(
        input_ids=inputs["input_ids"],
        attention_mask=inputs["attention_mask"],
        max_new_tokens=500,
        do_sample=False
    )
    result = tokenizer.decode(output[0], skip_special_tokens=True)
    print(f"result >>>>>>>>>>>>>>: {result}")

    start_word = '# Create raw→ontology field mapping'
    end_word = '# Return JSON representation of the mapping'
    start_index = result.index(start_word) + len(start_word)
    end_index = result.index(end_word, start_index)
    
    mapping =result[start_index:end_index].strip()
    mapping = mapping.replace("raw_field_mapping = ", "").strip()
    print(f"mapping >>>>>>>>>>>>>>> : {mapping}")

    mapping = json.loads(mapping)

    os.makedirs(MAPPING_DIR, exist_ok=True)
    out_path = f"{MAPPING_DIR}/{meta['source']}.mapping.json"

    with open(out_path, "w") as f:
        json.dump(mapping, f, indent=2)

    print(f"mapping saved to: {out_path}")
    return {"mapping_path": out_path}
