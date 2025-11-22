import logging
import json
import time
from datetime import datetime
from typing import Any, Dict

# Configure root logger
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s',
    handlers=[
        logging.FileHandler("agent_traces.jsonl"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("org_analyzer")

def log_agent_execution(
    agent_name: str,
    run_id: str,
    start_time: float,
    inputs: Dict[str, Any],
    outputs: Dict[str, Any],
    model_name: str = "phi-3",
    status: str = "success",
    error: str = None
):
    end_time = time.time()
    duration_ms = (end_time - start_time) * 1000
    
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "run_id": str(run_id),
        "agent": agent_name,
        "duration_ms": round(duration_ms, 2),
        "status": status,
        "model": model_name,
        # In a real scenario, we'd extract token counts from LLM response metadata
        "prompt_tokens": len(str(inputs)) // 4, # Rough estimate
        "completion_tokens": len(str(outputs)) // 4, # Rough estimate
        "error": error
    }
    
    logger.info(json.dumps(log_entry))
