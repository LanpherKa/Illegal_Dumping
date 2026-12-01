import streamlit as st
import pandas as pd
import backend

st.title("Illegal Dumping Data")
st.divider()
data26 = backend.create_df("data/zip_2026.csv")
data25 = backend.create_df("data/zip_2025.csv")
data24 = backend.create_df("data/zip_2024.csv")
option = st.selectbox("Select Year", ["2026", "2025", "2024"], index=0)

col1, col2 = st.columns([2,1])


col1.subheader("Number of Illegal Dumping Reports by Zipcode for " + str(option))

if option == "2026":
    df = data26
    col1.write("IMPORTANT: Data for 2026 is incomplete.")
elif option == "2025":
    df = data25
else: 
    df = data24

max_val = df["count"].max()
max_zip = df["zipcode"].iloc[0]
min_val = df["count"].min()
range1 = max_val - min_val

col1.bar_chart(df, x = "zipcode", y="count", sort= "-count", horizontal = True)

with col2:
    with st.container(border=False, horizontal = True, horizontal_alignment="center"):
        st.title("")
        st.markdown(f"#### :blue[Metrics for {option}]")
        st.metric(f"Average for {option}"  , round(df["count"].mean()), border = True, width ="content")
        st.metric(f"Highest Zip is {max_zip}"  , round(max_val), border = True, width ="content")
        st.metric(f"Instance Range: {option}"  , round(range1), border = True, width ="content")

st.write()
with st.container(border=True):
    st.subheader("Insights: ")
    
    st.code(
        """
Looking at the last 3 years of data for each zip-code shows that the illegal dumping instances are not distributed evenly across the city. There are also zip-codes where illegal dumping seems to be a problem year after year like 19134 that has the most instances for 2024 and 2025. While 19134 is not the top in 2026, it is very close. 
        """,language=None, wrap_lines=True )
st.divider()
st.subheader("2026 Illegal Dumping Map")
map_co = backend.map_df("data/dumping_2026.csv")
st.map(map_co)