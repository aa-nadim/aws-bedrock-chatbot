import boto3
import json
import os

# Set your AWS credentials directly
os.environ["AWS_ACCESS_KEY_ID"] = "AWS_ACCESS_KEY_ID"  # Replace with your actual access key
os.environ["AWS_SECRET_ACCESS_KEY"] = "AWS_SECRET_ACCESS_KEY"  # Replace with your actual secret key
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

# Create Bedrock client
bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

# Model ID for Claude v2 (supports on-demand)
model_id = "anthropic.claude-v2"

# Prepare the prompt in Claude's required format
prompt = """Human: You are a helpful AI assistant. Respond in English.
Question: Who is Abdul Awal Nadim? what is capital of Bangladesh?

Assistant:
"""

# Format the request body
body = json.dumps({
    "prompt": prompt,
    "max_tokens_to_sample": 2000,
    "temperature": 0.9,
    "top_p": 0.9
})

# Invoke the model
try:
    response = bedrock.invoke_model(
        modelId=model_id,
        body=body
    )
    
    # Parse the response
    response_body = json.loads(response['body'].read())
    reply = response_body['completion']
    print(reply)

except Exception as e:
    print(f"Error: {str(e)}")
    print("\nTroubleshooting steps:")
    print("1. Verify your AWS credentials are correct")
    print("2. Ensure you've requested access to Claude in AWS Bedrock console")
    print("3. Check your region is 'us-east-1'")
    print("4. Confirm your IAM user has 'bedrock:InvokeModel' permission")