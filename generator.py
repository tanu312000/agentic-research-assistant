import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class ResponseGenerator:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def generate(self, query, context):
        prompt = f"""
        You are an intelligent research assistant.
        
        User Query:
        {query}
        
        Context (from local vectorstore + websearch):
        {context}
        
        Provide a clear,correct,technically accurate answer.
        
        """

        completion = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role":"user", "content":prompt}
            ]
        )
        return completion.choices[0].message.content

# if __name__ == "__main__":
#     rg = ResponseGenerator()
#     answer = rg.generate(
#         "What is RAG?",
#         "Retrieval Augmented Geneartion helps models use external knowledge."
#     )
#     print("Model Response")
#     print(answer)