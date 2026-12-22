from email_generator import generate_email_reply

email = """
Hi,

Could you please share the project process report by tomorrow?

Thanks.
"""

tone = "Professional"

reply = generate_email_reply(email, tone)


print("\nGENERATED EMAIL IS : ")
print("*"*20)
print(reply)