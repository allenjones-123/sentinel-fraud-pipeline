import json
import os
from lambda_function import lambda_handler

def export_full_dataset():
    print("📦 Processing full dataset through Lambda engine...")
    
    raw_path = os.path.join("scripts", "raw_transaction_logs.json")
    output_path = os.path.join("scripts", "enriched_transaction_logs.json")
    
    with open(raw_path, "r") as f:
        full_data = json.load(f)
        
    # Pass all 5000+ entries directly to our lambda function logic
    mock_event = {"Records": full_data}
    response = lambda_handler(mock_event, context=None)
    
    # Save the output to a file that our database can ingest
    with open(output_path, "w") as f:
        json.dump(response["body"], f, indent=4)
        
    print(f"🚀 Full dataset successfully enriched and saved to {output_path}")

if __name__ == "__main__":
    export_full_dataset()