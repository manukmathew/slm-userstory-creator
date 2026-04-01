def build_prompt(feature, context):
    return f"""
You are an expert Agile analyst.

Context:
{context}

Task:
Convert the following feature into:
- User Stories
- Acceptance Criteria
- Tasks

Feature:
{feature}

Output format:
User Story:
Acceptance Criteria:
Tasks:
"""