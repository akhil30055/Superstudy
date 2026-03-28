
import streamlit as st
import random
import time
from datetime import datetime

st.set_page_config(page_title="SSC Super App", layout="wide")

# Sidebar (Spotify-like navigation)
st.sidebar.title("🎧 SSC Super App")
page = st.sidebar.radio("Menu", [
"Home",
"Daily Quiz",
"Calculation Practice",
"Vocabulary",
"Daily News",
"Notifications",
"Study Partner",
"Community Chat",
"Study Mode"
])

# ---------- HOME ----------
if page=="Home":
    st.title("🚀 SSC Super App")
    st.write("All-in-one platform for SSC aspirants")

# ---------- DAILY QUIZ ----------
elif page=="Daily Quiz":
    st.title("📚 Daily Quiz")
    questions=[
    {"q":"Capital of India?","opt":["Delhi","Mumbai","Kolkata"],"ans":"Delhi"},
    {"q":"2+2×2?","opt":["6","8","4"],"ans":"6"},
    {"q":"Who discovered gravity?","opt":["Newton","Einstein","Tesla"],"ans":"Newton"}
    ]
    score=0
    answers=[]
    for i,q in enumerate(questions):
        st.write(q["q"])
        ans=st.radio("Select",q["opt"],key=i)
        answers.append(ans)

    if st.button("Submit"):
        for i,q in enumerate(questions):
            if answers[i]==q["ans"]:
                score+=1
        st.success(f"Score: {score}/{len(questions)}")

# ---------- CALCULATION ----------
elif page=="Calculation Practice":
    st.title("⚡ Daily Calculation Practice")
    ops=["+","-","*","/"]
    op=st.selectbox("Choose Operation",ops)

    questions=[]
    for i in range(5):
        a=random.randint(1000,9999)
        b=random.randint(1000,9999)
        if op=="/":
            b=random.randint(2,99)
            a=a*b
        questions.append((a,b))

    answers=[]
    for i,(a,b) in enumerate(questions):
        ans=st.text_input(f"{a} {op} {b} =",key=f"calc{i}")
        answers.append(ans)

    if st.button("Check Answers"):
        score=0
        for (a,b),ans in zip(questions,answers):
            try:
                if op=="+" and int(ans)==a+b: score+=1
                if op=="-" and int(ans)==a-b: score+=1
                if op=="*" and int(ans)==a*b: score+=1
                if op=="/" and int(ans)==a//b: score+=1
            except:
                pass
        st.success(f"Score: {score}/5")

# ---------- VOCAB ----------
elif page=="Vocabulary":
    st.title("📖 English Vocabulary (PYQ)")
    words=[
    {"word":"Obsolete","meaning":"Outdated"},
    {"word":"Prudent","meaning":"Wise"},
    {"word":"Candid","meaning":"Honest"}
    ]
    for w in words:
        st.write(f"**{w['word']}** - {w['meaning']}")

# ---------- NEWS ----------
elif page=="Daily News":
    st.title("📰 Daily News (Free Sources)")
    st.write("Visit free sources like:")
    st.write("- PIB")
    st.write("- The Hindu (Editorial)")
    st.write("- Indian Express")

# ---------- NOTIFICATIONS ----------
elif page=="Notifications":
    st.title("📢 Upcoming Notifications")
    st.write("Fetching basic static updates")
    st.write("- SSC CGL Notification Expected: June")
    st.write("- SSC CHSL Notification Expected: May")

# ---------- STUDY PARTNER ----------
elif page=="Study Partner":
    st.title("🤝 Find Study Partner")

    name=st.text_input("Name")
    exam=st.text_input("Exam")
    weak=st.text_input("Weak Areas")
    strong=st.text_input("Strong Areas")

    if st.button("Save Profile"):
        st.session_state["profile"]={
            "name":name,
            "exam":exam,
            "weak":weak,
            "strong":strong
        }
        st.success("Profile Saved")

    if st.button("Find Partner"):
        if "profile" in st.session_state:
            st.write(st.session_state["profile"])

# ---------- CHAT ----------
elif page=="Community Chat":
    st.title("💬 Community Chat")
    msg=st.text_input("Enter Message")
    if st.button("Send"):
        st.write("You:",msg)

# ---------- STUDY MODE ----------
elif page=="Study Mode":
    st.title("⏱️ Study Mode Timer")

    if "start_time" not in st.session_state:
        st.session_state.start_time=None

    if st.button("Start Study"):
        st.session_state.start_time=time.time()

    if st.button("Stop Study"):
        if st.session_state.start_time:
            duration=time.time()-st.session_state.start_time
            st.success(f"Study Time: {duration/60:.2f} minutes")
            st.session_state.start_time=None
