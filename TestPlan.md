# Test Plan: Best-Fit Car Finder MVP

The focus is on testing the core functionalities: User Authentication and Car Filtering/Matching.

| Test Case # | Type | Input / Action | Expected Result | Actual Result |
| :--- | :--- | :--- | :--- | :--- |
| **TC-001** | **Normal (Positive)** | Login with existing user (e.g., 'anas', 'password'). | User is redirected to the main app interface, and the welcome message ("Welcome, anas") is displayed. | |
| **TC-002** | **Negative** | Attempt to login with an invalid password for an existing user. | An error message "Invalid username or password" is displayed. User remains on the login page. | |
| **TC-003** | **Edge (Filtering)** | Set Max Price to PKR 3,000,000, Fuel to 'Electric', Condition to 'New'. | Zero results are displayed. An error/info message "No results found matching all filters" appears. | |
| **TC-004** | **Positive (Matching)** | Set Max Price to PKR 6,000,000, Fuel: 'Petrol', Condition: 'New', Usage: 'City'. | **Toyota Corolla 2022** (PKR 5,800,000) is displayed as the **🏆 TOP PICK** with the highest match score. | |
| **TC-005** | **Normal (AI)** | Ask the AI: "Suggest a luxury car." | The AI returns a simulated response listing the **BMW 3 Series** and **Mercedes C-Class** (from the full catalog). | |