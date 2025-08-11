# AWS Bedrock Chatbot with Streamlit

[![Apache License 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)

A conversational AI chatbot using AWS Bedrock's Claude model and Streamlit for the web interface.

## 📜 License
This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## 🚀 Features
- Claude model integration via AWS Bedrock
- Streamlit web interface
- Multi-language support
- Session history management

## 📋 Prerequisites
- AWS account with Bedrock access
- Python 3.9+
- Git

## Setup Instructions

### 1. IAM User Setup

1. **Create IAM User**:
   - Go to [IAM Console](https://console.aws.amazon.com/iam/)
   - Navigate to "Users" → "Create user"
   - Enter username (e.g., `bedrock-chatbot-user`)
   - Select "Provide user access to the AWS Management Console"
   - Choose "I want to create an IAM user"
   - Click "Next"

2. **Set Permissions**:
   - Attach existing policies directly
   - Add `AmazonBedrockFullAccess` policy
   - Add `CloudWatchLogsFullAccess` (optional for logging)
   - Click "Next" → "Create user"

3. **Create Access Keys**:
   - Select the created user
   - Go to "Security credentials" tab
   - Under "Access keys", click "Create access key"
   - Choose "Command Line Interface (CLI)"
   - Click "Create access key"
   - **Download the CSV file** with credentials

### 2. Configure AWS Bedrock

1. **Enable Model Access**:
   - Go to [AWS Bedrock Console](https://console.aws.amazon.com/bedrock/)
   - Navigate to "Model access" under "Foundation models"
   - Request access for "Claude" models
   - Wait for approval (usually takes a few minutes)

2. **Verify Available Models**:
```bash
   aws bedrock list-foundation-models --region us-east-1 \
     --query "modelSummaries[?byolSupported==\`false\`].modelId"# Bedrock Chatbot
```

3. **Create access keys and save credentials:**
    `aws iam create-access-key --user-name bedrock-chatbot-user`


### 3. Project Setup

1. **Clone Repository:**:
```bash
    git clone https://github.com/yourusername/bedrock-chatbot.git
    cd bedrock-chatbot
```

2. **Set AWS credentials (replace with your actual keys) in `bedrock-chatbot.py`**
```bash
os.environ["AWS_ACCESS_KEY_ID"] = "AWS_ACCESS_KEY_ID"  # Replace with your actual access key
os.environ["AWS_SECRET_ACCESS_KEY"] = "AWS_SECRET_ACCESS_KEY" # Replace with your actual secret key
os.environ["AWS_DEFAULT_REGION"] = "AWS_DEFAULT_REGION"
```

3. **Install Dependencies and Run the Application**
```bash
    python3 -m venv env
    source env/bin/activate
    pip install -r requirements.txt
    streamlit run bedrock-chatbot.py
```

4. **Access the Chatbot:**
    - The app will open in your default browser at `http://localhost:8501`