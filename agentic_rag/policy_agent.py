# policy_agent.py
# policy_agent.py
class PolicyAgent:
    def __init__(self, retriever):
        self.retriever = retriever

    def handle_policy_query(self, query, context):
        docs = self.retriever.retrieve(query)
        return f"[Policy Agent] Based on policy database:\n{docs}"
