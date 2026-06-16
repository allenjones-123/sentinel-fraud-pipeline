import sys
import os

# This forces Python to look at the absolute root path of your project
root_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
if not os.path.exists(os.path.join(root_path, 'scripts')):
    # Fallback in case it's in the root tests folder instead of the dbt nested tests folder
    root_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

sys.path.append(root_path)

from scripts.lambda_function import evaluate_heuristics

def test_standard_transaction_logic():
    """Asserts that regular safe transactions return zero fraud risk metrics."""
    mock_tx = {
        "amount": 150.50,
        "merchant_category": "food"
    }
    assessment = evaluate_heuristics(mock_tx)
    assert assessment["is_flagged"] is False
    assert assessment["risk_score"] == 0

def test_extreme_amount_heuristic_flagging():
    """Asserts that massive transaction values spike the security rules engine."""
    mock_high_value_tx = {
        "amount": 15000.00,
        "merchant_category": "electronics"
    }
    assessment = evaluate_heuristics(mock_high_value_tx)
    assert assessment["is_flagged"] is True
    assert assessment["risk_score"] >= 50
    assert "AMOUNT_EXCEEDS_THRESHOLD" in assessment["heuristic_flags"]