import dspy
import json
import os
from dspy import Example
from dotenv import load_dotenv

load_dotenv()


def init_ollama_model():
    ollama_url = os.getenv('OLLAMA_URL', 'http://localhost:11434/v1')
    mistral_model = dspy.OpenAI(api_base=ollama_url.rstrip('/') + '/', api_key='ollama', 
                               model='mistral:7b-instruct-v0.2-q6_K', stop='\n\n', model_type='chat', temperature=0.2)
    dspy.settings.configure(lm=mistral_model, trace=[])
    return mistral_model

def init_bedrock_model():
    bedrock = dspy.Bedrock(region_name="eu-west-3")
    lm = dspy.AWSMistral(bedrock, "mistral.mistral-7b-instruct-v0:2", stop='\n\n', temperature=0.3, model_type='chat')
    dspy.settings.configure(lm=lm, trace=[])
    return lm

def init_openai_model():
    openai_model = dspy.OpenAI(model='gpt-4o', temperature=0.2)
    dspy.settings.configure(lm=openai_model, trace=[])
    return openai_model

def get_bedrock_config():
    bedrock = dspy.Bedrock(region_name="eu-west-3")
    lm = dspy.AWSMistral(bedrock, "mistral.mistral-7b-instruct-v0:2", stop='\n\n', temperature=0.3)
    return lm

def get_mistral_config():
    ollama_url = os.getenv('OLLAMA_URL', 'http://localhost:11434/v1')
    mistral_model = dspy.OpenAI(api_base=ollama_url.rstrip('/') + '/', api_key='ollama', 
                               model='mistral:7b-instruct-v0.2-q6_K', stop='\n\n', model_type='chat')
    return mistral_model

def get_openai_config():
    api_key = os.getenv('OPENAI_API_KEY')
    return dspy.OpenAI(model='gpt-4o', api_base='https://api.openai.com/v1/', api_key=api_key)

def import_json(filename):
    print(filename)
    with open(filename, 'r') as f:
        data = json.load(f)
    return data

def create_examples(data, inputs):
    output = []
    for example in data:
        output.append(Example(base=example).with_inputs(*inputs))
    return output
    

# Given the following attributes of a product
# 47,44,45,40,38,L,One size,W12,W3,W9.5,XL,XXL
# which belong to the category
# Safety > Personal Protection & Clothing > Clothing & Workwear > Arc Flash, Heat Resistant, & Welding ClothingSafety Overshoes

#Can you provide these attributes in a logical order . Respond back with only the attributes
