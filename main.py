import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ['OPEN_API_KEY']
st.header('PoemGen App')
st.divider()
prompt = st.text_input('Enter an Idea:', placeholder='Enter here..')
lang = st.radio("Language", ['Telugu', 'English', 'Hindi'])
is_clicked = st.button('Generate', type='primary', use_container_width=True)

from openai import OpenAI
client = OpenAI(api_key=api_key)

if is_clicked:
    with st.spinner("Thinking..."):
        response = client.responses.create(
            model="gpt-5.2",
            input="Write a short poem in " + lang + "use short sentences. use simple vocabulary. THE TOPIC IS" + prompt
        )

        st.write(response.output_text)
