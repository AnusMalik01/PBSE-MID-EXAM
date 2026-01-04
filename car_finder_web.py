import streamlit as st
import json
import os
import time 

# --- PAGE CONFIGURATION (MUST BE FIRST) ---
st.set_page_config(
    page_title="Best-Fit Car Finder", 
    page_icon="🚘", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CONFIGURATION ---
USER_DB_FILE = "users.json"
GEMINI_MODEL = "gemini-1.5-flash" # Placeholder


# --- AUTHENTICATION LOGIC (Cached for better performance) ---

@st.cache_data(show_spinner=False)
def load_users():
    """Loads users from the JSON file, handles file not found and empty file."""
    if not os.path.exists(USER_DB_FILE):
        return {}
    try:
        with open(USER_DB_FILE, "r") as f:
            content = f.read()
            # If file is empty, return empty dict
            return json.loads(content) if content.strip() else {}
    except (json.JSONDecodeError, IOError) as e:
        st.error(f"Error loading or decoding users.json: {e}")
        return {}


def save_users(users):
    """Saves users to the JSON file with error handling. NOTE: Not cached as it writes data."""
    try:
        with open(USER_DB_FILE, "w") as f:
            json.dump(users, f, indent=4)
        # Clear cache after writing to force reload on next call
        st.cache_data.clear() 
    except IOError as e:
        st.error(f"File error saving users: {e}")


def authenticate(username, password):
    users = load_users()
    if username in users and users[username] == password:
        return True
    return False

def register_user(username, password):
    users = load_users()
    if username in users:
        return False # User already exists
    users[username] = password
    save_users(users)
    return True


# --- CUSTOM CSS STYLING ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700&display=swap');

    /* Main Background */
    .stApp {
        background-color: #f2f3f7;
        color: #333333;
        font-family: 'Lato', sans-serif;
    }
    
    /* Top Banner / Header Area */
    .main-header {
        background-color: #0057ae;
        padding: 20px;
        color: white;
        margin-bottom: 20px;
        border-radius: 4px;
        text-align: center;
    }
    
    h1 {
        color: #0057ae !important;
        font-family: 'Lato', sans-serif !important;
        font-weight: 700;
        text-transform: uppercase;
        margin-bottom: 0px !important;
    }
    
    h3 {
        color: #233d7b !important;
        font-weight: 600;
    }
    
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e0e0e0;
    }
    
    div[data-testid="stSidebarUserContent"] {
        padding-top: 20px;
    }

    /* Cards (Listings) */
    div.stContainer {
        background: #ffffff;
        border-radius: 8px;
        border: 1px solid #e0e0e0;
        padding: 20px;
        margin-bottom: 16px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        transition: all 0.2s ease-in-out;
    }

    div.stContainer:hover {
        box-shadow: 0 8px 16px rgba(0,87,174,0.1);
        border-color: #0057ae;
        transform: translateY(-2px);
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        color: #212529 !important;
        font-weight: 700;
        font-size: 1.8rem !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #666 !important;
        font-size: 0.9rem;
    }

    /* Widgets / Inputs */
    .stSlider > div > div > div > div {
        background-color: #0057ae !important;
    }
    
    .stSelectbox label, .stRadio label {
        color: #333 !important;
        font-weight: 600;
    }

    /* Buttons */
    .stButton > button {
        background-color: #0057ae;
        color: white;
        border: none;
        border-radius: 4px;
        font-weight: bold;
        padding: 0.5rem 1rem;
        transition: background-color 0.2s;
    }
    
    .stButton > button:hover {
        background-color: #00448a;
        color: white;
    }
    
    hr {
        margin: 1em 0;
        border-top: 1px solid #e0e0e0;
    }
    
    /* --- NEW/MODIFIED CSS FOR HIDING MENU ITEMS (Print/Record) --- */
    /* This hides the three-dot menu icon, removing access to Print/Record */
    [data-testid="baseButton-headerAction"] {
        display: none !important;
    }
    
    /* You may also hide the deploy button if needed, but keeping it as requested */
    /* [data-testid="stHeader"] .css-1dp5o3b { display: none !important; } */
    
</style>
""", unsafe_allow_html=True)

# --- CAR CATALOG DATA ---
CAR_CATALOG = [
    {
        "id": 1, "make": "Toyota", "model": "Corolla", "year": 2022, "price": 5800000, "condition": "New",
        "fuel": "Petrol", "tags": ["City", "Commute", "Reliable"], "desc": "A compact sedan perfect for daily city driving.", "img": "🚗"
    },
    {
        "id": 2, "make": "Honda", "model": "Civic", "year": 2019, "price": 5000000, "condition": "Used",
        "fuel": "Petrol", "tags": ["City", "Commute", "Sporty"], "desc": "Fun to drive and fuel-efficient used option.", "img": "🏎️"
    },
    {
        "id": 3, "make": "Tesla", "model": "Model 3", "year": 2023, "price": 11000000, "condition": "New",
        "fuel": "Electric", "tags": ["City", "Highway", "Tech"], "desc": "Leading electric vehicle with great range.", "img": "⚡"
    },
    {
        "id": 4, "make": "Ford", "model": "Explorer", "year": 2020, "price": 9500000, "condition": "Used",
        "fuel": "Petrol", "tags": ["Family", "Highway", "Space"], "desc": "Spacious SUV for large families and road trips.", "img": "🚙"
    },
    {
        "id": 5, "make": "Ford", "model": "F-150", "year": 2021, "price": 9800000, "condition": "Used",
        "fuel": "Diesel", "tags": ["Family", "Highway", "Work"], "desc": "Powerful diesel truck for towing and heavy work.", "img": "🛻"
    },
    {
        "id": 6, "make": "Mazda", "model": "CX-5", "year": 2021, "price": 7200000, "condition": "Used",
        "fuel": "Petrol", "tags": ["City", "Family", "Style"], "desc": "Stylish crossover with a premium feel.", "img": "🚙"
    },
    {
        "id": 7, "make": "Subaru", "model": "Outback", "year": 2023, "price": 8000000, "condition": "New",
        "fuel": "Petrol", "tags": ["Highway", "Family", "Adventure"], "desc": "Rugged wagon great for long distance and outdoors.", "img": "⛰️"
    },
    {
        "id": 8, "make": "Chevrolet", "model": "Bolt EV", "year": 2020, "price": 5500000, "condition": "Used",
        "fuel": "Electric", "tags": ["City", "Commute", "Budget-EV"], "desc": "Affordable electric hatchback for urban areas.", "img": "🔋"
    },
    {
        "id": 9, "make": "Volkswagen", "model": "Passat TDI", "year": 2015, "price": 3500000, "condition": "Used",
        "fuel": "Diesel", "tags": ["Highway", "Commute", "Efficiency"], "desc": "Classic diesel sedan with incredible highway range.", "img": "⛽"
    },
    {
        "id": 10, "make": "BMW", "model": "3 Series", "year": 2021, "price": 10500000, "condition": "Used",
        "fuel": "Petrol", "tags": ["Highway", "Commute", "Luxury"], "desc": "Premium sedan for comfortable highway cruising.", "img": "💎"
    },
    {
        "id": 11, "make": "Toyota", "model": "Fortuner", "year": 2022, "price": 18000000, "condition": "New",
        "fuel": "Diesel", "tags": ["Family", "Off-road", "Rugged", "SUV"], "desc": "Robust SUV capable of serious off-roading.", "img": "🚙"
    },
    {
        "id": 12, "make": "Kia", "model": "Carnival", "year": 2023, "price": 16000000, "condition": "New",
        "fuel": "Petrol", "tags": ["Family", "Space", "Luxury", "Comfort"], "desc": "Ultimate family hauler with limousine-like comfort.", "img": "🚐"
    },
    {
        "id": 13, "make": "Mercedes", "model": "C-Class", "year": 2018, "price": 13000000, "condition": "Used",
        "fuel": "Petrol", "tags": ["Luxury", "Style", "City", "Comfort"], "desc": "Entry-level luxury sedan with timeless appeal.", "img": "🤵"
    },
    {
        "id": 14, "make": "Toyota", "model": "Land Cruiser", "year": 2015, "price": 25000000, "condition": "Used",
        "fuel": "Petrol", "tags": ["Off-road", "Family", "Luxury", "Reliable"], "desc": "The king of off-road reliability and presence.", "img": "👑"
    },
    {
        "id": 15, "make": "Audi", "model": "e-tron GT", "year": 2022, "price": 45000000, "condition": "New",
        "fuel": "Electric", "tags": ["Performance", "Luxury", "Tech", "Fast"], "desc": "Stunning electric sports tourer.", "img": "⚡"
    },
    {
        "id": 16, "make": "Suzuki", "model": "Jimny", "year": 2021, "price": 4500000, "condition": "Used",
        "fuel": "Petrol", "tags": ["Off-road", "Compact", "Adventure"], "desc": "Tiny but mighty off-roader.", "img": "🐐"
    },
    {
        "id": 17, "make": "Porsche", "model": "911", "year": 2015, "price": 35000000, "condition": "Used",
        "fuel": "Petrol", "tags": ["Sporty", "Performance", "Fast", "Style"], "desc": "Iconic sports car for pure driving pleasure.", "img": "🏎️"
    },
    {
        "id": 18, "make": "Hyundai", "model": "Sonata", "year": 2022, "price": 9000000, "condition": "Used",
        "fuel": "Petrol", "tags": ["City", "Comfort", "Style", "Tech"], "desc": "Sleek sedan with modern tech and features.", "img": "✨"
    }
]

def get_suitable_usages(car):
    """Derive suitable usages based on tags."""
    usage_map = {
        'City': ['City', 'Commute', 'Budget-EV'],
        'Highway': ['Highway', 'Luxury'],
        'Family': ['Family', 'Space', 'Minivan'],
        'Off-road': ['Off-road', 'Rugged', 'Adventure'],
        'Sport': ['Sporty', 'Performance', 'Fast'],
        'Luxury': ['Luxury', 'Comfort']
    }
    suitable = []
    for usage, tags in usage_map.items():
        if any(tag in car['tags'] for tag in tags):
            suitable.append(usage)
    return list(set(suitable))

@st.cache_data
def calculate_matches(user_prefs):
    """Calculates car matches based on user preferences and is cached."""
    matches = []
    
    usage_map = {
        'City': ['City', 'Commute', 'Compact', 'Efficient', 'Budget-EV', 'Reliable', 'Style'],
        'Highway': ['Highway', 'Adventure', 'Luxury', 'Comfort', 'Efficiency', 'Tech', 'Performance'],
        'Family Trip': ['Family', 'Space', 'SUV', 'Minivan', 'Safety', 'Reliable', 'Highway', 'Rugged'],
        'Luxury/Comfort': ['Luxury', 'Style', 'Tech', 'Comfort', 'Highway'],
        'Performance/Sport': ['Sporty', 'Tech', 'Performance', 'Fast'],
        'Off-roading': ['Adventure', 'Work', 'Truck', 'Rugged', 'Off-road', 'Reliable']
    }
    
    target_tags = usage_map.get(user_prefs['usage'], [])

    for car in CAR_CATALOG:
        # Hard Filter: Budget
        if car['price'] > user_prefs['budget']:
            continue
            
        # Hard Filter: Fuel Type
        if car['fuel'] != user_prefs['fuel']:
            continue
            
        # Hard Filter: Condition (New/Used)
        if car['condition'] != user_prefs['condition']:
            continue

        # Start scoring for soft matches
        score = 0
        score += 10 # Base score for passing hard filters
        
        for tag in car['tags']:
            if tag in target_tags:
                score += 15 # Boost score for matching usage tags
        
        matches.append((score, car))
            
    matches.sort(key=lambda x: x[0], reverse=True)
    return matches

# --- SIMULATED AI LOGIC (TOP 3 RECOMMENDATIONS IN ENGLISH) ---
def get_gemini_recommendation_simulation(user_prompt, all_cars, user_prefs):
    """
    Simulates a call to the Gemini model for personalized car advice,
    returning up to 3 recommendations from the full catalog based on the prompt's implied need.
    """
    
    # 1. Check if the user is asking specifically about the *filtered* list
    if any(keyword in user_prompt.lower() for keyword in ["match", "top", "filtered", "my list"]):
        filtered_matches = calculate_matches(user_prefs)
        if not filtered_matches:
            return "I see you asked about the filtered list, but no cars matched your specific criteria. Please adjust your filters (Budget, Fuel, Condition)."
        
        top_car_score, top_car = filtered_matches[0]
        return (
            f"Based on your **current filters** (Max Budget: **PKR {user_prefs['budget']:,}**, Usage: **{user_prefs['usage']}**, Fuel: **{user_prefs['fuel']}**), "
            f"your top match is the **{top_car['make']} {top_car['model']}** with a **{top_car_score}%** match score. This car meets all your hard requirements."
        )

    # 2. General Query Processing (Ignore Filters - Use ALL_CARS)
    
    # 2a. Determine the required tags based on the prompt
    prompt_tags = []
    usage_type = "General"
    
    prompt_lower = user_prompt.lower()
    
    if 'sport' in prompt_lower or 'fast' in prompt_lower or 'performance' in prompt_lower:
        prompt_tags = ['Sporty', 'Performance', 'Fast']
        usage_type = "Performance/Sport"
    elif 'family' in prompt_lower or 'space' in prompt_lower or 'large' in prompt_lower or 'suv' in prompt_lower:
        prompt_tags = ['Family', 'Space', 'SUV', 'Comfort']
        usage_type = "Family Trip / SUV"
    elif 'off-road' in prompt_lower or 'adventure' in prompt_lower or 'rugged' in prompt_lower:
        prompt_tags = ['Off-road', 'Adventure', 'Rugged']
        usage_type = "Off-roading / Adventure"
    elif 'luxury' in prompt_lower or 'premium' in prompt_lower or 'comfort' in prompt_lower or 'expensive' in prompt_lower:
        prompt_tags = ['Luxury', 'Style', 'Comfort']
        usage_type = "Luxury / Comfort"
    elif 'cheap' in prompt_lower or 'budget' in prompt_lower or 'city' in prompt_lower or 'reliable' in prompt_lower:
        prompt_tags = ['Reliable', 'City', 'Commute', 'Budget-EV']
        usage_type = "Budget / Reliable"
    
    # 2b. Score all cars against the prompt's needs
    scored_cars = []
    if prompt_tags:
        for car in all_cars:
            score = 0
            # Score based on how many relevant tags the car has
            for tag in car['tags']:
                if tag in prompt_tags:
                    score += 1
            if score > 0:
                scored_cars.append((score, car))
    
    # If no specific tags were matched, or the prompt was too general, default to general match logic (for simulation)
    if not scored_cars:
        # Fallback to the top 3 most reliable/versatile cars if the prompt is vague
        scored_cars = [(100, car) for car in all_cars if 'Reliable' in car['tags'] or 'Commute' in car['tags']]
        if not scored_cars: # If even the fallback fails
            return "I could not find any clear matches in the full inventory based on your vague prompt. Please use more specific keywords (like 'Sporty', 'Family', or 'Electric')."
        
    # 2c. Sort and select the Top 3
    scored_cars.sort(key=lambda x: x[0], reverse=True)
    top_picks_with_scores = scored_cars[:3] # Get the top 3 cars with their scores

    # 3. Format the response
    if not top_picks_with_scores:
         return f"I searched the full catalog for a car related to '{usage_type}' but couldn't find a suitable match."
         
    response = (
        f"The direct answer to your question, **'{user_prompt}'**, based on our entire inventory is:\n\n"
        f"**🚗 Top 3 Cars for {usage_type} Use:**\n"
    )
    
    for i, (score, car) in enumerate(top_picks_with_scores):
        response += (
            f"\n**{i+1}. {car['make']} {car['model']}** (PKR {car['price']:,})\n"
            f"   *Key Features:* {car['desc']} | Tags: {', '.join(car['tags'][:3])}"
        )

    # Add a note about the filters
    response += "\n\n*(Note: This recommendation is from the **full catalog** and ignores the sidebar filters.)*"
        
    return response


# --- UI PAGES ---

def show_login_page():
    # Centered Layout
    c1, c2, c3 = st.columns([1, 2, 1])
    
    with c2:
        # Logo and Title
        st.markdown("""
            <div style="text-align: center; margin-bottom: 20px;">
                <h1 style="color: #0057ae; font-size: 3rem;">🚘</h1>
                <h2 style="color: #0057ae; font-weight: 700;">Welcome Back</h2>
                <p style="color: #666; margin-bottom: 30px;">Access Pakistan's #1 Car Marketplace</p>
            </div>
        """, unsafe_allow_html=True)
        
        # Card Container
        with st.container(border=True):
            tab1, tab2 = st.tabs(["🔐 Login", "📝 Sign Up"])
            
            with tab1:
                st.markdown("<br>", unsafe_allow_html=True)
                with st.form("login_form"):
                    username = st.text_input("Username", placeholder="Enter your username")
                    password = st.text_input("Password", type="password", placeholder="Enter your password")
                    st.markdown("<br>", unsafe_allow_html=True)
                    
                    # Full width button hack (Adjusted slightly)
                    st.markdown("""
                    <style>
                    div.stButton > button {
                        width: 100%;
                        border-radius: 8px;
                        height: 3rem;
                        font-size: 1.1rem;
                    }
                    </style>
                    """, unsafe_allow_html=True)
                    
                    submitted = st.form_submit_button("Sign In")
                    
                    if submitted:
                        if authenticate(username, password):
                            st.session_state['logged_in'] = True
                            st.session_state['username'] = username
                            st.success("Logged in successfully!")
                            st.rerun()
                        else:
                            st.error("Invalid username or password.")
            
            with tab2:
                st.markdown("<br>", unsafe_allow_html=True)
                with st.form("signup_form"):
                    new_user = st.text_input("Choose Username", placeholder="e.g., car_lover_99")
                    new_pass = st.text_input("Choose Password", type="password", placeholder="Min. 3 characters")
                    st.markdown("<br>", unsafe_allow_html=True)
                    submitted = st.form_submit_button("Create Account")
                    
                    if submitted:
                        if len(new_user) < 3 or len(new_pass) < 3:
                             st.error("Username and Password must be at least 3 characters.")
                        elif register_user(new_user, new_pass):
                            st.success("Account created! Please login.")
                        else:
                            st.error("Username already exists.")
                            
        st.markdown("""
            <div style="text-align: center; margin-top: 20px; color: #888; font-size: 0.8rem;">
                © 2025 Best-Fit Car Finder. All rights reserved.
            </div>
        """, unsafe_allow_html=True)


def show_main_app():
    # Header Section
    st.markdown("""
    <div class='main-header' style='display: flex; align-items: center; justify-content: flex-start; padding-left: 20px;'>
        <div style='font-size: 2.5rem; color: white !important; font-weight: 700; margin: 0;'>🚘 Best-Fit Car Finder</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(f"### Distributed by official dealers - Welcome, {st.session_state.get('username','User')}") 
    
    # Logout Button in Sidebar
    with st.sidebar:
        if st.button("Logout"):
            st.session_state['logged_in'] = False
            st.session_state.messages = [] # Clear chat history on logout
            st.rerun()
            
    st.markdown("---")

    # Layout: Sidebar for controls, Main for results
    with st.sidebar:
        st.markdown("## ⚙️ Filters")
        
        # --- FILTERS ---
        st.markdown("### 🔍 Search Filters")
        
        with st.container(border=True):
            st.markdown("**Budget Range**")
            # Ensure keys for state management and rerun on change
            budget = st.slider("Max Price (PKR)", 1000000, 50000000, 15000000, step=500000, key="budget_slider")
            st.caption(f"Current Max Budget: **PKR {budget:,}**") 
            
            st.markdown("**Vehicle Details**")
            condition = st.radio("Condition", ["New", "Used"], horizontal=True, key="condition_radio")
            fuel = st.selectbox("Fuel Type", ["Petrol", "Diesel", "Electric"], key="fuel_select")
            usage = st.selectbox("Usage", ["City", "Highway", "Family Trip", "Luxury/Comfort", "Performance/Sport", "Off-roading"], key="usage_select")
        
        st.info("💡 **Pro Tip:** Filters refine the list below. Ask the AI for general advice!")

        # Package preferences for match calculation
        prefs = {
            'budget': budget,
            'condition': condition,
            'fuel': fuel,
            'usage': usage
        }

    # Main Content Area
    # Run match calculation to display filtered results in the main area
    matches = calculate_matches(prefs)

    # --- AI CHATBOT SECTION ---
    with st.sidebar:
        st.markdown("---")
        st.markdown("## 🤖 Ask the Expert")
        st.caption("Get advice from the whole catalog, ignoring filters.")
        
        # Display chat history
        chat_container = st.container(height=300, border=True)
        with chat_container:
            if not st.session_state.messages:
                st.session_state.messages.append({"role": "assistant", "content": "Hello! Ask me for general advice, like 'What is the best SUV for a family?' or 'Recommend a cheap city car.'"})
                
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
        
        # Chat input and message handling
        user_prompt = st.chat_input("Ask a question about the results...")
        
        if user_prompt:
            # 1. Add user message to history
            st.session_state.messages.append({"role": "user", "content": user_prompt})
            with chat_container:
                with st.chat_message("user"):
                    st.markdown(user_prompt)

            # 2. Get and stream/display AI response (Simulated)
            with chat_container:
                with st.chat_message("assistant"):
                    with st.spinner("Thinking..."):
                        time.sleep(1) # Simulate API latency
                        
                        # AI Call: Pass the FULL CATALOG (CAR_CATALOG) for general advice
                        ai_response = get_gemini_recommendation_simulation(user_prompt, CAR_CATALOG, prefs) 
                        
                        st.markdown(ai_response)

            # 3. Add AI response to history
            st.session_state.messages.append({"role": "assistant", "content": ai_response})
            st.rerun() # Rerun to update chat container properly


    # --- RESULTS DISPLAY ---
    if not matches:
        st.error("❌ No results found matching all filters. Please adjust your criteria.")
    else:
        # Highlights Section
        st.markdown(f"##### ✅ Showing {len(matches)} Results")
        
        # Iterate and display cards
        for i, (score, car) in enumerate(matches):
            suitable_for = get_suitable_usages(car)
            
            # Determine badge color
            badge_color = "#0057ae" if i == 0 else "#6c757d"
            badge_text = "🏆 TOP PICK" if i == 0 else f"#{i+1} Match"
            
            with st.container():
                c1, c2, c3 = st.columns([1, 3, 1.5])
                
                with c1:
                    # Car Icon
                    st.markdown(
                        f"<div style='font-size: 60px; text-align: center; line-height: 100px;'>{car['img']}</div>",
                        unsafe_allow_html=True
                    )
                
                with c2:
                    st.markdown(
                        f"<span style='background-color: {badge_color}; color: white; padding: 2px 8px; "
                        f"border-radius: 4px; font-size: 0.8rem; font-weight: bold;'>{badge_text}</span>",
                        unsafe_allow_html=True
                    )
                    st.markdown(f"### {car['make']} {car['model']} {car['year']}")
                    st.markdown(f"**{car['condition']}** • {car['fuel']} • {', '.join(suitable_for)}")
                    st.caption(f"{car['desc']}")
                
                with c3:
                    st.markdown(
                        f"<h3 style='color: #b00; text-align: right;'>PKR {car['price']:,}</h3>",
                        unsafe_allow_html=True
                    )
                    st.markdown(
                        f"<div style='text-align: right; color: #0057ae; font-weight: bold; font-size: 1.2rem;'>{score}% Match</div>",
                        unsafe_allow_html=True
                    )
                    
                # Details Section (Expander)
                with st.expander(f"View Details for {car['make']} {car['model']}"):
                    d1, d2 = st.columns(2)
                    with d1:
                        st.markdown("**Vehicle Specifications:**")
                        st.markdown(f"- **Make:** {car['make']}")
                        st.markdown(f"- **Model:** {car['model']}")
                        st.markdown(f"- **Year:** {car['year']}")
                        st.markdown(f"- **Condition:** {car['condition']}")
                        st.markdown(f"- **Fuel Type:** {car['fuel']}")
                    with d2:
                        st.markdown("**Features & Usability:**")
                        st.markdown(f"- **Primary Tags:** {', '.join(car['tags'])}")
                        st.markdown(f"- **Best Suited For:** {', '.join(suitable_for)}")
                        st.markdown(f"- **Description:** {car['desc']}")
                        st.info("📞 Contact Seller: 0300-1234567")

# --- MAIN CONTROLLER ---
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
if 'messages' not in st.session_state: 
    st.session_state.messages = []


if st.session_state['logged_in']:
    show_main_app()
else:
    show_login_page()