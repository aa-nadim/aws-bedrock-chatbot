from langchain_aws import BedrockLLM  # Importing the BedrockLLM class
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_community.llms import Bedrock
from langchain.chains import LLMChain
import boto3
import os
import streamlit as st

# Set AWS credentials (replace with your actual keys)
os.environ["AWS_ACCESS_KEY_ID"] = "AWS_ACCESS_KEY_ID"  # Replace with your actual access key
os.environ["AWS_SECRET_ACCESS_KEY"] = "AWS_SECRET_ACCESS_KEY" # Replace with your actual secret key
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

# Initialize Bedrock client
bedrock_client = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

# Model ID for Claude v2 (supports on-demand)
modelID = "anthropic.claude-v2"

# Initialize LLM with updated class
llm = BedrockLLM(
    client=bedrock_client,
    model_id=modelID,
    model_kwargs={
        "max_tokens_to_sample": 2000,
        "temperature": 0.9,
        "top_p": 0.9
    }
)

def my_chatbot(language, freeform_text):
    # Proper Claude prompt template
    prompt = PromptTemplate(
        input_variables=["language", "freeform_text"],
        template="""
        \n\nHuman: You are a helpful AI assistant. Respond in {language}.
        User Question: {freeform_text}

        Assistant:
        """
    )

    bedrock_chain = LLMChain(llm=llm, prompt=prompt)
    
    response = bedrock_chain.invoke({
        'language': language,
        'freeform_text': freeform_text
    })
    
    return response

# Streamlit UI
def main():
    st.title("Bedrock Chatbot")
    
    # Initialize session state
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    # Sidebar controls
    language = st.sidebar.selectbox("Language", ["English", "Bengali", "French"])
    user_input = st.sidebar.text_area("Your question:", max_chars=200)
    
    # Main chat area
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Process input
    if user_input and st.sidebar.button("Send"):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Get response
        response = my_chatbot(language, user_input)
        bot_response = response['text']
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": bot_response})
        
        # Rerun to update the display
        st.rerun()

if __name__ == "__main__":
    main()