from src.models.schemas import (
    StructuralReport, StructuralIssue, IssueSeverity,
    CulturalReport, ResistancePersona,
    FinanceReport, FinancialScenario,
    RiskReport, RiskItem,
    ReadinessReport, Intervention,
    EvaluatorReport, ExecutiveBrief
)
import random

def get_mock_structural_report() -> StructuralReport:
    return StructuralReport(
        bottlenecks=[
            StructuralIssue(type="Span of Control", description="Head of Engineering has too many direct reports (12).", severity=IssueSeverity.HIGH, affected_units=["Engineering"]),
            StructuralIssue(type="Decision Bottleneck", description="Product approval process is centralized on the CPO.", severity=IssueSeverity.MEDIUM, affected_units=["Product"])
        ],
        span_of_control_issues=[
            StructuralIssue(type="Span of Control", description="Sales Managers average 15 reps each.", severity=IssueSeverity.HIGH, affected_units=["Sales"])
        ],
        overloaded_teams=["Engineering", "Customer Support"],
        recommendations=["Hire 2 Engineering Leads", "Delegate product approval authority", "Split Sales teams"],
        structural_friction_score=0.75
    )

def get_mock_cultural_report() -> CulturalReport:
    return CulturalReport(
        resistance_personas=[
            ResistancePersona(persona_id="The Traditionalists", description="Long-tenured employees in Ops who fear automation.", members_count=12, primary_concern="Job Security"),
            ResistancePersona(persona_id="The Skeptics", description="Mid-level managers burnt out by previous failed changes.", members_count=8, primary_concern="Change Fatigue")
        ],
        culture_friction_score=0.65,
        leadership_alignment_score=0.8,
        psychological_safety_index=0.55,
        early_warnings=["High stress in Ops", "Rumors of layoffs in Sales"]
    )

def get_mock_finance_report() -> FinanceReport:
    return FinanceReport(
        roi_forecast={
            "best": FinancialScenario(scenario_name="Best Case", payback_months=9.0, npv=1500000.0, irr=25.0),
            "base": FinancialScenario(scenario_name="Base Case", payback_months=14.0, npv=850000.0, irr=15.0),
            "worst": FinancialScenario(scenario_name="Worst Case", payback_months=24.0, npv=100000.0, irr=5.0)
        },
        value_leakage_hotspots=["Inefficient Engineering Handoffs", "Sales Churn"],
        projected_savings=450000.0,
        scenario_analysis=[{"metric": "Training Cost", "sensitivity": "High"}]
    )

def get_mock_risk_report() -> RiskReport:
    return RiskReport(
        compliance_gaps=["GDPR training outdated for 20% of staff"],
        exposure_ranking=[
            RiskItem(risk_id="R1", description="Key Talent Flight", probability=0.4, impact=0.8, mitigation="Retention bonuses"),
            RiskItem(risk_id="R2", description="Data Breach during migration", probability=0.1, impact=0.9, mitigation="Security audit")
        ],
        mitigation_actions=["Update GDPR training", "Implement retention plan"],
        overall_risk_score=0.4
    )

def get_mock_readiness_report() -> ReadinessReport:
    return ReadinessReport(
        readiness_heatmap={"Engineering": 0.8, "Sales": 0.4, "Marketing": 0.6, "HR": 0.9},
        adoption_probability_by_role={"Manager": 0.7, "IC": 0.5, "Exec": 0.9},
        intervention_sequence=[
            Intervention(phase="Phase 1", action="Communication Town Hall", owner="CEO", effort_estimate="Low"),
            Intervention(phase="Phase 1", action="Manager Training", owner="HR", effort_estimate="Medium"),
            Intervention(phase="Phase 2", action="Tool Rollout", owner="IT", effort_estimate="High")
        ]
    )

def get_mock_evaluator_report() -> EvaluatorReport:
    return EvaluatorReport(
        is_valid=True,
        issues=[],
        score=0.9
    )

def get_mock_executive_brief() -> ExecutiveBrief:
    return ExecutiveBrief(
        summary="The organization shows moderate readiness. Financial indicators are positive, but structural bottlenecks in Engineering and cultural resistance in Operations need immediate attention.",
        key_findings=[
            "Engineering is a structural bottleneck due to high span of control.",
            "ROI is projected at 15% for the base case.",
            "Cultural resistance is concentrated in the Operations team."
        ],
        strategic_recommendations=[
            "Restructure Engineering leadership immediately.",
            "Launch a targeted change management program for Operations.",
            "Proceed with the investment but monitor adoption metrics closely."
        ],
        financial_outlook="Positive ROI expected within 14 months. NPV of $850k.",
        risk_assessment="Medium risk driven by potential talent flight and change fatigue.",
        next_steps=["Approve Engineering hires", "Schedule Town Hall", "Finalize budget"]
    )
