# memory_manager.py
# memory_manager.py
from langchain.memory import ConversationBufferMemory, ConversationSummaryMemory

class MemoryManager:
    def __init__(self, llm):
        # Short-term memory → last few exchanges
        self.short_term = ConversationBufferMemory(memory_key="short_term_context")

        # Long-term memory → summaries across sessions
        self.long_term = ConversationSummaryMemory(llm=llm, memory_key="long_term_summary")

    def update_memory(self, user_input, system_response):
        self.short_term.save_context({"input": user_input}, {"output": system_response})
        self.long_term.save_context({"input": user_input}, {"output": system_response})

    def get_combined_context(self):
        return {
            "short": self.short_term.load_memory_variables({}),
            "long": self.long_term.load_memory_variables({})
        }
