from google import genai
from google.genai import types
from config import Config

class GeminiService:
    def __init__(self):
        self.client = genai.Client(api_key=Config.GEMINI_API_KEY)

    def get_embedding(self, text, input_type="document"):
        task = "RETRIEVAL_DOCUMENT" if input_type == "document" else "RETRIEVAL_QUERY"
        result = self.client.models.embed_content(
            model=Config.EMBEDDING_MODEL,
            contents=text,
            config=types.EmbedContentConfig(task_type=task)
        )
        return result.embeddings[0].values

    def generate_answer(self, prompt, context):
        full_prompt = f"Use the below context to answer the question.\n{context}\nQuestion: {prompt}"
        response = self.client.models.generate_content(
            model=Config.CHAT_MODEL,
            contents=full_prompt,
            config=types.GenerateContentConfig(
                system_instruction="You are a helpful assistant."
            )
        )
        return response.text