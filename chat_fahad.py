import streamlit as st
import ollama

# إعدادات واجهة فهد
st.set_page_config(page_title="Fahad AI Bot", page_icon="🤖")
st.title("🤖 شات فهد الذكي")
st.markdown("---")

# تخزين المحادثة عشان ما تضيع
if "messages" not in st.session_state:
    st.session_state.messages = []

# عرض الرسائل السابقة
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# استقبال كلام فهد
if prompt := st.chat_input("سولف مع ذكاءك الاصطناعي هنا..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # طلب الرد من Llama 3
    with st.chat_message("assistant"):
        response = ollama.chat(model='llama3', messages=[
            {'role': m['role'], 'content': m['content']}
            for m in st.session_state.messages
        ])
        full_response = response['message']['content']
        st.markdown(full_response)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response})