`README.md`

```markdown
# Best-Fit Car Finder (MVP)

A Streamlit application designed to help prospective car buyers quickly filter a car catalog based on personal criteria and receive simulated AI-driven expert advice.

## 🚀 How to Run It

### Prerequisites

1.  **Python 3.x**
2.  **Streamlit** (`pip install streamlit`)

### Setup and Execution

1.  **Save the Code:** Ensure your main application file (`car_finder_gui.py`) and the user database file (`users.json`) are in the same directory.
2.  **Run the App:** Open your terminal or command prompt in the project directory and run the following command:

    ```bash
    streamlit run car_finder_web.py
    ```

3.  **Access:** The application will automatically open in your web browser, typically at `http://localhost:8501`.

## 🖥️ Example Input/Output

### Example Input (Filtering)

| Filter | Value |
| :--- | :--- |
| **Max Price** | PKR 6,000,000 |
| **Condition** | Used |
| **Fuel Type** | Petrol |
| **Usage** | City |

### Example Output (Filtering)

| Result | Score | Details |
| :--- | :--- | :--- |
| **Toyota Corolla 2022** | 50% Match | Passes all hard filters. High score due to 'City' and 'Commute' tags. |
| **Honda Civic 2019** | 45% Match | Passes all hard filters. Suitable for city driving. |
| **Chevrolet Bolt EV 2020** | 0% Match | Fails hard filter (Fuel Type: Electric $\ne$ Petrol). |

### Example Input (AI Chat)

> **User Prompt:** "What is the best SUV for a large family trip?"

### Example Output (AI Chat - Simulated Response)

> **Assistant:** The direct answer to your question... based on our entire inventory is:
>
> **🚗 Top 3 Cars for Family Trip / SUV Use:**
>
> 1.  **Kia Carnival 2023** (PKR 16,000,000)
> 2.  **Ford Explorer 2020** (PKR 9,500,000)
> 3.  **Toyota Fortuner 2022** (PKR 18,000,000)
>
> *(Note: This recommendation is from the full catalog and ignores the sidebar filters.)*