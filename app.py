import streamlit as st

# Page setup
st.set_page_config(page_title="Contacts", page_icon="📱", layout="centered")

# Minimal clean CSS
st.markdown("""
<style>
/* Background */
.stApp {
    background-color: #f0f2f6;
}

/* Title */
h1 {
    text-align: center;
    color: #222;
}

/* Card style */
.card {
    background: #ffffff;
    padding: 14px;
    border-radius: 10px;
    border: 1px solid #e6e6e6;
    margin-bottom: 10px;
}

/* Input fields */
.stTextInput input {
    border-radius: 8px;
    padding: 8px;
}

/* Buttons */
.stButton>button {
    width: 100%;
    border-radius: 8px;
    background-color: #2c7be5;
    color: white;
    font-weight: 500;
}

/* Radio buttons spacing */
.stRadio > div {
    flex-direction: row;
    justify-content: space-around;
}
</style>
""", unsafe_allow_html=True)

# Session state
if "contacts" not in st.session_state:
    st.session_state.contacts = {}

# Title
st.title("📱 Contacts")

# Menu (mobile-friendly)
menu = st.radio("", ["Add", "View", "Search"])

# ➕ Add
if menu == "Add":
    st.subheader("Add Contact")

    name = st.text_input("Name")
    number = st.text_input("Phone Number")

    if st.button("Save"):
        if name and number:
            st.session_state.contacts[name] = number
            st.success("Saved successfully")
        else:
            st.warning("Enter all fields")

# 📋 View
elif menu == "View":
    st.subheader("Contact List")

    if not st.session_state.contacts:
        st.info("No contacts available")
    else:
        for name, number in st.session_state.contacts.items():
            st.markdown(f"""
            <div class="card">
                <strong>{name}</strong><br>
                {number}
            </div>
            """, unsafe_allow_html=True)

# 🔍 Search
elif menu == "Search":
    st.subheader("Search Contact")

    search = st.text_input("Enter name")

    if st.button("Search"):
        if search in st.session_state.contacts:
            st.success(st.session_state.contacts[search])
        else:
            st.error("Contact not found")