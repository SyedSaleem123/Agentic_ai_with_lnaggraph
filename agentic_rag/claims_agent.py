# claims_agent.py
# claims_agent.py
class ClaimsAgent:
    def __init__(self, retriever):
        self.retriever = retriever

    def handle_claim_query(self, query, context):
        docs = self.retriever.retrieve(query)
        if "status" in query.lower():
            return "[Claims Agent] Your claim is currently under review."
        elif "calculate" in query.lower():
            return "[Claims Agent] Estimated reimbursement = $1200."
        else:
            return f"[Claims Agent] Retrieved info: {docs}"
