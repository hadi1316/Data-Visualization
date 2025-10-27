import streamlit as st
st.set_page_config (page_title='CSV Data Alanlyzing Tool')
st.title('CSV Data Alanlyzing Tool.......')
st.subheader('I can help you in performing Data Analyzizi on CSV files')

#upload the invoices(csv file)
pdf=st.file_uploader("Upload csv file here", type=["csv"],accept_multiple_files=True)

submit=st.button("Analyz Data")
if submit:
    st.write("Response")
    