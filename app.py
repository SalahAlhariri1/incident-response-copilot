import json
import os
from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference

load_dotenv()

api_key = os.getenv("IBM_API_KEY")
project_id = os.getenv("IBM_PROJECT_ID")
watsonx_url = os.getenv("IBM_WATSONX_URL")
model_id = os.getenv("IBM_MODEL_ID")

credentials = Credentials(
    url=watsonx_url,
    api_key=api_key
)

model = ModelInference(
    model_id=model_id,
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


def analyze_incident(incident_description):
    prompt = f"""
{SYSTEM_PROMPT}

Analyze the following incident:

--- INCIDENT START ---

{incident_description}

--- INCIDENT END ---

Return only the JSON response.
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

        return json.loads(json_text)

    except json.JSONDecodeError:
        return {
            "error": "Model returned invalid JSON",
            "raw_response": response
        }

if __name__ == "__main__":

    print("\nEnterprise Incident Response Copilot")
    print("=====================================")

    incident = input("\nDescribe the incident:\n> ")

    result = analyze_incident(incident)

    print("\nAnalysis:\n")
    print(json.dumps(result, indent=2))