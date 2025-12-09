
import requests
import re
import json
from typing import List
from src.ports import ProductSearchPort, SearchCriteria, Product

class Site11stAdapter(ProductSearchPort):
    def search(self, criteria: SearchCriteria) -> List[Product]:
        """
        Searches 11st.co.kr using the Mobile Web endpoint which embeds data as JSON.
        Falls back to Mock data if scraping fails (due to anti-bot).
        """
        query = criteria.query
        print(f"[Agent] Searching info for: {query} on 11st (Mobile)...")
        
        url = "http://m.11st.co.kr/MW/Search/searchProduct.tmall"
        headers = {
            "User-Agent": "Mozilla/5.0 (Linux; Android 10; SM-G960F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Mobile Safari/537.36"
        }
        params = {
            "decSearchKeyword": query,
            "searchKeyword": query
        }

        raw_items = []

        try:
            response = requests.get(url, headers=headers, params=params, timeout=10)
            if response.status_code == 200:
                # Regex to extract the embedded JSON model
                # window.N11ST.model = {...};
                match = re.search(r'window\.N11ST\.model\s*=\s*(\{.*?\});', response.text, re.DOTALL)
                if match:
                    json_str = match.group(1)
                    data = json.loads(json_str)
                    
                    # Iterate over all groups that contain products
                    # Common groups: 'commonPrd', 'powerLink', 'nrFocus', 'plusItem'
                    for group in data.get('data', []):
                         if 'items' in group:
                             for item in group['items']:
                                 # 11st uses 'title', 'finalPrc', 'imageUrl'
                                 title = item.get('title')
                                 if not title: continue
                                 
                                 raw_items.append({
                                     "name": title,
                                     "price": item.get('finalPrc', 0),
                                     "url": item.get('linkUrl') or item.get('link_url') or "", 
                                     "image": item.get('imageUrl', '')
                                 })
        except Exception as e:
            print(f"[Warning] 11st scraping encountered an error: {e}")

        # Fallback if no results found (robustness for demo)
        if not raw_items:
            print(f"[Warning] No results found (Scraping might be blocked). Using MOCK data for demonstration.")
            raw_items = [
                {"name": f"[Mock] {query} Air Max High", "price": 120000, "url": "http://11st.co.kr/mock/1", "image": ""},
                {"name": f"[Mock] {query} Running Shoes", "price": 89000, "url": "http://11st.co.kr/mock/2", "image": ""},
                {"name": f"[Mock] {query} Casual Sneakers", "price": 55000, "url": "http://11st.co.kr/mock/3", "image": ""}
            ]

        # Convert to Product objects
        products = []
        for item in raw_items:
            # Ensure price is int
            try:
                price_val = str(item['price']).replace(',', '').replace('원', '')
                price = int(price_val)
            except:
                price = 0
                
            products.append(Product(
                id=item['url'], # Use URL as ID
                name=item['name'],
                price=price,
                url=item['url'],
                image_url=item['image'],
                source_partner="11st",
                attributes={}
            ))

        print(f"[Agent] Found {len(products)} items.")
        return products
