import json
import os
from src.models.schemas import StructuralReport, CulturalReport, FinanceReport, RiskReport, ReadinessReport

def evaluate_outputs(output_dir="."):
    reports = {
        "structural_report.json": StructuralReport,
        "cultural_report.json": CulturalReport,
        "finance_report.json": FinanceReport,
        "risk_report.json": RiskReport,
        "readiness_report.json": ReadinessReport
    }
    
    results = {}
    
    for filename, schema in reports.items():
        filepath = os.path.join(output_dir, filename)
        if not os.path.exists(filepath):
            results[filename] = "Missing"
            continue
            
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
            schema(**data)
            results[filename] = "Valid"
        except Exception as e:
            results[filename] = f"Invalid: {e}"
            
    return results

if __name__ == "__main__":
    # For demo purposes, we check if we can validate sample data if it existed
    print("Evaluation Script Ready. Run this after a pipeline execution to validate outputs.")
