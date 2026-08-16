# System Architecture

## Overview

The Enterprise Incident Response Copilot uses IBM watsonx.ai and IBM Granite models to analyze infrastructure incidents and retrieve relevant internal runbooks.

## Architecture

```text
Streamlit UI
    ↓
Python Backend
    ↓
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
Technical Update / Executive Update
    ↓
Notion Incident Record