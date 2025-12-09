import os
import sys
from src.adapters.gemini_adapter import GeminiAdapter
from src.adapters.site_11st_adapter import Site11stAdapter
from src.adapters.profile_adapter import MockProfileAdapter
from src.core.orchestrator import CommerceAgent

def main():
    # 1. Setup Environment
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("[Error] GEMINI_API_KEY environment variable is not set.")
        print("Please set it: set GEMINI_API_KEY=your_key")
        
        # Fallback for testing optionally, or just return
        # api_key = "..." 
        return

    print("[System] Initializing Commerce Agent...")

    # 2. Initialize Adapters
    try:
        llm_adapter = GeminiAdapter(api_key=api_key)
        search_adapter = Site11stAdapter()
        profile_adapter = MockProfileAdapter()
    except Exception as e:
        print(f"[Error] Failed to initialize adapters: {e}")
        return

    # 3. Initialize Agent
    agent = CommerceAgent(llm_adapter, search_adapter, profile_adapter)
    
    user_id = "user_123" # Mock User ID

    print(f"[System] Agent Ready. Logged in as {user_id}.")
    print("Type 'exit' to quit.\n")

    # 4. Run Loop
    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit"]:
                break
            
            if not user_input.strip():
                continue

            response = agent.process_request(user_id, user_input)
            print(f"\nAgent:\n{response}\n")
            print("-" * 50)
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"[Error] Processing failed: {e}")

if __name__ == "__main__":
    main()
