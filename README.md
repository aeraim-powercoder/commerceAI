# AI Commerce Agent 🤖🛒

An intelligent shopping assistant that helps users find products based on their intent and profile. It leverages **Google Gemini LLM** for natural language understanding and ranking, and integrates with **11st.co.kr** for product search.

This project implements a **Hexagonal Architecture** (Ports and Adapters) to ensure modularity and easy component swapping.

## 🌟 Features

*   **Intent Analysis**: Understands user queries (e.g., "Find cheap Nike shoes") to extract search criteria.
*   **Product Search**: Scrapes real-time product data from 11st.co.kr (Mobile Web).
*   **LLM-Powered Ranking**: Re-ranks search results based on user profile preferences using Gemini.
*   **Fallback Mechanism**: Gracefully handles LLM quota errors or scraping blocks.

## 🛠️ Architecture

See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed design documents and diagrams.

The codebase follows the Hexagonal Architecture:
*   **`src/core/`**: Domain logic (Orchestrator, Intent Service).
*   **`src/ports.py`**: Interfaces defining how the core interacts with the outside world.
*   **`src/adapters/`**: Concrete implementations of ports (Gemini LLM, 11st Scraper, Mock Profile).

## 🚀 Getting Started

### Prerequisites
*   Python 3.8+
*   A Google Gemini API Key

### Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/aeraim-powercoder/commerceAI.git
    cd commerceAI
    ```

2.  Install dependencies:
    ```bash
    pip install google-generativeai requests beautifulsoup4
    ```

3.  Set your API Key:
    ```bash
    # Windows (PowerShell)
    $env:GEMINI_API_KEY="your_api_key_here"
    
    # Mac/Linux
    export GEMINI_API_KEY="your_api_key_here"
    ```

### Usage

Run the agent:
```bash
python main.py
```

Try asking:
> "나이키 신발 찾아줘" (Find me Nike shoes)
> "게이밍 마우스 추천해줘" (Recommend a gaming mouse)

## 📂 Project Structure

```
commerce_agent/
├── main.py                 # Entry point (CLI)
├── ARCHITECTURE.md         # Detailed system design
├── src/
│   ├── core/               # Business Logic
│   │   ├── orchestrator.py # Main workflow controller
│   │   └── intent.py       # User intent analysis
│   ├── adapters/           # External Integrations
│   │   ├── gemini_adapter.py   # Google Gemini API wrapper
│   │   ├── site_11st_adapter.py# 11st.co.kr Scraper
│   │   └── profile_adapter.py  # Mock user profile
│   └── ports.py            # Interface Definitions
```

## ⚠️ Note
*   This is a prototype. The 11st scraper relies on internal APIs which may change.
*   "Gemini-2.0-flash-exp" is used by default.
