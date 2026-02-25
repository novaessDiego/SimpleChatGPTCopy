import streamlit as st
from openai import OpenAI
st.title("StreamlitGPT")

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

if "openeai_model" not in st.session_state:
    st.session_state.openeai_model = "gpt-3.5-turbo"
    
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
if prompt := st.chat_input("What is on your mind?"):
    instructions = """
        Responda as perguntas de forma clara e objetiva, 
        utilizando exemplos práticos quando necessário. Evite respostas longas e complexas, e seja direto ao ponto.
    """

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model=st.session_state.openeai_model,
            messages=[
                {"role": "user", "content": prompt},
                {"role": "system", "content": instructions}
            ],
            stream=True
        )
        response = st.write_stream(stream)
    st.session_state.messages.append({"role": "assistant", "content": response})