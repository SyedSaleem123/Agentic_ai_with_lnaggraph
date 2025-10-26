# orchestrator_agent.py
# orchestrator_agent.py
from reasoning_agent import ReasoningAgent
from policy_agent import PolicyAgent
from claims_agent import ClaimsAgent
from fallback_agent import FallbackAgent

class OrchestratorAgent:
    def __init__(self, retriever, memory_manager):
        self.retriever = retriever
        self.memory = memory_manager
        self.policy_agent = PolicyAgent(retriever)
        self.claims_agent = ClaimsAgent(retriever)
        self.reasoning_agent = ReasoningAgent(retriever)
        self.fallback_agent = FallbackAgent()

    def classify_intent(self, query):
        q = query.lower()
        if "policy" in q or "eligibility" in q:
            return "policy"
        elif "claim" in q or "reimbursement" in q:
            return "claims"
        elif "why" in q or "how" in q:
            return "reasoning"
        else:
            return "fallback"

    def handle_query(self, query):
        intent = self.classify_intent(query)
        context = self.memory.get_combined_context()

        if intent == "policy":
            response = self.policy_agent.handle_policy_query(query, context)
        elif intent == "claims":
            response = self.claims_agent.handle_claim_query(query, context)
        elif intent == "reasoning":
            response = self.reasoning_agent.handle_reasoning_query(query, context)
        else:
            response = self.fallback_agent.handle_fallback(query)

        self.memory.update_memory(query, response)
        return response
