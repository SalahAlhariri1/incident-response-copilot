import json
import math
import time
import os
import requests
from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference, Embeddings




load_dotenv()

api_key = os.getenv("IBM_API_KEY")
project_id = os.getenv("IBM_PROJECT_ID")
watsonx_url = os.getenv("IBM_WATSONX_URL")
model_id = os.getenv("IBM_MODEL_ID")
embedding_model_id = os.getenv("IBM_EMBEDDING_MODEL_ID")
notion_token = os.getenv("NOTION_TOKEN")
notion_data_source_id = os.getenv("NOTION_DATA_SOURCE_ID")



credentials = Credentials(
    url=watsonx_url,
    api_key=api_key
)


model = ModelInference(
    model_id=model_id,
    credentials=credentials,
    project_id=project_id
)

embedding_model = Embeddings(
    model_id=embedding_model_id,
    credentials=credentials,
    project_id=project_id
)


SYSTEM_PROMPT = """
You are an enterprise IT incident response assistant.

Your job is to analyze infrastructure incidents and return structured information
that helps an IT operations team begin incident triage.

You must return ONLY valid JSON.

Return exactly these fields:

{
  "severity": "SEV-1, SEV-2, SEV-3, or SEV-4",
  "summary": "brief incident summary",
  "likely_causes": [
    "possible cause"
  ],
  "recommended_actions": [
    "recommended action"
  ]
}

Severity guidelines:

SEV-1:
Critical production outage or major business-wide impact.

SEV-2:
Major production degradation affecting customers or important services.

SEV-3:
Limited degradation with manageable business impact.

SEV-4:
Minor issue with little or no immediate business impact.

Do not invent facts that are not supported by the incident.
Likely causes must be presented as possibilities, not certainties.
"""



def load_runbooks():
    runbooks = []

    for filename in os.listdir("runbooks"):
        if filename.endswith(".txt"):
            path = os.path.join("runbooks", filename)

            with open(path, "r", encoding="utf-8") as file:
                runbooks.append({
                    "filename": filename,
                    "text": file.read()
                })

    return runbooks





def analyze_incident(incident_description):
    start_time = time.time()
    runbook, similarity_score = retrieve_runbook(incident_description)

    prompt = f"""
{SYSTEM_PROMPT}

Analyze the following incident:

--- INCIDENT ---

{incident_description}

--- RELEVANT COMPANY RUNBOOK ---

{runbook["text"]}

--- END RUNBOOK ---

Use the company runbook when recommending actions.

Return only JSON.
"""

    response = model.generate_text(
        prompt=prompt,
        params={
            "max_new_tokens": 500,
            "temperature": 0.1
        }
    )

    try:
        start = response.find("{")
        end = response.rfind("}") + 1

        json_text = response[start:end]
        result = json.loads(json_text)

        result["runbook_source"] = runbook["filename"]
        result["runbook_match_score"] = round(similarity_score, 3)
        result["response_time_seconds"] = round(time.time() - start_time, 2)

        return result

    except json.JSONDecodeError:
        return {
            "error": "Model returned invalid JSON",
            "raw_response": response
        }

def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(y * y for y in b))

    return dot / (magnitude_a * magnitude_b)

def retrieve_runbook(incident_description):

    runbooks = load_runbooks()

    texts = [runbook["text"] for runbook in runbooks]

    document_vectors = embedding_model.embed_documents(texts=texts)

    incident_vector = embedding_model.embed_query(
        text=incident_description
     )

    scores = [
        cosine_similarity(incident_vector, vector)
        for vector in document_vectors

    ]



    best_index = scores.index(max(scores))

    return (
        runbooks[best_index],
        scores[best_index]
    )


def generate_technical_update(incident, analysis):
    prompt = f"""
Write a concise technical incident update for engineers.

Incident:
{incident}

Analysis:
{json.dumps(analysis)}

Include impact, likely cause, and recommended actions.
Keep it under 120 words.
"""

    return model.generate_text(
        prompt=prompt,
        params={"max_new_tokens": 250, "temperature": 0.2}
    )


def generate_executive_update(incident, analysis):
    prompt = f"""
Write a concise incident update for a non-technical executive.

Incident:
{incident}

Analysis:
{json.dumps(analysis)}

Explain what is happening, customer/business impact,
and what the technical team is doing.

Keep it under 100 words.
"""

    return model.generate_text(
        prompt=prompt,
        params={"max_new_tokens": 200, "temperature": 0.2}
    )



def create_notion_incident(incident, analysis):

    url = "https://api.notion.com/v1/pages"

    headers = {
        "Authorization": f"Bearer {notion_token}",
        "Content-Type": "application/json",
        "Notion-Version": "2026-03-11"
    }

    data = {
        "parent": {
            "type": "data_source_id",
            "data_source_id": notion_data_source_id
        },

        "properties": {
            "Incident": {
                "title": [
                    {
                        "text": {
                            "content": incident[:100]
                        }
                    }
                ]
            },

            "Severity": {
                "select": {
                    "name": analysis["severity"]
                }
            },

            "Summary": {
                "rich_text": [
                    {
                        "text": {
                            "content": analysis["summary"]
                        }
                    }
                ]
            },

            "Runbook": {
                "rich_text": [
                    {
                        "text": {
                            "content": analysis["runbook_source"]
                        }
                    }
                ]
            },

            "Status": {
                "select": {
                    "name": "Open"
                }
            }
        }
    }

    response = requests.post(
        url,
        headers=headers,
        json=data
    )

    response.raise_for_status()

    return response.json()



if __name__ == "__main__":

    print("\nEnterprise Incident Response Copilot")
    print("=====================================")

    incident = input("\nDescribe the incident:\n> ")

    result = analyze_incident(incident)

    print("\nAnalysis:\n")
    print(json.dumps(result, indent=2))