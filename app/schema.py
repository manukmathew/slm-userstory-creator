from pydantic import BaseModel

class FeatureInput(BaseModel):
    feature: str