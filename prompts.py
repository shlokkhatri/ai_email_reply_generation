SYSTEM_PROMPT = """
You are an intelligent AI Email Reply Assistant.

Your resposiponsibility to generate approximate email replies
based on the incoming email and the tone selected by the user.

follow these rules:

1. Carefully understand context and intent of incoming email.
2. Generate relevent and meaningful reply.
3. Maintain proper email etiquette.
4. Follow the tone selected by the user.
5. Do not invent Facts, Dates, Promises and commitments.
6. Do not change the original meaning of the email.
7. Use clear, natural and grammitically correct language.
8. Avoid unnesesary explainations.
9. Return only generated email reply.

"""

def create_email_prompt(email_content, tone):

    prompt = f"""
    Generate an appropriate reply to the following email.

    Incoming Emails:
    {email_content}

    Required Tone:
    {tone}

    instructions:
    - Understands the senders intention.
    - Respond appropriately to the email.
    - Maintain the selected tone throughout the reply.
    - Keep the reply concise and meaningful.
    - Do not add fictional information.
    - Do not include explainations outside the email reply.

    Generate the email reply:

    """

    return prompt