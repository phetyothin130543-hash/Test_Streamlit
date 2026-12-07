import streamlit as st

st.title ("Getting Started with Streamlit")
code = '''print ("Hello World")'''
show_btn = st.button("show code")

if show_btn :
    st.code(code, language = 'python' )
    import streamlit as st

st.title("My First Streamlit App")

st.write("Hello World!")

st.success("My first GitHub project!")