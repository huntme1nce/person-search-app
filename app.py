import streamlit as st
import urllib.parse

# Page configuration
st.set_page_config(page_title="ProSearch Accuracy Tool", page_icon="🔍")

st.title("🔍 Professional Search Tool")
st.markdown("Generate accurate Google X-Ray searches for LinkedIn profiles.")

# Sidebar instructions
with st.sidebar:
    st.header("How to use")
    st.write("1. Enter details below.")
    st.write("2. Click the generated link.")
    st.write("3. Google will filter only for LinkedIn profiles matching your criteria.")

# Input fields
col1, col2 = st.columns(2)
with col1:
    name = st.text_input("Person's Name", placeholder="e.g. John Doe")
    company = st.text_input("Company", placeholder="e.g. Google")
with col2:
    role = st.text_input("Job Title/Role", placeholder="e.g. Product Manager")
    location = st.text_input("Location (Optional)", placeholder="e.g. New York")

# Logic to build the query
if name or role or company:
    query_parts = []
    if name: query_parts.append(f'"{name}"')
    if role: query_parts.append(f'"{role}"')
    if company: query_parts.append(f'"{company}"')
    if location: query_parts.append(f'"{location}"')
    
    # Combine with Boolean AND and filter for LinkedIn profiles
    final_query = " AND ".join(query_parts) + " site:linkedin.com/in/"
    
    # URL Encoding
    search_url = f"https://www.google.com/search?q={urllib.parse.quote(final_query)}"
    
    st.divider()
    st.subheader("Your Accuracy Link:")
    st.info(f"Generated Query: `{final_query}`")
    
    # High-visibility button/link
    st.link_button("🚀 Open Search Results", search_url)
else:
    st.warning("Please enter at least one field to generate a search.")