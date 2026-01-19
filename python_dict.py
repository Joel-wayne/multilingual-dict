import streamlit as st
st.title("simple dictionary app")

#dictionary data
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
if st.button("search") :
    if word.lower() in dictionary: # pyright: ignore[reportUndefinedVariable]
        st.success(f"meaning: {dictionary[word.lower()]}") # pyright: ignore[reportUndefinedVariable]
    else:
        st.error("word not found in dictionary")
