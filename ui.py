import streamlit as st

from app import (
    analyze_incident,
    generate_technical_update,
    generate_executive_update,
    create_notion_incident
)

st.set_page_config(
    page_title="Incident Response Copilot",
    page_icon="🚨",
    layout="wide"
)

if "result" not in st.session_state:
    st.session_state.result = None

if "incident" not in st.session_state:
    st.session_state.incident = ""

st.title("Enterprise Incident Response Copilot")

st.caption(
    "AI-assisted incident triage powered by IBM watsonx.ai, Granite, and internal runbooks."
)

incident = st.text_area(
    "Describe the incident",
    height=180,
    placeholder="Example: Customers cannot complete checkout. Database CPU is 98%."
)

# ANALYZE BUTTON
if st.button("Analyze Incident"):

    if not incident.strip():
        st.warning("Please enter an incident.")

    else:
        with st.spinner("Analyzing incident..."):
            st.session_state.result = analyze_incident(incident)
            st.session_state.incident = incident


# DISPLAY SAVED RESULT
if st.session_state.result:

    result = st.session_state.result
    incident = st.session_state.incident

    if "error" in result:
        st.error(result["error"])

    else:
        st.subheader("Incident Analysis")

        col1, col2, col3 = st.columns(3)

        col1.metric("Severity", result["severity"])

        col2.metric(
            "Runbook",
            result["runbook_source"].replace(".txt", "")
        )

        col3.metric(
            "Response Time",
            f"{result['response_time_seconds']}s"
        )

        st.divider()

        st.subheader("Summary")
        st.write(result["summary"])

        st.subheader("Likely Causes")
        for cause in result["likely_causes"]:
            st.write(f"- {cause}")

        st.subheader("Recommended Actions")
        for action in result["recommended_actions"]:
            st.write(f"- {action}")

        st.caption(
            f"Runbook similarity score: {result['runbook_match_score']}"
        )

        st.divider()

        st.subheader("Stakeholder Actions")

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("Generate Technical Update", use_container_width=True):
                technical = generate_technical_update(incident, result)
                st.write("### Technical Update")
                st.write(technical)

        with col2:
            if st.button("Generate Executive Update", use_container_width=True):
                executive = generate_executive_update(incident, result)
                st.write("### Executive Update")
                st.write(executive)

        with col3:
            if st.button("Create Incident Record", use_container_width=True):
                create_notion_incident(incident, result)
                st.success("Incident saved to Notion.")