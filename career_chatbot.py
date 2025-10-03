import streamlit as st

st.set_page_config(page_title="Career Chatbot", page_icon="🤖")

st.title("🤖 Career Guidance Chatbot")
st.write("Tell me about your education and career goal, and I’ll suggest a career path!")

education = st.text_input("Enter your qualification (e.g., BSc Computer Science, MBA, BCom):")
goal = st.text_input("Enter your career goal (e.g., Data Science, HR, Software Development):")

if st.button("Get Career Suggestion"):
    education = education.lower()
    goal = goal.lower()

    if "computer" in education or "bsc" in education:
        if "data" in goal:
            st.success("👉 **Suggested Path:** Data Analyst / Data Scientist\n\n📌 **Skills Needed:** Python, SQL, Statistics, Machine Learning")
        elif "software" in goal or "developer" in goal:
            st.success("👉 **Suggested Path:** Software Developer / Web Developer\n\n📌 **Skills Needed:** Python/Java, Web Development, Problem Solving")
        else:
            st.info("👉 You can explore IT-related careers like **Cloud, Cybersecurity, or AI.**")
    
    elif "mba" in education or "management" in education:
        if "hr" in goal:
            st.success("👉 **Suggested Path:** HR Manager / Talent Acquisition\n\n📌 **Skills Needed:** Communication, HR Tools, People Management")
        elif "finance" in goal:
            st.success("👉 **Suggested Path:** Financial Analyst / Investment Banker\n\n📌 **Skills Needed:** Excel, Financial Modeling, Business Analytics")
        else:
            st.info("👉 You can explore roles in **Marketing, Operations, or Consulting.**")
    
    else:
        st.warning("🤔 Sorry, I don’t have enough info for that path yet.\n\nBut you can always learn new skills on **Coursera, Udemy, or Kaggle!**")

st.write("---")
st.caption("✅ Thank you for using Career Guidance Chatbot!")
