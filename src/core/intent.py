from src.ports import LLMPort, SearchCriteria

class IntentService:
    def __init__(self, llm: LLMPort):
        self.llm = llm

    def analyze_intent(self, user_query: str) -> SearchCriteria:
        """
        Analyzes the user query to extract search criteria.
        """
        prompt = f"""
        Analyze the following user query and extract purchase intent.
        Return structured JSON with keys: 'query' (refined search term), 'min_price' (int, optional), 'max_price' (int, optional), 'category' (string, optional).
        
        User Query: "{user_query}"
        """
        
        schema = {
            "query": "Refined search keywords for an e-commerce site",
            "min_price": "Minimum price in KRW (integer)",
            "max_price": "Maximum price in KRW (integer)",
            "category": "Product category"
        }

        result = self.llm.generate_structured_json(prompt, schema)
        
        return SearchCriteria(
            query=result.get("query", user_query),
            min_price=result.get("min_price"),
            max_price=result.get("max_price"),
            category=result.get("category")
        )
