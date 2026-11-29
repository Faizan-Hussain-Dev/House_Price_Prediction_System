import mysql.connector
import streamlit as st


# ---------------------------------------------------------
# 1. BASIC DATABASE CONNECTION FUNCTION
# ---------------------------------------------------------
def connect_db():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",  
        password="",  
        database="housing_prediction_db",
    )
    return connection


# ---------------------------------------------------------
# 2. FUNCTION TO REGISTER A NEW USER (SIGN UP)
# ---------------------------------------------------------
def register_user(full_name, username, email, password):
    conn = connect_db()
    cursor = conn.cursor()

    # Check if username or email already exists
    check_query = "SELECT * FROM users WHERE username = %s OR email = %s"
    cursor.execute(check_query, (username, email))
    existing_user = cursor.fetchone()

    if existing_user is not None:
        cursor.close()
        conn.close()
        return False

    # Insert new user into MySQL table
    insert_query = "INSERT INTO users (full_name, username, email, password) VALUES (%s, %s, %s, %s)"
    cursor.execute(insert_query, (full_name, username, email, password))
    conn.commit()

    cursor.close()
    conn.close()
    return True


# ---------------------------------------------------------
# 3. FUNCTION TO VERIFY USER CREDENTIALS (LOGIN)
# ---------------------------------------------------------
def login_user(username, password):
    conn = connect_db()
    cursor = conn.cursor()

    query = "SELECT full_name FROM users WHERE username = %s AND password = %s"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()

    cursor.close()
    conn.close()
    return result


# ---------------------------------------------------------
# 4. MAIN DASHBOARD UI (SHOWN AFTER LOGIN)
# ---------------------------------------------------------
def show_dashboard():
    st.title("🏠 Housing Price Prediction System")
    st.subheader("Machine Learning Project")
    st.success(f"Welcome, {st.session_state['full_name']}! You are logged in.")

    # Sidebar Navigation
    st.sidebar.title("Navigation Menu")
    menu = st.sidebar.radio(
        "Go to:", ["Dashboard Overview", "Dataset Preview", "Price Prediction"]
    )

    if st.sidebar.button("Logout"):
        st.session_state["logged_in"] = False
        st.session_state["full_name"] = ""
        st.rerun()

    st.divider()

    # Page 1: Overview
    if menu == "Dashboard Overview":
        st.write("### Project Summary")
        st.write(
            "This system predicts residential house prices using a **Linear Regression** "
            "machine learning model trained on housing features."
        )

        col1, col2, col3 = st.columns(3)
        col1.metric("Algorithm", "Linear Regression")
        col2.metric("Database", "MySQL Connected")
        col3.metric("Model Status", "Pending Training...")

    # Page 2: Placeholder for Kaggle Dataset
    elif menu == "Dataset Preview":
        st.write("### Kaggle Housing Dataset")
        st.info(
            "Dataset module ready. In the next stage, we will load the Kaggle Housing CSV "
            "file here and display rows, columns, and summary statistics."
        )

    # Page 3: Placeholder for ML Prediction Inputs
    elif menu == "Price Prediction":
        st.write("### Predict House Price")
        st.write(
            "Enter property details:"
        )

        col1, col2 = st.columns(2)
        with col1:
            area = st.number_input(
                "Area (in Square Feet)", min_value=300, max_value=20000, value=1500
            )
            bedrooms = st.number_input(
                "Number of Bedrooms", min_value=1, max_value=10, value=3
            )
        with col2:
            bathrooms = st.number_input(
                "Number of Bathrooms", min_value=1, max_value=10, value=2
            )
            stories = st.number_input("Number of Stories", min_value=1, max_value=5, value=1)

        if st.button("Predict Price"):
            st.warning(
                f"Inputs recorded: {area} sq ft, {bedrooms} Beds, {bathrooms} Baths, "
                f"{stories} Stories. Linear Regression model will be connected in the next phase."
            )


# ---------------------------------------------------------
# 5. MAIN APP FLOW (SIGN UP & LOGIN INTERFACE)
# ---------------------------------------------------------
def main():
    st.set_page_config(page_title="Housing Price Prediction", page_icon="🏠", layout="wide")

    # Track login status using basic session variables
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
    if "full_name" not in st.session_state:
        st.session_state["full_name"] = ""

    # If user is already logged in, open the dashboard
    if st.session_state["logged_in"] == True:
        show_dashboard()

    # Otherwise, show Login and Sign Up tabs
    else:
        st.title("🏠 Housing Price Prediction System")
        st.write("Please **Login** or **Sign Up** to access the Dashboard.")

        tab1, tab2 = st.tabs(["Login", "Sign Up"])

        # --- LOGIN TAB ---
        with tab1:
            st.subheader("User Login")
            login_username = st.text_input("Username", key="login_user")
            login_password = st.text_input(
                "Password", type="password", key="login_pass"
            )

            if st.button("Login"):
                if login_username == "" or login_password == "":
                    st.error("Please fill in both username and password.")
                else:
                    user_data = login_user(login_username, login_password)
                    if user_data is not None:
                        st.session_state["logged_in"] = True
                        st.session_state["full_name"] = user_data[0]
                        st.rerun()
                    else:
                        st.error("Invalid username or password.")

        # --- SIGN UP TAB ---
        with tab2:
            st.subheader("Create New Account")
            new_name = st.text_input("Full Name")
            new_username = st.text_input("Choose a Username")
            new_email = st.text_input("Email Address")
            new_password = st.text_input("Create Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")

            if st.button("Sign Up"):
                if (
                    new_name == ""
                    or new_username == ""
                    or new_email == ""
                    or new_password == ""
                ):
                    st.error("All fields are required.")
                elif new_password != confirm_password:
                    st.error("Passwords do not match.")
                else:
                    success = register_user(
                        new_name, new_username, new_email, new_password
                    )
                    if success == True:
                        st.success(
                            "Account created successfully! Switch to the Login tab to sign in."
                        )
                    else:
                        st.error("Username or Email already exists in the database.")


# Run the application
main()