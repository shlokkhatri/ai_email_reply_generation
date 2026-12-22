import os 
from dotenv import load_dotenv
from groq import Groq

from prompts import SYSTEM_PROMPT, create_email_prompt

load_dotenv()

client = Groq(
    api_key = os.getenv("GROQ_API_KEY")
)

MODEL = os.getenv("GROQ_MODEL")

def generate_email_reply(email_content,tone):

    try:

        user_prompt = create_email_prompt(
            email_content,
            tone
        )

        response = client.chat.completions.create(
            model = MODEL,
            messages  =[
                {
                    "role" : "system",
                    "content" : SYSTEM_PROMPT
                },
                {
                    "role" : "user",
                    "content" : user_prompt
                }
            ],
            temperature = 0.7,
            max_tokens = 300
        )

        reply = response.choices[0].message.content

        return reply.strip()

    except Exception as e:
        return f"Error generating email reply : {str(e)}"


def generate_multiple_replies(email_content, selected_tones):

    replies = {}

    for tone in selected_tones:

        reply = generate_email_reply(
            email_content,
            tone
        )

        replies[tone] = reply

    return replies
