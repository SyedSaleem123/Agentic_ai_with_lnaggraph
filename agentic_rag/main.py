# main.py
from orchestrator_agent import OrchestratorAgent
from temporary_retriever import TemporaryRetriever
from memory_manager import MemoryManager
# from langchain.llms import Bedrock
from langchain_groq import ChatGroq

def main():
    llm = ChatGroq(model_id="")
    retriever = TemporaryRetriever()
    memory = MemoryManager(llm)
    orchestrator = OrchestratorAgent(retriever, memory)

    while True:
        user_input = input("\nUser: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        response = orchestrator.handle_query(user_input)
        print(f"Agent: {response}")

if __name__ == "__main__":
    main()
