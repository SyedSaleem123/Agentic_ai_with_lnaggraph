# reasoning_agent.py
class ReasoningAgent:
    def __init__(self, retriever):
        from policy_agent import PolicyAgent
        from claims_agent import ClaimsAgent
        self.policy_agent = PolicyAgent(retriever)
        self.claims_agent = ClaimsAgent(retriever)

    def handle_reasoning_query(self, query, context):
        # Step 1: Identify sub-problems
        policy_resp = self.policy_agent.handle_policy_query(query, context)
        claim_resp = self.claims_agent.handle_claim_query(query, context)
        # Step 2: Combine answers
        return (f"[Reasoning Agent] Combined reasoning:\n"
                f"- Policy Context: {policy_resp}\n"
                f"- Claims Context: {claim_resp}\n"
                f"→ Final Interpretation: The claim denial might be due to eligibility rules.")
