# Enterprise Incident Response Copilot

AI-assisted incident triage system built with **IBM watsonx.ai, IBM Granite, Python, Streamlit, and Notion API**.

The project demonstrates how enterprise AI can help IT operations teams quickly analyze incidents, retrieve internal procedures, generate stakeholder updates, and document incidents.

## Problem

IT teams often spend valuable time:

* Manually analyzing alerts
* Searching internal runbooks
* Determining incident severity
* Writing stakeholder updates
* Documenting incidents across systems

This proof of concept automates the initial incident-response workflow.

## How It Works

```text
Incident Description
        ↓
IBM Granite Embeddings
        ↓
Runbook Similarity Search
        ↓
Best Matching Runbook
        ↓
IBM watsonx.ai / Granite
        ↓
Structured Incident Analysis
        ↓
Technical / Executive Updates
        ↓
Notion Incident Record
```

## Features

* AI-powered incident classification
* SEV-1 through SEV-4 severity assessment
* Semantic runbook retrieval using IBM Granite embeddings
* Recommended remediation actions grounded in company runbooks
* Technical stakeholder updates
* Executive-friendly incident updates
* Automatic Notion incident-record creation
* Response-time measurement
* Runbook retrieval accuracy testing

## Example

### Input

```text
Customers cannot complete checkout.
Database CPU utilization is 98%.
```

### Output

```json
{
  "severity": "SEV-2",
  "summary": "Checkout failures associated with high database CPU utilization.",
  "likely_causes": [
    "Heavy database workload",
    "Inefficient queries",
    "Resource saturation"
  ],
  "recommended_actions": [
    "Review database query performance",
    "Identify resource-intensive processes",
    "Check recent application changes"
  ],
  "runbook_source": "database_outage.txt",
  "response_time_seconds": 2.35
}
```

## Test Results

The system was evaluated across **10 simulated production incidents**.

* **Runbook retrieval accuracy:** 90%
* **Average response time:** approximately 2.35 seconds
* **Correct runbook retrieval:** 9/10 incidents

Test scenarios included:

* CPU/resource incidents
* Database outages
* Failed deployments
* Security incidents
* Authentication failures
* Network latency

## Tech Stack

* Python
* IBM watsonx.ai
* IBM Granite
* Granite Embeddings
* Streamlit
* REST APIs
* Notion API
* JSON
* Cosine similarity

## Project Structure

```text
incident-response-copilot/
│
├── app.py
├── ui.py
├── test_incidents.py
├── requirements.txt
│
├── runbooks/
│   ├── high_cpu.txt
│   ├── database_outage.txt
│   ├── deployment_rollback.txt
│   ├── auth_security.txt
│   └── network_latency.txt
│
└── docs/
    ├── discovery.md
    ├── architecture.md
    ├── results.md
    └── demo-script.md
```

## Running Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables in `.env`:

```text
IBM_API_KEY=
IBM_PROJECT_ID=
IBM_WATSONX_URL=
IBM_MODEL_ID=
IBM_EMBEDDING_MODEL_ID=
NOTION_TOKEN=
NOTION_DATA_SOURCE_ID=
```

Run the application:

```bash
streamlit run ui.py
```

## Business Value

The project explores how enterprise AI can augment existing IT workflows rather than replacing existing operational tools.

The proof of concept focuses on:

* Faster initial triage
* Consistent runbook usage
* Reduced manual documentation
* Better technical-to-business communication
* Integration with existing systems

## Project Goal

This project was built as a technical proof of concept demonstrating the workflow of a customer-facing technology solution:

**discover a business problem → design a solution → integrate enterprise technology → build a working POC → measure results → communicate business value.**
