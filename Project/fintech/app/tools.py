import json
import uuid
from datetime import datetime,date
from langchain_core.tools import tool

DB_PATH = 'db.json'

# load the data
with open(DB_PATH,"r") as f:
    db = json.load(f)

@tool
def get_loan_status(loan_id:str) -> dict:
     """Fetches current loan status from Bajaj Finance database.

    Returns EMI amount, remaining tenure, outstanding balance,
    and next due date for the given loan account.

    Use this when the customer asks about their loan details,
    EMI, balance, or tenure.

    Args:
        loan_id: The loan account number (e.g., 'BFL2024001')
    """
     loan_id = loan_id.strip().upper()

     if loan_id not in db["loans"]:
        return {"error": f"Loan {loan_id} not found in our system. Please check the loan account number."}
     
     loan = db["loans"][loan_id]
     
     return {
        "loan_id":           loan_id,
        "customer_name":     loan["customer_name"],
        "loan_type":         loan["loan_type"],
        "emi_amount":        loan["emi"],
        "remaining_months":  loan["remaining_months"],
        "outstanding_balance": loan["outstanding_balance"],
        "next_due_date":     loan["next_due_date"],
        "interest_rate":     loan["interest_rate"],
        "total_tenure":      loan["tenure_months"],
    }
     



     
    