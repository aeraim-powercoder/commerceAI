import sys
import os

# Add src to path just in case
sys.path.append(os.getcwd())

try:
    print("Verifying imports...")
    from src.ports import LLMPort, ProductSearchPort, UserProfilePort
    from src.adapters.gemini_adapter import GeminiAdapter
    from src.adapters.site_11st_adapter import Site11stAdapter
    from src.adapters.profile_adapter import MockProfileAdapter
    from src.core.intent import IntentService
    from src.core.orchestrator import CommerceAgent
    print("Imports successful.")

    print("Verifying class instantiation...")
    # Mocking init to check for syntax/structure errors without needing real API key for this check
    # We can't easily check GeminiAdapter without a key, so we skip its full init or catch the error
    try:
        g = GeminiAdapter(api_key="test_key") 
    except Exception as e:
        print(f"GeminiAdapter init check (expected if key invalid): {e}")

    s = Site11stAdapter()
    p = MockProfileAdapter()
    
    # Check implementations
    assert isinstance(s, ProductSearchPort)
    assert isinstance(p, UserProfilePort)
    
    print("Classes instantiate correctly.")
    print("Verification Passed!")

except Exception as e:
    print(f"Verification Failed: {e}")
    sys.exit(1)
