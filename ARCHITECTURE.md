# Product Requirements Document: Commerce Agent

## 1. Introduction
The Commerce Agent is an intelligent system designed to interpret user purchase intent, retrieve relevant products from connected partners, and present personalized recommendations. The system is built for high extensibility, allowing seamless integration of new partner data sources via standard APIs or the Model Context Protocol (MCP).

## 2. Goals
*   **Intent Understanding**: Accurately parse user queries to identify product category, price range, and attributes.
*   **Unified Search**: Aggregate product results from multiple disparate partner sources.
*   **Personalization**: Leverage user profile data to rank and filter products based on individual preferences.
*   **Extensibility**: Support plug-and-play integration for new vendors using a hexagonal architecture.

## 3. User Stories
*   **Purchase Intent**: "As a user, I want to say 'I need a laptop for gaming under $2000' and see relevant products."
*   **Personalization**: "As a system, I want to access the user's secure profile to know they prefer 'lightweight' devices."
*   **Partner Integration**: "As a developer, I want to add a new product supplier by implementing a simple adapter (API or MCP) without changing the core logic."

## 4. Architecture Standards
We follow **Hexagonal Architecture (Ports & Adapters)**. This decouples the core business logic from external concerns like databases, APIs, or UIs.

*   **Core (Domain Layer)**: Contains business rules for Intent Parsing, Matching, and Ranking.
*   **Ports (Interfaces)**: Define how the Core interacts with the outside world (e.g., `ProductPort`, `UserPort`).
*   **Adapters (Infrastructure Layer)**: Implement the Ports (e.g., `RestApiProductAdapter`, `McpProductAdapter`).

### 4.1 Key Components
1.  **Intent Analyzer**: NLP module to extract semantic meaning from user input.
2.  **Product Aggregator**: Orchestrates calls to multiple product adapters and merges results.
3.  **Personalization Engine**: Re-ranks aggregated results based on user profile vectors.
4.  **Adapters**:
    *   **API Adapter**: Connects to standard REST/GraphQL endpoints.
    *   **MCP Adapter**: Connects to AI-native sources using Model Context Protocol.

## 5. System Diagrams

### 5.1 Component Design (Hexagonal)

```mermaid
graph TB
    subgraph ExternalActors [External Actors]
        User[User / Client App]
    end

    subgraph DrivingAdapters [Driving Adapters]
        APIController[API Controller]
    end

    subgraph CoreDomain [Core Domain]
        IntentService[Intent Service]
        Orchestrator[Search Orchestrator]
        RankingEngine[Ranking Engine]
    end

    subgraph DrivenPorts [Driven Ports]
        IProductPort((Product Port))
        IProfilePort((Profile Port))
    end

    subgraph DrivenAdapters [Driven Adapters]
        RestAdapter[REST Partner Adapter]
        McpAdapter[MCP Partner Adapter]
        ProfileAdapter[Secure Profile Client]
    end

    subgraph ExternalSystems [External Systems]
        PartnerA[Partner API - REST]
        PartnerB[Partner System - MCP]
        ProfileDB[Secure Profile Server]
    end

    User --> APIController
    APIController --> IntentService
    IntentService --> Orchestrator
    Orchestrator --> IProductPort
    Orchestrator --> IProfilePort
    Orchestrator --> RankingEngine

    IProductPort -.-> RestAdapter
    IProductPort -.-> McpAdapter
    IProfilePort -.-> ProfileAdapter

    RestAdapter --> PartnerA
    McpAdapter --> PartnerB
    ProfileAdapter --> ProfileDB
```

### 5.2 Data Flow

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent Core
    participant P as Product Port
    participant S as Secure Profile
    participant R as Ranking Engine

    U->>A: "Find me a hiking backpack"
    activate A
    A->>A: Parse Intent (Category: Backpack, Activity: Hiking)
    
    par Parallel Search
        A->>P: Search(query="hiking backpack")
        P-->>A: [Product A, Product B] (from REST)
        P-->>A: [Product C] (from MCP)
    and Profile Fetch
        A->>S: GetUserProfile(userId)
        S-->>A: {preference: "Lightweight", brand_affinity: ["Osprey"]}
    end

    A->>R: Rank([Products], UserProfile)
    activate R
    R->>R: Boost items matching "Lightweight"
    R-->>A: [Product C (Top), Product A, Product B]
    deactivate R

    A->>U: Show Personalized List
    deactivate A
```

## 6. Interface Specifications

### 6.1 Product Port Definition
```typescript
interface Product {
  id: string;
  name: string;
  price: number;
  attributes: Record<string, any>;
}

interface ProductSearchCriteria {
  query: string;
  minPrice?: number;
  maxPrice?: number;
  category?: string;
}

interface IProductPort {
  searchProducts(criteria: ProductSearchCriteria): Promise<Product[]>;
}
```

### 6.2 Profile Port Definition
```typescript
interface UserProfile {
  id: string;
  preferences: string[];
  history: string[];
}

interface IProfilePort {
  getUserProfile(userId: string): Promise<UserProfile>;
}
```
