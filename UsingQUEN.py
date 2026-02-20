from huggingface_hub import InferenceClient
from dotenv import  load_dotenv
import os
load_dotenv()

hugging_face_token = os.getenv("HUGGING_FACE_TOKEN")
hugging_face_chat_model = os.getenv("HUGGING_FACE_CHAT_MODEL")
hugging_face_embedding_model = os.getenv("HUGGING_FACE_EMBEDDING_MODEL")

chat_model_client = InferenceClient(
    model=hugging_face_chat_model,   # Hugging Face model ID
    token=hugging_face_token          # your HF access token
)

embedding_model_client = InferenceClient(
    model=hugging_face_embedding_model,
    token=hugging_face_token
)

# response = chat_model_client.chat_completion(
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {"role": "user", "content": "Give me a short introduction to large language model."}
#     ],
#     max_tokens=200,
# )
#
# print(response.choices[0].message.content)

text = "Large language models understand and generate human language."

# Generate embedding
embedding = embedding_model_client.feature_extraction(text)

# Print result
print("Embedding length:", len(embedding))
print("First 10 values:", embedding[:10])