from prompts import SYSTEM_PROMPT, create_email_prompt

email = "Please share the project report by tomorrow."

tone = "Professional"

prompt = create_email_prompt(email,tone)

print("SYSTEM PROMPT: ")
print(SYSTEM_PROMPT)

print("\nGENERATED USER PROMPT:")
print(prompt)