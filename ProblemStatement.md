# Problem Statement: Best-Fit Car Finder

## 👤 User & Pain Point

* **User:** Prospective car buyers in Pakistan who are overwhelmed by the vast number of car models, price fluctuations, and confusing specifications available across multiple local dealerships and online platforms.
* **Pain Point:** Users struggle to efficiently narrow down choices based on a combination of complex criteria (budget, fuel type, usage, condition) and need personalized, expert advice to gain confidence in their purchase decision.

## 💡 Why It Matters

The car buying process is a significant financial and emotional investment. A tool that rapidly filters options and provides AI-driven advice based on the user's specific lifestyle (e.g., city commute vs. off-roading) significantly reduces search fatigue, saves time, and prevents costly mismatches, leading to higher user satisfaction and conversion for dealers.

## ✅ MVP Goal

To build a **Minimum Viable Product (MVP)** that authenticates users, allows them to filter a fixed catalog of cars based on **Budget, Fuel Type, Condition, and Usage**, and provides a **match score** for filtered results, complemented by a simple **AI Chat Expert** for general advice.

## 🎯 Scope & Out-of-Scope

| Category | In-Scope (MVP) | Out-of-Scope (Future) |
| :--- | :--- | :--- |
| **Data** | Static, hardcoded JSON/Python car catalog. | Real-time pricing, dealer inventory API integration. |
| **Features** | User Authentication (Login/Register). Filtering (Budget, Fuel, Condition, Usage). Match Score calculation. Simulated AI advice (rule-based recommendation). | Map integration (dealer location). Test drive booking. Detailed vehicle history reports (VIN). |
| **UI/UX** | Simple, responsive Streamlit UI. | Complex UI/Design framework (e.g., React), advanced visualization dashboards. |
| **AI** | Simple, prompt-keyword-based AI simulation. | True Generative AI integration (Gemini API key setup and complex chain logic). |

## 🤝 Assumptions

1.  The user's primary decision drivers are adequately covered by the four main filters (Budget, Fuel, Condition, Usage).
2.  The static car catalog is sufficient for demonstrating the core filtering and matching logic.
3.  The **PKR** (Pakistani Rupee) is the standard currency for all transactions and displays.
4.  The simulated AI response is sufficient to demonstrate the value proposition of expert advice.

---