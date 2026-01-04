# AI Usage Log and Reflection

This project utilized Gemini (via simulation) for general advice generation, and external AI tools (like Gemini itself or Cursor) for code assistance and documentation generation.

| Tool Used | Prompt/Context | Purpose | Helpfulness | Risks |
| :--- | :--- | :--- | :--- | :--- |
| **Gemini (Simulated)** | User chat input (e.g., "Best SUV for family"). | Generates personalized car recommendations based on full catalog and prompt analysis. | **High:** Core feature, provides instant expert advice bypassing simple filters. | **Low:** Currently simulated, so its advice accuracy depends purely on the hardcoded logic. |
| **External AI (e.g., Cursor)** | "Write CSS to hide the print and record buttons in Streamlit menu but keep the Deploy button." | Generating specific, complex CSS injection code to meet UI requirements. | **High:** Saved significant time finding obscure Streamlit CSS selectors. | **Medium:** Risk of creating brittle CSS that breaks on future Streamlit updates. |
| **External AI (e.g., Gemini)** | "Generate documentation for ProblemStatement.md and UseCases.md based on this Streamlit car finder code." | Structuring required software documentation (framing the problem, defining flows). | **High:** Structured the output quickly according to software engineering best practices. | **Low:** Ensured all generated content was verified against the actual Python code logic. |


📊 Results Card Enhancement: Adding Visual Data
This prompt enhances the user experience by replacing static text with a visual representation of the match score, improving scannability.

Prompt:

Goal: Integrate data visualization into results. Prompt: "Modify the current car listing card in car_finder_gui.py. Replace the static text Match Score percentage with a small, horizontal Streamlit bar chart (st.progress) that visually represents the percentage match score next to the price."

Output / Code Change Impact:

The AI modified the results loop in the show_main_app function.

Code Change: The AI replaced the display of the raw percentage text with a Streamlit progress bar.

Python

# Replaced: st.markdown(f"<div style='...'>{score}% Match</div>", ...)
# With:
st.progress(score / 100)
st.caption(f"{score}% Match")
Impact: Direct UI change. Improved the visual quality of the results by introducing a dynamic data visualization element to the core listing cards.

2. ⚙️ New Filter Addition: Minimum Manufacturing Year
This prompt implements a crucial feature needed for buyers concerned with vehicle age, adding a new dimension to the filtering logic.

Prompt:

Goal: Add new mandatory filtering criteria. Prompt: "In the sidebar, add a new st.slider widget labeled 'Min Year' to allow users to set a minimum manufacturing year for the cars (range 2015 to 2024). Update the calculate_matches function to include this as a new hard filter."

Output / Code Change Impact:

The AI added a new UI element and updated the core matching function.



Impact: New Feature implemented. This significantly improves the accuracy of the matching results by enforcing a minimum age constraint directly on the catalog data.

3. 💬 Proactive AI Suggestion: Handling Zero Results
This prompt introduces "proactive" behavior, a key part of the future AI vision, to prevent users from hitting a dead end when filters are too strict.

Prompt:

Goal: Enhance user flow by providing proactive AI feedback on strict filters. Prompt: "Add a new conditional block right above the main results display. If the number of filtered cars (len(matches)) is zero, use the AI simulation logic to suggest the single closest car from the full catalog that just failed the budget filter (within 10% tolerance), displaying this suggestion using st.warning."

Output / Code Change Impact:

The AI added complex conditional logic and a targeted suggestion mechanism.

Code Change: New logic was added to the main app area using if not matches: to execute the fallback search, along with the use of st.warning() to display the proactive advice.

Impact: AI Logic Enhancement. This makes the app much more helpful by guiding the user even when they fail to find a match, directly supporting the goal of reducing user frustration (pain point).

4. 🔑 Saved Preferences: State Management
This prompt begins implementing the vision for personalization by allowing users to save their search criteria using Streamlit's session state.

Prompt:

Goal: Implement personalization via saved filters. Prompt: "In the sidebar, add a 'Save Filters' button. When clicked, it should store the current values of the Budget, Fuel, Condition, and Usage filters into the Streamlit session state, confirming the save with st.success."

Output / Code Change Impact:

The AI utilized Streamlit's state management capabilities.

Code Change: An st.button("Save Filters") was added in the sidebar with an associated handler that sets multiple keys within st.session_state.

Impact: New Feature implemented. This lays the groundwork for user personalization and is a direct step towards fulfilling the "Saved Preferences" goal in the UI Vision.