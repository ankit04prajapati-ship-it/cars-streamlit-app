import streamlit as st

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Ankit AI Portfolio",
    page_icon="🤖",
    layout="wide"
)

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("🤖 AI Portfolio")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "👨 About",
        "🛠 Skills",
        "📊 Statistics",
        "🤖 AI Projects",
        "🏆 Certificates",
        "📞 Contact"
    ]
)

st.sidebar.markdown("---")

st.sidebar.success("🎓 B.Tech AI & ML Student")
st.sidebar.info("💻 Python | ML | Data Science")

st.sidebar.markdown("---")
st.sidebar.write("Made with ❤️ using Streamlit")

# ---------------- HOME ---------------- #

if page == "🏠 Home":

    col1, col2 = st.columns([1,2])

    with col1:
        st.image(
            "https://avatars.githubusercontent.com/u/9919?s=280&v=4",
            width=220
        )

    with col2:

        st.title("👋 Hi, I'm Ankit Prajapati")

        st.subheader("Artificial Intelligence & Machine Learning Student")

        st.write("""
Welcome to my AI Portfolio.

I love building

✅ Machine Learning Projects

✅ Data Analysis Dashboards

✅ Streamlit Applications

✅ Backend Applications
""")

    st.divider()

    m1,m2,m3,m4 = st.columns(4)

    m1.metric("Projects","10+")
    m2.metric("Certificates","8")
    m3.metric("Learning","AI/ML")
    m4.metric("Experience","Fresher")

    st.divider()

    st.header("🚀 Career Objective")

    st.write("""
Passionate AI & Machine Learning student looking for Internship
and Placement opportunities.

Interested in solving real-world problems using Artificial Intelligence,
Machine Learning and Data Science.
""")

    st.divider()

    st.subheader("🔥 Current Learning")

    left,right = st.columns(2)

    with left:

        st.success("Python")

        st.success("NumPy")

        st.success("Pandas")

        st.success("Matplotlib")

    with right:

        st.success("Scikit-learn")

        st.success("SQL")

        st.success("Streamlit")

        st.success("FastAPI")

# ---------------- ABOUT ---------------- #

elif page == "👨 About":

    st.title("👨 About Me")

    st.write("""
Hello!

My name is Ankit Prajapati.

Currently pursuing B.Tech in Artificial Intelligence
and Machine Learning.

I enjoy building Machine Learning models,
Data Analysis dashboards and AI applications.
""")

    st.divider()

    st.subheader("🎓 Education")

    st.table({
        "Course":[
            "B.Tech AI & ML",
            "12th",
            "10th"
        ],

        "Status":[
            "Pursuing",
            "Completed",
            "Completed"
        ]
    })

    st.divider()

    st.subheader("🎯 Interests")

    c1,c2,c3 = st.columns(3)

    c1.info("Machine Learning")

    c2.info("Data Science")

    c3.info("Backend Development")
# ---------------- SKILLS ---------------- #

elif page == "🛠 Skills":

    st.title("🛠 Technical Skills")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.subheader("Programming")

        st.write("Python")
        st.progress(90)

        st.write("SQL")
        st.progress(75)

        st.write("C")
        st.progress(60)

    with c2:

        st.subheader("Libraries")

        st.write("NumPy")
        st.progress(90)

        st.write("Pandas")
        st.progress(90)

        st.write("Matplotlib")
        st.progress(80)

        st.write("Seaborn")
        st.progress(70)

    with c3:

        st.subheader("AI / ML")

        st.write("Scikit-learn")
        st.progress(85)

        st.write("Machine Learning")
        st.progress(80)

        st.write("Data Analysis")
        st.progress(85)

        st.write("Streamlit")
        st.progress(90)

    st.divider()

    st.header("📌 Tools")

    col1, col2, col3, col4 = st.columns(4)

    col1.success("VS Code")
    col2.success("Git")
    col3.success("GitHub")
    col4.success("Jupyter")


# ---------------- STATISTICS ---------------- #

elif page == "📊 Statistics":

    st.title("📊 Portfolio Statistics")

    a, b, c, d = st.columns(4)

    a.metric("Projects", "10+")
    b.metric("Certificates", "8")
    c.metric("GitHub Repositories", "15")
    d.metric("Experience", "Fresher")

    st.divider()

    st.subheader("Learning Progress")

    st.write("Python")
    st.progress(90)

    st.write("Machine Learning")
    st.progress(80)

    st.write("Data Analysis")
    st.progress(85)

    st.write("Deep Learning")
    st.progress(60)

    st.write("Backend Development")
    st.progress(65)

    st.success("🚀 Learning New Technologies Every Day")


# ---------------- AI PROJECTS ---------------- #

elif page == "🤖 AI Projects":

    st.title("🤖 AI & Machine Learning Projects")

    with st.expander("🚗 Car Price Prediction"):

        st.write("""
Predict used car prices using Machine Learning.
""")

        st.write("### Tech Stack")

        st.write("""
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
""")

        st.info("Live Demo will be added in future.")

    with st.expander("🏠 House Price Prediction"):

        st.write("""
Predict house prices using Regression Models.
""")

        st.write("### Tech Stack")

        st.write("""
- Python
- Machine Learning
- Streamlit
""")

    with st.expander("📧 Spam Email Detection"):

        st.write("""
Detect Spam and Ham Emails.
""")

        st.write("""
- NLP
- Scikit-learn
- Streamlit
""")

    with st.expander("📰 Fake News Detection"):

        st.write("""
Detect Fake News using NLP.
""")

        st.write("""
- NLP
- TF-IDF
- Logistic Regression
""")

    with st.expander("🎬 Movie Recommendation System"):

        st.write("""
Recommend Movies based on user interest.
""")

        st.write("""
- Recommendation System
- Cosine Similarity
- Pandas
""")

    st.divider()

    st.success("✅ More Projects Coming Soon...")
# ---------------- SKILLS ---------------- #

elif page == "🛠 Skills":

    st.title("🛠 Technical Skills")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.subheader("Programming")

        st.write("Python")
        st.progress(90)

        st.write("SQL")
        st.progress(75)

        st.write("C")
        st.progress(60)

    with c2:

        st.subheader("Libraries")

        st.write("NumPy")
        st.progress(90)

        st.write("Pandas")
        st.progress(90)

        st.write("Matplotlib")
        st.progress(80)

        st.write("Seaborn")
        st.progress(70)

    with c3:

        st.subheader("AI / ML")

        st.write("Scikit-learn")
        st.progress(85)

        st.write("Machine Learning")
        st.progress(80)

        st.write("Data Analysis")
        st.progress(85)

        st.write("Streamlit")
        st.progress(90)

    st.divider()

    st.header("📌 Tools")

    col1, col2, col3, col4 = st.columns(4)

    col1.success("VS Code")
    col2.success("Git")
    col3.success("GitHub")
    col4.success("Jupyter")


# ---------------- STATISTICS ---------------- #

elif page == "📊 Statistics":

    st.title("📊 Portfolio Statistics")

    a, b, c, d = st.columns(4)

    a.metric("Projects", "10+")
    b.metric("Certificates", "8")
    c.metric("GitHub Repositories", "15")
    d.metric("Experience", "Fresher")

    st.divider()

    st.subheader("Learning Progress")

    st.write("Python")
    st.progress(90)

    st.write("Machine Learning")
    st.progress(80)

    st.write("Data Analysis")
    st.progress(85)

    st.write("Deep Learning")
    st.progress(60)

    st.write("Backend Development")
    st.progress(65)

    st.success("🚀 Learning New Technologies Every Day")


# ---------------- AI PROJECTS ---------------- #

elif page == "🤖 AI Projects":

    st.title("🤖 AI & Machine Learning Projects")

    with st.expander("🚗 Car Price Prediction"):

        st.write("""
Predict used car prices using Machine Learning.
""")

        st.write("### Tech Stack")

        st.write("""
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
""")

        st.info("Live Demo will be added in future.")

    with st.expander("🏠 House Price Prediction"):

        st.write("""
Predict house prices using Regression Models.
""")

        st.write("### Tech Stack")

        st.write("""
- Python
- Machine Learning
- Streamlit
""")

    with st.expander("📧 Spam Email Detection"):

        st.write("""
Detect Spam and Ham Emails.
""")

        st.write("""
- NLP
- Scikit-learn
- Streamlit
""")

    with st.expander("📰 Fake News Detection"):

        st.write("""
Detect Fake News using NLP.
""")

        st.write("""
- NLP
- TF-IDF
- Logistic Regression
""")

    with st.expander("🎬 Movie Recommendation System"):

        st.write("""
Recommend Movies based on user interest.
""")

        st.write("""
- Recommendation System
- Cosine Similarity
- Pandas
""")

    st.divider()

    st.success("✅ More Projects Coming Soon...")
# ---------------- CERTIFICATES ---------------- #

elif page == "🏆 Certificates":

    st.title("🏆 My Certificates")

    st.write("Click on any certificate to view it.")

    with st.expander("🐍 Python Certificate"):

        try:
            st.image(
                "certificates/python.png",
                use_container_width=True
            )

        except:
            st.warning("python.png not found")

    with st.expander("🤖 Machine Learning Certificate"):

        try:
            st.image(
                "certificates/ml.png",
                use_container_width=True
            )

        except:
            st.warning("ml.png not found")

    with st.expander("🗄 SQL Certificate"):

        try:
            st.image(
                "certificates/sql.png",
                use_container_width=True
            )

        except:
            st.warning("sql.png not found")

    with st.expander("💻 Tally Certificate"):

        try:
            st.image(
                "certificates/tally.png",
                use_container_width=True
            )

        except:
            st.warning("tally.png not found")

    st.success("🎉 Add more certificates anytime.")


# ---------------- CONTACT ---------------- #

elif page == "📞 Contact":

    st.title("📞 Contact Me")

    st.write("Feel free to connect with me.")

    st.divider()

    col1,col2=st.columns(2)

    with col1:

        st.subheader("📧 Email")

        st.code("yourmail@gmail.com")

        st.subheader("📱 Phone")

        st.code("+91 XXXXX XXXXX")

        st.subheader("📍 Location")

        st.info("Bhopal, Madhya Pradesh")

    with col2:

        st.subheader("🌐 GitHub")

        st.link_button(
            "Open GitHub",
            "https://github.com/"
        )

        st.subheader("💼 LinkedIn")

        st.link_button(
            "Open LinkedIn",
            "https://linkedin.com/"
        )

        st.subheader("🧑‍💻 LeetCode")

        st.link_button(
            "Open LeetCode",
            "https://leetcode.com/"
        )

    st.divider()

    st.subheader("📩 Send Message")

    name = st.text_input("Your Name")

    email = st.text_input("Your Email")

    message = st.text_area("Message")

    if st.button("Send"):

        if name and email and message:

            st.success(
                "✅ Thank you! Your message has been submitted."
            )

        else:

            st.error("Please fill all fields.")

    st.divider()

    st.markdown("## 🚀 My Goal")

    st.info("""
Become an AI Engineer and build real-world
Machine Learning applications.
""")

    st.divider()

    st.caption("Made with ❤️ using Streamlit by Ankit Prajapati")