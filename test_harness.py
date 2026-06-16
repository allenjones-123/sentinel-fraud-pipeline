import json
import os
from scripts.lambda_function import lambda_handler

def run_local_pipeline():
    print("🤖 Simulating AWS Event-Driven Cloud Trigger...")
    
    raw_log_path = os.path.join("scripts", "raw_transaction_logs.json")
    
    if not os.path.exists(raw_log_path):
        print("❌ Error: Run generate_logs.py first to establish the base dataset.")
        return

    # Load mock transaction data generated from Phase 1
    with open(raw_log_path, "r") as f:
        mock_stream_data = json.load(f)
        
    # Wrap the data inside a structural simulation array mimicking AWS event structures
    # To avoid blasting your screen with 5000 lines, let's process a snapshot batch of 100 entries
    sample_batch = mock_stream_data[:100]
    mock_aws_event = {"Records": sample_batch}
    
    # Execute the Lambda handler function directly
    response = lambda_handler(mock_aws_event, context=None)
    
    # Verify outputs
    processed_data = response["body"]
    print(f"✅ Success! Lambda processed batch output dynamically.")
    print(f"📋 Total Sample Rows Processed: {len(processed_data)}")
    
    # Display an example of an enriched flagged transaction
    flagged_items = [r for r in processed_data if r["is_flagged"] == 1]
    if flagged_items:
        print("\n🔍 Highlighted High-Risk Transaction Entry:")
        print(json.dumps(flagged_items[0], indent=2))
    else:
        print("\nNo high-risk transactions caught in this specific sample window.")

if __name__ == "__main__":
    run_local_pipeline()