import os
import json
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.dialects.postgresql import JSONB
from datetime import datetime
from qdrant_client import QdrantClient
from qdrant_client.http import models

# --- Postgres Setup ---
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./local_runs.db") # Fallback to sqlite for local dev without docker
Base = declarative_base()

class RunRecord(Base):
    __tablename__ = 'runs'
    
    id = Column(Integer, primary_key=True)
    run_id = Column(String, unique=True, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    org_size = Column(Integer)
    complexity = Column(String)
    friction = Column(String)
    structural_score = Column(Float)
    cultural_score = Column(Float)
    executive_brief = Column(Text)
    full_state = Column(Text) # Storing as JSON string for SQLite compatibility, JSONB for Postgres

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)

def save_run(run_id: str, config: dict, state: dict):
    db = SessionLocal()
    try:
        # Extract scores if available
        structural_score = state.get('structural_report', {}).get('structural_friction_score') if state.get('structural_report') else None
        cultural_score = state.get('cultural_report', {}).get('culture_friction_score') if state.get('cultural_report') else None
        brief = state.get('executive_brief', {}).get('summary') if state.get('executive_brief') else None
        
        record = RunRecord(
            run_id=str(run_id),
            org_size=config.get('org_size'),
            complexity=config.get('complexity'),
            friction=config.get('friction'),
            structural_score=structural_score,
            cultural_score=cultural_score,
            executive_brief=brief,
            full_state=json.dumps(state, default=str)
        )
        db.add(record)
        db.commit()
    except Exception as e:
        print(f"Error saving run to DB: {e}")
    finally:
        db.close()

# --- Vector DB Setup ---
QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
# Only initialize if Qdrant is reachable
try:
    qdrant = QdrantClient(url=QDRANT_URL)
except:
    qdrant = None

def save_vectors(run_id: str, brief_text: str):
    if not qdrant or not brief_text:
        return
        
    try:
        # Ensure collection exists
        collections = qdrant.get_collections()
        if "executive_briefs" not in [c.name for c in collections.collections]:
            qdrant.create_collection(
                collection_name="executive_briefs",
                vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE), # Assuming small embedding
            )
            
        # We need an embedding model here. For prototype, we'll skip actual embedding 
        # or use a dummy vector if no model is loaded.
        # In a real app, use sentence-transformers.
        # vector = model.encode(brief_text)
        vector = [0.1] * 384 # Dummy vector
        
        qdrant.upsert(
            collection_name="executive_briefs",
            points=[
                models.PointStruct(
                    id=hash(run_id), # Simple hash for ID
                    vector=vector,
                    payload={"run_id": run_id, "text": brief_text}
                )
            ]
        )
    except Exception as e:
        print(f"Error saving to Vector DB: {e}")
