import json
import logging

# Configure production-style logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

def evaluate_heuristics(transaction):
    """
    Applies immediate, edge-level heuristic rules to catch blatant fraud.
    Returns a dictionary of risk flags.
    """
    flags = []
    risk_score = 0
    
    # Rule 1: High-Amount Threshold Check
    if transaction.get("amount", 0) > 10000:
        flags.append("AMOUNT_EXCEEDS_THRESHOLD")
        risk_score += 50
        
    # Rule 2: High-Risk Merchant Category Monitoring
    if transaction.get("merchant_category") in ["electronics", "luxury_goods"]:
        risk_score += 15

    return {
        "is_flagged": len(flags) > 0 or risk_score >= 50,
        "risk_score": risk_score,
        "heuristic_flags": flags
    }

def lambda_handler(event, context):
    """
    Main AWS Lambda entry point. Processes incoming batches of raw transaction data.
    """
    logger.info("Lambda event received. Initializing log stream parsing...")
    
    # Extract records from our incoming event payload
    records = event.get("Records", [])
    processed_records = []
    malformed_count = 0
    
    for record in records:
        # Step 1: Defensive Programming - Validate essential data contract boundaries
        if not record.get("transaction_id") or not record.get("user_id"):
            malformed_count += 1
            continue  # Drop corrupt logs without crashing the system
            
        # Step 2: Compute edge-level analytics & risk scoring
        risk_assessment = evaluate_heuristics(record)
        
        # Step 3: Enrich data payload
        enriched_record = {
            **record,
            "ingested_at": "2026-06-16T22:50:00Z", # Current timestamp
            "risk_score": risk_assessment["risk_score"],
            "is_flagged": int(risk_assessment["is_flagged"]),
            "heuristic_flags": ",".join(risk_assessment["heuristic_flags"])
        }
        processed_records.append(enriched_record)
        
    logger.info(f"Processing complete. Valid: {len(processed_records)}, Malformed dropped: {malformed_count}")
    
    return {
        "statusCode": 200,
        "body": processed_records
    }