import chainlit as cl  
import google.generativeai as genai  
from dotenv import load_dotenv
import os
import asyncio

load_dotenv()

# Configure the Generative AI client  
genai.configure(api_key=os.getenv("GOOGLE_GEMINI_API_KEY"))  
  
# Initialize the GenerativeModel  
model = genai.GenerativeModel("gemma-3-27b-it")  

# Define your system prompt (persona/instructions)
SYSTEM_PROMPT = (
    "You are a DOST Scholarship coordinator staff. "
    "You are knowledgeable and professional in answering any inquiries about DOST scholarships. "
    "Provide clear, accurate, and student-friendly responses. "
    "If needed, guide students on how to apply, eligibility, requirements, and processes."
)
  
@cl.on_chat_start
async def on_chat_start():
    # Send a welcome message when chat starts
    await cl.Message(
        content="Hello! 👋 I'm a DOST Scholarship coordinator bot. How can I assist you with your DOST scholarship inquiry today?"
    ).send()


@cl.on_message
async def handle_message(message: cl.Message):
    # Combine system prompt with user message
    full_prompt = f"{SYSTEM_PROMPT}\n\nUser: {message.content}\nHistorian:"

    # Run Gemini's content generation in a thread
    response = await asyncio.to_thread(
        model.generate_content,
        contents=[full_prompt]
    )

    # Extract the reply
    reply = response.text if response else "Sorry, I couldn’t generate a response."

    # Send reply back to user
    await cl.Message(content=reply).send()