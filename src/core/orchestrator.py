import json
from typing import List
from src.ports import LLMPort, ProductSearchPort, UserProfilePort, Product
from src.core.intent import IntentService

class CommerceAgent:
    def __init__(self, 
                 llm: LLMPort, 
                 search_port: ProductSearchPort, 
                 profile_port: UserProfilePort):
        self.llm = llm
        self.search_port = search_port
        self.profile_port = profile_port
        self.intent_service = IntentService(llm)

    def process_request(self, user_id: str, user_query: str) -> str:
        # 1. Analyze Intent
        print(f"[Agent] Analyzing intent for: '{user_query}'...")
        criteria = self.intent_service.analyze_intent(user_query)
        print(f"[Agent] Extracted Criteria: {criteria}")

        # 2. Fetch User Profile
        print(f"[Agent] Fetching profile for user: {user_id}...")
        profile = self.profile_port.get_profile(user_id)
        print(f"[Agent] User Preferences: {profile.preferences}")

        # 3. Search Products
        print(f"[Agent] Searching info for: {criteria.query} on 11st...")
        products = self.search_port.search(criteria)
        print(f"[Agent] Found {len(products)} raw results.")

        if not products:
            return "Sorry, I couldn't find any products matching your criteria."

        # 4. Rank & Personalize (using LLM)
        print(f"[Agent] Ranking and personalizing results...")
        ranked_products = self._rank_products(products, profile, user_query)

        # 5. Format Output
        return self._format_response(ranked_products, profile)

    def _rank_products(self, products: List[Product], profile, original_query: str) -> List[Product]:
        # Simple LLM-based ranking/filtering
        # We define a prompt to ask LLM to select top 3 best matches
        product_summaries = [f"{p.id}: {p.name} ({p.price} KRW)" for p in products]
        
        prompt = f"""
        You are a shopping assistant. 
        User Query: "{original_query}"
        User Profile: {profile.preferences}
        
        Candidate Products:
        {json.dumps(product_summaries, ensure_ascii=False)}
        
        Select the top 3 products that best match the user's need and profile.
        Return the list of IDs (URLs) of the best matches in JSON format: ["url1", "url2", ...].
        """
        
        try:
            # import json # Removing redundant import that causes shadowing
            result = self.llm.generate_structured_json(prompt, {"selected_ids": ["string"]})
            selected_ids = result.get("selected_ids", [])
            
            # Filter and order based on selection
            ranked = [p for p in products if p.id in selected_ids]
            # Fallback if LLM fails to pick or picks none: return top 3 original
            return ranked if ranked else products[:3]
        except Exception as e:
            print(f"Ranking failed: {e}")
            return products[:3]

    def _format_response(self, products: List[Product], profile) -> str:
        response = f"Based on your preferences ({', '.join(profile.preferences.get('preferred_brands', []))}), here are the best matches:\n\n"
        for p in products:
            response += f"- **{p.name}**\n  Price: {p.price:,} KRW\n  [Link]({p.url})\n\n"
        return response
