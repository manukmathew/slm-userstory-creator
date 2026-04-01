from fastapi import FastAPI
from app.schema import FeatureInput
from app.rag import retrieve_context
from app.model import generate_response
from app.prompt import build_prompt

app = FastAPI()

@app.post("/generate")
def generate(feature_input: FeatureInput):
    feature = feature_input.feature

    context = retrieve_context(feature)
    prompt = build_prompt(feature, context)

    result = generate_response(prompt)

    return {
        "feature": feature,
        "generated_output": result
    }