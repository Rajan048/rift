import json
import os
from typing import Dict, Any

def save_results(data: Dict[str, Any], output_dir: str = "backend/results", filename: str = "results.json"):
    """Saves the analysis results to a JSON file."""
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, filename)
    
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    
    print(f"Results saved to {file_path}")
