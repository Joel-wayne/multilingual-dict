import streamlit as st
# page title
st.set_page_config(page_title="dictionary app", layout="centered")

st.title("simple dictionary app")

# dictionary data
dictionary = {
    'water': 'ama',
    'food': 'unyi',
    'house': 'uno',
    'sun': 'ane',
    'moon': 'ogwu',
    'fire': 'oji',
    'child': 'omaye',
    'man': 'one',
    'woman': 'ayegwu',
    'name': 'eta',
    'market': 'ebo',
    'road': 'oji icha',
    'tree': 'eko',
    'money': 'ego',
    'friend': 'omaye mi',
    'school': 'ugbono',
    'book': 'ikpamaji',
    'love': 'ufo'
    'come' 'bi',
    'go': 'lo',
}

#search box
word = st.text_input("enter an english word:")

#search button
if st.button("search") :
    if word.lower() in dictionary:
        st.success(f"meaning: {dictionary[word.lower()]}")
    else:
        st.error("word not found in dictionary")
