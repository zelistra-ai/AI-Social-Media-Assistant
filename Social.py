import streamlit as st

st.title("AI Social Media Content Assistant")

industry = st.text_input("Enter Industry")

platform = st.selectbox(
    "Select Platform",
    ["Instagram", "Facebook", "LinkedIn", "YouTube"]
)

tone = st.selectbox(
    "Select Tone",
    ["Professional", "Luxury", "Cinematic", "Casual"]
)

if st.button("Generate"):

    st.subheader("Caption")
    st.write(f"{industry} excellence crafted with a {tone.lower()} touch for {platform}.")

    st.subheader("Hashtags")
    st.write(f"#{industry} #{tone} #{platform}")

    st.subheader("CTA")
    st.write("Contact us today!")

    st.subheader("Content Idea")
    st.write(f"Create a {tone.lower()} behind-the-scenes reel.")