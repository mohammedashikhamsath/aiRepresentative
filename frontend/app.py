import streamlit as st
import requests

# Backend API URL
API_URL = "http://localhost:8000/chat"

def main():
    st.set_page_config(page_title="AI Chatbot", page_icon="🤖")

    st.title("🤖 AI Chatbot Assistant")
    st.write("Ask me anything! I'm powered by Python and OpenAI.")

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("What is your question?"):
        # Display user message in chat message container
        st.chat_message("user").markdown(prompt)
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Send request to backend
        try:
            with st.spinner("Thinking..."):
                response = requests.post(API_URL, json={"query": prompt})
                
                if response.status_code == 200:
                    answer = response.json().get("response", "No response from backend.")
                else:
                    answer = f"Error: {response.status_code} - {response.text}"
                
                # Display assistant response in chat message container
                with st.chat_message("assistant"):
                    st.markdown(answer)
                
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": answer})

        except requests.exceptions.ConnectionError:
            st.error("Could not connect to the backend. Is it running?")

if __name__ == "__main__":
    main()
