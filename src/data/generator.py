import pandas as pd
import numpy as np
from faker import Faker
import json
import random
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from enum import Enum

class ComplexityLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class FrictionIntensity(str, Enum):
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"

class SyntheticDataGenerator:
    def __init__(self, org_size: int = 100, complexity: ComplexityLevel = ComplexityLevel.MEDIUM, friction: FrictionIntensity = FrictionIntensity.MODERATE, seed: int = 42):
        self.org_size = org_size
        self.complexity = complexity
        self.friction = friction
        self.seed = seed
        self.fake = Faker()
        Faker.seed(seed)
        np.random.seed(seed)
        random.seed(seed)
        
        self.departments = ["Engineering", "Product", "Sales", "Marketing", "HR", "Finance", "Operations"]
        self.roles = {
            "Engineering": ["Junior Engineer", "Senior Engineer", "Tech Lead", "Engineering Manager"],
            "Product": ["Associate PM", "Product Manager", "Senior PM", "Group PM"],
            "Sales": ["SDR", "Account Executive", "Sales Manager", "Director of Sales"],
            "Marketing": ["Marketing Specialist", "Content Strategist", "Marketing Manager", "CMO"],
            "HR": ["HR Coordinator", "HR BP", "Recruiter", "HR Director"],
            "Finance": ["Analyst", "Controller", "Finance Manager", "CFO"],
            "Operations": ["Ops Associate", "Ops Manager", "Director of Ops", "COO"]
        }

    def generate_employees(self) -> pd.DataFrame:
        employees = []
        # CEO
        ceo_id = self.fake.uuid4()
        employees.append({
            "employee_id": ceo_id,
            "name": self.fake.name(),
            "department": "Executive",
            "role": "CEO",
            "manager_id": None,
            "tenure_years": round(random.uniform(2, 10), 1),
            "performance_score": round(random.uniform(3.5, 5.0), 1)
        })
        
        # Managers (Level 1)
        dept_heads = {}
        for dept in self.departments:
            head_id = self.fake.uuid4()
            dept_heads[dept] = head_id
            employees.append({
                "employee_id": head_id,
                "name": self.fake.name(),
                "department": dept,
                "role": f"Head of {dept}",
                "manager_id": ceo_id,
                "tenure_years": round(random.uniform(2, 8), 1),
                "performance_score": round(random.uniform(3.0, 5.0), 1)
            })
            
        # Employees (Level 2+)
        remaining_count = self.org_size - 1 - len(self.departments)
        
        for _ in range(remaining_count):
            dept = random.choice(self.departments)
            role = random.choice(self.roles[dept])
            manager_id = dept_heads[dept] # Simplified: all report to dept head for now, can be deeper
            
            # Adjust tenure/performance based on friction/complexity
            base_tenure = random.uniform(0.5, 5)
            if self.friction == FrictionIntensity.HIGH:
                base_tenure *= 0.7 # Higher turnover
            
            employees.append({
                "employee_id": self.fake.uuid4(),
                "name": self.fake.name(),
                "department": dept,
                "role": role,
                "manager_id": manager_id,
                "tenure_years": round(base_tenure, 1),
                "performance_score": round(np.random.normal(3.5, 0.8), 1) # Normal dist centered at 3.5
            })
            
        df = pd.DataFrame(employees)
        # Clip performance to 1-5
        df['performance_score'] = df['performance_score'].clip(1.0, 5.0)
        return df

    def generate_org_chart(self, employees_df: pd.DataFrame) -> Dict:
        # Build tree structure
        def build_tree(manager_id):
            reports = employees_df[employees_df['manager_id'] == manager_id]
            if reports.empty:
                return []
            children = []
            for _, row in reports.iterrows():
                node = {
                    "id": row['employee_id'],
                    "name": row['name'],
                    "role": row['role'],
                    "department": row['department'],
                    "children": build_tree(row['employee_id'])
                }
                children.append(node)
            return children

        ceo = employees_df[employees_df['role'] == "CEO"].iloc[0]
        org_chart = {
            "id": ceo['employee_id'],
            "name": ceo['name'],
            "role": "CEO",
            "department": "Executive",
            "children": build_tree(ceo['employee_id'])
        }
        return org_chart

    def generate_sentiment_scores(self, employees_df: pd.DataFrame) -> pd.DataFrame:
        data = []
        for _, row in employees_df.iterrows():
            # Base sentiment
            base_sentiment = 7.0
            if self.friction == FrictionIntensity.HIGH:
                base_sentiment -= 2.0
            elif self.friction == FrictionIntensity.MODERATE:
                base_sentiment -= 1.0
                
            # Random noise
            sentiment = np.random.normal(base_sentiment, 1.5)
            stress = np.random.normal(10 - base_sentiment, 1.5) # Inverse to sentiment
            engagement = np.random.normal(base_sentiment, 1.0)
            trust = np.random.normal(base_sentiment, 1.2)
            
            data.append({
                "employee_id": row['employee_id'],
                "sentiment_score": round(np.clip(sentiment, 1, 10), 1),
                "stress_level": round(np.clip(stress, 1, 10), 1),
                "engagement_score": round(np.clip(engagement, 1, 10), 1),
                "trust_in_leadership": round(np.clip(trust, 1, 10), 1)
            })
        return pd.DataFrame(data)

    def generate_skills_matrix(self, employees_df: pd.DataFrame) -> pd.DataFrame:
        data = []
        for _, row in employees_df.iterrows():
            data.append({
                "employee_id": row['employee_id'],
                "technical_skill": round(random.uniform(1, 5), 1),
                "communication_skill": round(random.uniform(1, 5), 1),
                "adaptability_skill": round(random.uniform(1, 5), 1),
                "leadership_skill": round(random.uniform(1, 5), 1)
            })
        return pd.DataFrame(data)

    def generate_training_logs(self, employees_df: pd.DataFrame) -> pd.DataFrame:
        data = []
        for _, row in employees_df.iterrows():
            hours = 0
            if self.complexity == ComplexityLevel.HIGH:
                hours = random.randint(0, 20) # Less time for training? Or more needed? Let's say less due to busyness
            else:
                hours = random.randint(5, 40)
                
            data.append({
                "employee_id": row['employee_id'],
                "training_hours_last_6_months": hours,
                "completed_programs": random.randint(0, 5)
            })
        return pd.DataFrame(data)

    def generate_adoption_metrics(self, employees_df: pd.DataFrame) -> pd.DataFrame:
        data = []
        for _, row in employees_df.iterrows():
            readiness = random.uniform(0, 1)
            if self.friction == FrictionIntensity.HIGH:
                readiness *= 0.6
                
            data.append({
                "employee_id": row['employee_id'],
                "tool_usage_score": round(random.uniform(0, 100), 1),
                "readiness_score": round(readiness, 2),
                "change_adoption_probability": round(readiness * random.uniform(0.8, 1.2), 2) # correlated
            })
        return pd.DataFrame(data)

    def generate_financial_kpis(self) -> pd.DataFrame:
        data = []
        for dept in self.departments:
            baseline = 100000 # Revenue/Value per FTE
            if self.complexity == ComplexityLevel.HIGH:
                baseline *= 1.2 # Higher value but harder
                
            data.append({
                "department": dept,
                "baseline_productivity": baseline,
                "projected_productivity_after_change": baseline * random.uniform(0.9, 1.3),
                "cost_per_fte": random.randint(60000, 150000)
            })
        return pd.DataFrame(data)

    def generate_resistance_profiles(self, employees_df: pd.DataFrame) -> pd.DataFrame:
        data = []
        resistance_types = ["Passive", "Active", "Verbal", "None"]
        weights = [0.3, 0.1, 0.2, 0.4]
        if self.friction == FrictionIntensity.HIGH:
            weights = [0.2, 0.3, 0.3, 0.2] # More resistance
            
        for _, row in employees_df.iterrows():
            r_type = random.choices(resistance_types, weights=weights)[0]
            intensity = 0
            if r_type != "None":
                intensity = random.randint(1, 10)
                
            data.append({
                "employee_id": row['employee_id'],
                "resistance_type": r_type,
                "resistance_intensity": intensity
            })
        return pd.DataFrame(data)

    def generate_all(self) -> Dict[str, Any]:
        employees_df = self.generate_employees()
        return {
            "employees": employees_df,
            "org_chart": self.generate_org_chart(employees_df),
            "sentiment": self.generate_sentiment_scores(employees_df),
            "skills": self.generate_skills_matrix(employees_df),
            "training": self.generate_training_logs(employees_df),
            "adoption": self.generate_adoption_metrics(employees_df),
            "financial": self.generate_financial_kpis(),
            "resistance": self.generate_resistance_profiles(employees_df)
        }

if __name__ == "__main__":
    # Test run
    gen = SyntheticDataGenerator(org_size=50)
    data = gen.generate_all()
    print("Employees generated:", len(data['employees']))
    print("Org chart keys:", data['org_chart'].keys())
