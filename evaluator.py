#!/usr/bin/env python3
import sys
import argparse
import difflib
import json
from typing import List, Dict

def calculate_consistency(responses: List[str]) -> Dict:
    """
    Calculates consistency score (0.0 to 1.0) using SequenceMatcher.
    Score = Average similarity ratio between all pairs.
    """
    if len(responses) < 2:
        return {"score": 1.0, "reason": "Single response, perfectly consistent."}
    
    total_similarity = 0.0
    pairs = 0
    
    for i in range(len(responses)):
        for j in range(i + 1, len(responses)):
            ratio = difflib.SequenceMatcher(None, responses[i], responses[j]).ratio()
            total_similarity += ratio
            pairs += 1
            
    avg_similarity = total_similarity / pairs if pairs > 0 else 0.0
    return {"score": round(avg_similarity, 4)}

def main():
    parser = argparse.ArgumentParser(description="Agent Consistency Evaluator")
    parser.add_argument("--responses", type=str, help="JSON file containing a list of strings")
    args = parser.parse_args()

    if not args.responses:
        parser.print_help()
        sys.exit(1)

    try:
        with open(args.responses, 'r') as f:
            data = json.load(f)
            if not isinstance(data, list):
                raise ValueError("JSON must be a list of strings")
            
        result = calculate_consistency(data)
        print(json.dumps(result, indent=2))
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
