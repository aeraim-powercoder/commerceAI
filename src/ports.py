from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from dataclasses import dataclass

@dataclass
class Product:
    id: str
    name: str
    price: int
    url: str
    image_url: str
    source_partner: str
    attributes: Dict[str, Any]

@dataclass
class UserProfile:
    user_id: str
    name: str
    preferences: Dict[str, Any] # e.g. {"preferred_brands": ["Samsung"], "price_sensitivity": "low"}

@dataclass
class SearchCriteria:
    query: str
    min_price: Optional[int] = None
    max_price: Optional[int] = None
    category: Optional[str] = None

class ProductSearchPort(ABC):
    @abstractmethod
    def search(self, criteria: SearchCriteria) -> List[Product]:
        """Search for products based on the given criteria."""
        pass

class UserProfilePort(ABC):
    @abstractmethod
    def get_profile(self, user_id: str) -> UserProfile:
        """Retrieve a user's profile."""
        pass

class LLMPort(ABC):
    @abstractmethod
    def generate_text(self, prompt: str) -> str:
        """Generate text from an LLM."""
        pass

    @abstractmethod
    def generate_structured_json(self, prompt: str, schema: Dict[str, Any]) -> Dict[str, Any]:
        """Generate structured JSON output from an LLM."""
        pass
