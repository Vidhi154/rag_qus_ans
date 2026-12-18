# import os
# from dotenv import load_dotenv
# import google.generativeai as genai



# load_dotenv()

# # api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
# # model = None
# # import google.generativeai as genai

# genai.configure(api_key="GEMINI_API_KEY")

# model = genai.GenerativeModel("gemini-2.0-flash")

# response = model.generate_content("Hello")

# print(response.text)
# # if api_key:
# #     try:
# #         genai.configure(api_key=api_key)
# #         model = genai.GenerativeModel("gemini-2.0-flash")
# #     except Exception:
# #         model = None


# def _fallback_answer(question, context):
#     if isinstance(context, list):
#         context_text = "\n\n".join([item for item in context if item])
#     else:
#         context_text = str(context or "")

#     if not context_text.strip():
#         return "I could not find enough context in the document to answer that question."

#     first_chunk = context_text.strip().splitlines()[0][:700]
#     return (
#         "Gemini is currently rate-limited or unavailable, so I’m returning the closest available context:\n"
#         f"{first_chunk}"
#     )


# def generate_answer(question, context):
#     # if not api_key or model is None:
#     #     return "No Gemini API key found. Set GEMINI_API_KEY or GOOGLE_API_KEY in your environment."

#     prompt = f"""
# You are a helpful AI assistant.

# Use ONLY the context provided below to answer the question.

# If the answer is not present in the context, reply:
# "I couldn't find that information in the provided document."

# Context:
# {context}

# Question:
# {question}

# Answer:
# """

#     try:
#         response = model.generate_content(prompt)
#         return getattr(response, "text", str(response))
#     except Exception as exc:
#         error_text = str(exc).lower()
#         if any(token in error_text for token in ["429", "quota", "limit", "rate", "resource", "capacity"]):
#             return _fallback_answer(question, context)
#         return f"Failed to generate answer: {exc}"
    
import os

from dotenv import load_dotenv
from google import genai
# import google.generativeai as genai


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=api_key)
MODEL = "gemini-3.5-flash-lite"


def generate_answer(question, context):
    if isinstance(context, list):
        context = "\n\n".join(context)

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided context.

Rules:
1. Do not use outside knowledge.
2. If the answer is not present in the context, reply:
"I couldn't find that information in the provided document."
3. Keep answers clear and concise.

Context:
{context}

Question:
{question}

Answer:
"""

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
        )
        return response.text
    except Exception as exc:
        return f"Failed to generate answer: {exc}"