2. UseCases.md + Short Design

#### 🚗 Use Cases

| # | Use Case Name | Actor | Trigger | Preconditions |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Filter Cars by Criteria** | Authenticated User | User adjusts any filter (Budget, Fuel, Condition, or Usage). | User is logged in and the Car Catalog is loaded. |
| 2 | **Receive AI Recommendation** | Authenticated User | User types a general question into the AI Expert chat input. | User is logged in and the `GEMINI_API_KEY` simulation is active. |
| 3 | **View Full Vehicle Details** | Any User (Post-Auth) | User clicks the "View Details" expander under a car listing. | Filtered results are displayed on the main page. |

---

| # | Main Flow | Alternate Flow |
| :--- | :--- | :--- |
| **1** | 1. System caches user preferences. 2. System iterates through the `CAR_CATALOG`. 3. Cars failing **Budget, Fuel, or Condition** hard filters are eliminated. 4. Remaining cars are **scored** based on their **tags** matching the **Usage** filter (e.g., 'Family Trip' matches 'SUV', 'Space'). 5. Results are sorted by **Match Score (%)** and displayed. | **A1. No Matches:** If the filtered list is empty, display an error message and prompt the user to adjust filters. |
| **2** | 1. System captures the user prompt (e.g., "Best off-roader"). 2. System identifies key tags/intent from the prompt (e.g., ['Off-road', 'Rugged']). 3. System searches the **full** `CAR_CATALOG` (ignoring sidebar filters). 4. Top 3 cars matching the prompt tags are identified and returned as a personalized AI response. | **A2. Vague Prompt:** If no clear tags are identified, the system defaults to recommending the top 3 most reliable/versatile cars. |
| **3** | 1. User clicks the expander. 2. System expands the section below the listing card. 3. Detailed specifications (Make, Year, Fuel, Primary Tags) and a contact number are displayed. | **A3. No Contact Info:** If the contact number is missing (not applicable in this static data), display a placeholder message. |

---

#### 📐 Simple High-Level Design / Data Flow



1.  **Client (Browser/Streamlit UI):** User interacts with **Filters** and **Chat Input**.
2.  **App Server (Python/Streamlit):**
    * **Authentication Module:** Loads `users.json` for validation.
    * **Filtering Module:** Takes user preferences (Session State) $\rightarrow$ Filters `CAR\_CATALOG` $\rightarrow$ Calculates Match Score.
    * **AI Simulation Module:** Takes User Prompt $\rightarrow$ Searches `CAR\_CATALOG` (full list) $\rightarrow$ Returns Text Recommendation.
3.  **Data Storage:**
    * `CAR\_CATALOG` (Hardcoded List/JSON)
    * `users.json` (for login credentials)
    * `st.session_state` (for user login status and chat history)