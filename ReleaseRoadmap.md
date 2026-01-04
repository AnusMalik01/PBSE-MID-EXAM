### 7. ReleaseRoadmap.md

```markdown
# Release Roadmap

A plan outlining the evolution of the **Best-Fit Car Finder** product.

## 📅 3-Month Plan (Phase 1: Stabilization and Enhanced Experience)

* **Feature:** Implement **Image Display** (Placeholder images or simple static car image links) for all listings.
* **Feature:** Add a **Car Comparison Tool** (side-by-side comparison of 2 selected cars).
* **Improvement:** **Refine Match Scoring** logic using weighted factors (e.g., Budget factor weight > Fuel Type weight).
* **Integration:** Implement the **real** **Gemini API Key** integration to move beyond rule-based simulation to genuine Generative AI advice.

## 🗓️ 1-Year Plan (Phase 2: Data Integration and Scale)

* **Integration:** Integrate with a **live, external car dealer API** (simulated or real partnership) to update pricing and inventory automatically.
* **Feature:** Introduce **Dealer Location Mapping** (using Streamlit's `st.map`) to show the nearest location for a specific car.
* **Improvement:** Implement **User Profiles** with history logging (store past searches, saved cars, and AI chat logs).
* **Feature:** Develop a **"Sell Your Car"** form (basic data collection for trade-ins).

## 🚀 2-Year Plan (Phase 3: Platform Evolution and Monetization)

* **Platform:** Migrate the UI from pure Streamlit to a more scalable framework like **Next.js or React** for advanced front-end capabilities and complex design (as per the UI Vision).
* **Feature:** Implement **Lead Generation/Monetization** features (e.g., "Book a Test Drive" directly connected to dealer CRM).
* **Integration:** Explore integration with **Financing Partners** to display estimated monthly payment metrics for each car.
* **AI:** Introduce a sophisticated **"Predictive Maintenance Cost"** model powered by an LLM (based on car make, model, and condition).