import streamlit as st

st.title("Resources")
st.divider()

col1, col2 = st.columns(2, gap = "large")

col1.subheader("Helpful Websites:")

col1.write("* Illegal Dumping Task Force")
col1.page_link("https://officeofcleanandgreen.org/illegaldumping/", label = "Task Force Website",icon="🔗" )
col1.write("")
col1.write("* Report Illegal Dumping")
col1.page_link("https://www.phila.gov/services/trash-recycling-city-upkeep/report-a-problem-with-trash-recycling-or-city-upkeep/report-illegal-dumping/", label = "Make a Report",icon="🔗" )
col1.write("")
col1.write("* Sanitaion Convenience Centers")
col1.page_link("https://www.phila.gov/services/trash-recycling-city-upkeep/find-a-sanitation-convenience-center-to-drop-off-trash-or-recycling/", label = "Find a Center",icon="🔗" )

col2.image("assets/love.jpg")
col2.write('"Philadelphia" by vic15 is licensed under CC BY 2.0. To view a copy of this license, visit https://creativecommons.org/licenses/by/2.0/?ref=openverse.')

st.divider()
st.subheader("Sources:")

st.write('"Illegal Dumping." United States Environmental Protection Agency, 17 Sept. 2026, www.epa.gov/large-scale-residential-demolition/illegal-dumping. Accessed 1 Dec. 2026.')
st.write("")
st.write('"Pennsylvania Littering and Illegal Dumping Laws." Keep PA Beautiful, Jan. 2023, www.keeppabeautiful.org/programs/illegal-dump-free-pa/pennsylvania-littering-and-illegal-dumping-laws/. Accessed 1 Dec. 2026.')

st.write("")
st.write('City of Philadelphia. "311 Service and Information Requests." OpenDataPhilly, opendataphilly.org/datasets/311-service-and-information-requests/. Accessed 1 Dec. 2026.')


st.divider()
st.subheader("Data Process")
st.write("""
This project was made as part of a class on data analysis with Python. I wanted to look at different aspects of illegal dumping in Philadelphia.
""")