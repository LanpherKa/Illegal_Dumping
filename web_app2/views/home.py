import streamlit as st

st.title("Illegal Dumping Information")
st.write()
st.divider()

st.subheader("What is Illegal Dumping?")

col1, col2 = st.columns(2, gap = "large")
col1.write("Illegal dumping is when someone puts trash or other unwanted material in a place that is not meant for this use.")
col2.image("assets/dumping.jpg")
col2.write("This shows illegal dumping in Philadelphia")
col1.write("")
col1.subheader("Causes of Illegal dumping")

causes = [ "💠Construction Debris", "💠 Furniture", "💠 household appliances", "💠Auto-Related Items"]

col1.table(causes, border = False)

st.divider()
st.subheader("Illegal Dumping Dataset")