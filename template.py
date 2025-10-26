import os

# Define the folder and files to create
folder = "agentic_rag"
files = [
    "main.py",                        # Entry point
    "orchestrator_agent.py",          # Intent routing logic
    "policy_agent.py",                # RAG-based policy QA
    "claims_agent.py",                # Claims calculation + DB
    "reasoning_agent.py",             # Multi-step reasoning agent
    "fallback_agent.py",              # Fallback / Clarification agent
    "temporary_retriever.py",         # Mock retriever (temporary)
    "memory_manager.py"               # Context + Memory Management (short/long)
]

# Create main folder
os.makedirs(folder, exist_ok=True)

# Create each file in the folder
for fname in files:
    fpath = os.path.join(folder, fname)
    # Only create if not exists
    if not os.path.exists(fpath):
        with open(fpath, "w") as f:
            # Add a minimal comment header to each file
            f.write(f"# {fname}\n")

print("Folder structure and files created successfully.")
