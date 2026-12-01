import streamlit as st
import pandas as pd

st.set_page_config(page_title="Illegal Dumping in Philadelphia", layout="wide")

#link views on other python scripts
home = st.Page("views/home.py", title="Home", icon="🏠", default=True)
data = st.Page("views/data.py", title="Data Analytics", icon="📊")
resources = st.Page("views/resources.py", title="Resources", icon="🔖")

#navigation bar
pg = st.navigation([home, data, resources])

#run the pages
pg.run()

