import streamlit as st
import sys
import os


# Ensure root directory is in python path to import agents
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.orchestrator import Orchestrator

st.set_page_config(page_title="CL Verification Agent", layout="wide", page_icon="🛡️")

st.title("🛡️ CL Verification Triage Agent")
st.markdown("### AI-Driven Quality Assurance & Risk Assessment")

# Sidebar for status
with st.sidebar:
    st.header("System Status")
    st.success("Orchestrator: Online")
    st.success("RAG Memory: Connected")
    st.info("Tools: Mock Mode")

# Input Section
col1, col2 = st.columns([3, 1])
with col1:
    cl_id = st.text_input("Enter Changelist ID (CL ID):", value="837231917", help="Try 837231917 (Mandatory) or 837733402 (NA)")
with col2:
    st.write("") # Spacer
    st.write("")
    analyze_btn = st.button("🚀 Analyze CL", use_container_width=True)

if analyze_btn:
    with st.spinner("🤖 Agents are collaborating (Intake -> Reasoning -> Decision)..."):
        try:
            # Initialize and Run Orchestrator
            # Initialize and Run Orchestrator
            orchestrator = Orchestrator()
            result = orchestrator.process_cl(cl_id)
            
            # Extract key results
            decision_data = result['decision']
            recommendation = decision_data['recommendation']
            reason = decision_data['reason']
            risk = result['reasoning'].get('risk_score', 'UNKNOWN')
            
            # --- Main Result Display ---
            st.divider()
            r_col1, r_col2, r_col3 = st.columns(3)
            
            with r_col1:
                if recommendation == "Mandatory":
                    st.error(f"## {recommendation}")
                else:
                    st.success(f"## {recommendation}")
                st.caption("Final Recommendation")
                
            with r_col2:
                st.metric("Risk Level", risk, delta="High" if risk=="HIGH" else "Low", delta_color="inverse")
                
            with r_col3:
                st.metric("Priority", decision_data['priority'])

            st.info(f"**Reason:** {reason}")
            
            # --- Detailed Trace ---
            st.divider()
            with st.expander("🔍 View Agent Reasoning Trace", expanded=False):
                tab1, tab2, tab3 = st.tabs(["Context", "Reasoning", "Full JSON"])
                
                with tab1:
                    st.subheader("Intake Context")
                    st.write("**Description:**", result['context']['metadata'].get('description'))
                    st.write("**Comments Sample:**", result['context']['comments'])
                    st.write("**Linked Bug:**", result['context']['bug_data'])
                
                with tab2:
                    st.subheader("Analysis")
                    st.write("**Historical Memory Matches:**")
                    st.text(result['reasoning']['historical_precedents'])
                    
                with tab3:
                    st.json(result)
            
            # --- Feedback Loop ---
            st.divider()
            st.subheader("Human-in-the-Loop Feedback")
            f_col1, f_col2 = st.columns(2)
            with f_col1:
                if st.button("✅ Approve Decision"):
                    st.toast("Decision approved and logged to Memory Bank!")
            with f_col2:
                if st.button("❌ Override / Reject"):
                    st.warning("Override logged. System will retrain on this correction.")

        except Exception as e:
            st.error(f"An error occurred: {e}")
            import traceback
            st.text(traceback.format_exc())
