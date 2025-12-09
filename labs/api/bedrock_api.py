import json
import boto3

session = boto3.Session()

bedrock = session.client(service_name='bedrock-runtime') #creates a Bedrock client



bedrock_model_id = "us.amazon.nova-lite-v1:0" #set the foundation model

prompt = "What is the largest city in New Hampshire?" #the prompt to send to the model

messages = [
    {
        "role": "user",
        "content": [
            {"text": prompt}
        ]
    }
]

body = json.dumps({
    "schemaVersion": "messages-v1",
    "messages": messages,
    "inferenceConfig": {
        "maxTokens": 1024,
        "topP": 0.5,
        "topK": 20,
        "temperature": 0.0
    }
}) #build the request payload

