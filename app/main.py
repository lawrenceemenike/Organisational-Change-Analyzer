import streamlit as st
import pandas as pd
import json
import time
from src.data.generator import SyntheticDataGenerator, ComplexityLevel, FrictionIntensity
from src.core.graph import create_graph
from src.models.schemas import AgentState, Employee, OrgChart

st.set_page_config(
    page_title="Organizational Change Analyzer",
    page_icon="🏢",
    layout="wide"
)

# --- Sidebar ---
st.sidebar.title("Configuration")
org_size = st.sidebar.slider("Organization Size", 50, 250, 100, 50)
complexity = st.sidebar.selectbox("Complexity Level", [e.value for e in ComplexityLevel], index=1)
friction = st.sidebar.selectbox("Friction Intensity", [e.value for e in FrictionIntensity], index=1)
seed = st.sidebar.number_input("Random Seed", value=42)

if st.sidebar.button("Run Analysis"):
    with st.spinner("Initializing Synthetic Organization..."):
        # Generate Data
        gen = SyntheticDataGenerator(
            org_size=org_size, 
            complexity=ComplexityLevel(complexity), 
            friction=FrictionIntensity(friction), 
            seed=seed
        )
        data = gen.generate_all()
        
        # Prepare State
        run_id = str(int(time.time()))
        state = {
            "run_id": run_id,
            "employees": [Employee(**e) for e in data['employees'].to_dict('records')],
            "org_chart": OrgChart(**data['org_chart']),
            "sentiment_data": data['sentiment'].to_dict('records'),
            "skills_data": data['skills'].to_dict('records'),
            "training_data": data['training'].to_dict('records'),
            "adoption_data": data['adoption'].to_dict('records'),
            "financial_data": data['financial'].to_dict('records'),
            "resistance_data": data['resistance'].to_dict('records'),
            "structural_report": None,
            "cultural_report": None,
            "finance_report": None,
            "risk_report": None,
            "readiness_report": None,
            "evaluator_report": None,
            "executive_brief": None
        }
        
        st.session_state['data'] = data
        st.session_state['state'] = state
        st.session_state['run_id'] = int(time.time())
        
    with st.spinner("Running Multi-Agent Pipeline..."):
        # Run Graph
        graph = create_graph()
        # For prototype, we run it synchronously. In prod, this would be async/streamed.
        final_state = graph.invoke(state)
        st.session_state['final_state'] = final_state
        st.success("Analysis Complete!")

# --- Main Content ---
st.title("Organizational Change Analyzer")

if 'final_state' in st.session_state:
    state = st.session_state['final_state']
    
    # Tabs
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Executive Brief", 
        "Dashboard", 
        "Readiness Heatmap", 
        "Resistance Map", 
        "Financial Scorecard",
        "Raw Data"
    ])
    
    with tab1:
        if state.get('executive_brief'):
            brief = state['executive_brief']
            st.header("Executive Brief")
            st.markdown(f"**Summary:** {brief.summary}")
            
            col1, col2 = st.columns(2)
            with col1:
                st.subheader("Key Findings")
                for item in brief.key_findings:
                    st.write(f"- {item}")
            with col2:
                st.subheader("Strategic Recommendations")
                for item in brief.strategic_recommendations:
                    st.write(f"- {item}")
                    
            st.subheader("Financial Outlook")
            st.write(brief.financial_outlook)
            
            st.subheader("Risk Assessment")
            st.write(brief.risk_assessment)
        else:
            st.warning("Executive Brief not generated.")

    with tab2:
        st.header("Key Performance Indicators")
        col1, col2, col3 = st.columns(3)
        
        if state.get('structural_report'):
            col1.metric("Structural Friction", f"{state['structural_report'].structural_friction_score:.2f}")
            
        if state.get('cultural_report'):
            col2.metric("Cultural Friction", f"{state['cultural_report'].culture_friction_score:.2f}")
            col3.metric("Psychological Safety", f"{state['cultural_report'].psychological_safety_index:.2f}")
            
        st.subheader("Issues & Bottlenecks")
        if state.get('structural_report'):
            st.write("**Structural Bottlenecks:**")
            for b in state['structural_report'].bottlenecks:
                st.write(f"- {b.description} ({b.severity})")

    with tab3:
        st.header("Readiness Heatmap")
        if state.get('readiness_report'):
            heatmap_data = state['readiness_report'].readiness_heatmap
            df_heatmap = pd.DataFrame(list(heatmap_data.items()), columns=['Department', 'Score'])
            st.bar_chart(df_heatmap.set_index('Department'))
            
            st.subheader("Intervention Sequence")
            for i, intervention in enumerate(state['readiness_report'].intervention_sequence):
                st.write(f"{i+1}. **{intervention.phase}**: {intervention.action} (Owner: {intervention.owner})")

    with tab4:
        st.header("Resistance Map")
        if state.get('cultural_report'):
            st.write("Identified Resistance Personas:")
            for persona in state['cultural_report'].resistance_personas:
                with st.expander(f"{persona.persona_id} ({persona.members_count} members)"):
                    st.write(persona.description)
                    st.write(f"Primary Concern: {persona.primary_concern}")

    with tab5:
        st.header("Financial Scorecard")
        if state.get('finance_report'):
            roi = state['finance_report'].roi_forecast
            st.subheader("ROI Forecast")
            
            cols = st.columns(3)
            for i, (scenario, metrics) in enumerate(roi.items()):
                with cols[i]:
                    st.markdown(f"**{scenario.upper()}**")
                    st.write(f"Payback: {metrics.payback_months} months")
                    st.write(f"NPV: ${metrics.npv:,.2f}")
                    st.write(f"IRR: {metrics.irr}%")
            
            st.metric("Projected Savings", f"${state['finance_report'].projected_savings:,.2f}")

    with tab6:
        st.header("Raw Data")
        if 'data' in st.session_state:
            data = st.session_state['data']
            st.subheader("Employees")
            st.dataframe(data['employees'])
            st.subheader("Sentiment")
            st.dataframe(data['sentiment'])
            
            # Download buttons
            st.download_button(
                "Download Employees CSV",
                data['employees'].to_csv(index=False),
                "employees.csv",
                "text/csv"
            )

else:
    st.info("Configure the organization in the sidebar and click 'Run Analysis' to start.")
