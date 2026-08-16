# 90-Second Demo Script

## Opening

Imagine I'm working with an IT operations team that spends significant time manually triaging incidents, searching internal runbooks, and writing stakeholder updates.

I built the Enterprise Incident Response Copilot to automate that initial workflow using IBM watsonx.ai and Granite.

## Demo

I'll enter a production incident:

> Customers cannot complete checkout and database CPU is at 98%.

The system first uses IBM Granite embeddings to compare the incident against internal company runbooks and retrieve the most relevant procedure.

It then sends the incident and retrieved runbook to IBM Granite through watsonx.ai.

Within a few seconds, it returns:

* Severity
* Incident summary
* Likely causes
* Recommended actions
* The runbook used

The system can also generate separate technical and executive updates, allowing the same incident information to be communicated appropriately to different stakeholders.

Finally, I can create an incident record directly in Notion through the API.

## Results

I tested the system across 10 simulated production incidents.

It achieved:

* **90% runbook retrieval accuracy**
* **Approximately 2.35-second average response time**

## Closing

This proof of concept demonstrates how enterprise AI can augment an existing incident-response workflow without requiring teams to replace their current tools.
