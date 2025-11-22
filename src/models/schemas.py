from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict, Any
from enum import Enum

# --- Core Entities ---

class Employee(BaseModel):
    employee_id: str
    name: str
    department: str
    role: str
    manager_id: Optional[str]
    tenure_years: float
    performance_score: float = Field(..., ge=1.0, le=5.0)

class OrgNode(BaseModel):
    id: str
    name: str
    role: str
    department: str
    children: List['OrgNode'] = []

class OrgChart(BaseModel):
    id: str
    name: str
    role: str
    department: str
    children: List[OrgNode] = []

# --- Agent Reports ---

class IssueSeverity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class StructuralIssue(BaseModel):
    type: str
    description: str
    severity: IssueSeverity
    affected_units: List[str]

class StructuralReport(BaseModel):
    bottlenecks: List[StructuralIssue]
    span_of_control_issues: List[StructuralIssue]
    overloaded_teams: List[str]
    recommendations: List[str]
    structural_friction_score: float = Field(..., ge=0.0, le=1.0)

class ResistancePersona(BaseModel):
    persona_id: str
    description: str
    members_count: int
    primary_concern: str

class CulturalReport(BaseModel):
    resistance_personas: List[ResistancePersona]
    culture_friction_score: float = Field(..., ge=0.0, le=1.0)
    leadership_alignment_score: float = Field(..., ge=0.0, le=1.0)
    psychological_safety_index: float = Field(..., ge=0.0, le=1.0)
    early_warnings: List[str]

class FinancialScenario(BaseModel):
    scenario_name: str
    payback_months: float
    npv: float
    irr: float

class FinanceReport(BaseModel):
    roi_forecast: Dict[str, FinancialScenario] # best, base, worst
    value_leakage_hotspots: List[str]
    projected_savings: float
    scenario_analysis: List[Dict[str, Any]]

class RiskItem(BaseModel):
    risk_id: str
    description: str
    probability: float
    impact: float
    mitigation: str

class RiskReport(BaseModel):
    compliance_gaps: List[str]
    exposure_ranking: List[RiskItem]
    mitigation_actions: List[str]
    overall_risk_score: float = Field(..., ge=0.0, le=1.0)

class Intervention(BaseModel):
    phase: str
    action: str
    owner: str
    effort_estimate: str # e.g. "2 weeks", "High"

class ReadinessReport(BaseModel):
    readiness_heatmap: Dict[str, float] # dept -> score
    adoption_probability_by_role: Dict[str, float]
    intervention_sequence: List[Intervention]

# --- Evaluator & Executive Brief ---

class EvaluatorReport(BaseModel):
    is_valid: bool
    issues: List[str]
    score: float

class ExecutiveBrief(BaseModel):
    summary: str
    key_findings: List[str]
    strategic_recommendations: List[str]
    financial_outlook: str
    risk_assessment: str
    next_steps: List[str]

# --- State ---

from typing import TypedDict

class AgentState(TypedDict):
    # Inputs
    run_id: Optional[str]
    employees: List[Employee]
    org_chart: OrgChart
    sentiment_data: List[Dict[str, Any]]
    skills_data: List[Dict[str, Any]]
    training_data: List[Dict[str, Any]]
    adoption_data: List[Dict[str, Any]]
    financial_data: List[Dict[str, Any]]
    resistance_data: List[Dict[str, Any]]
    
    # Outputs
    structural_report: Optional[StructuralReport]
    cultural_report: Optional[CulturalReport]
    finance_report: Optional[FinanceReport]
    risk_report: Optional[RiskReport]
    readiness_report: Optional[ReadinessReport]
    evaluator_report: Optional[EvaluatorReport]
    executive_brief: Optional[ExecutiveBrief]
