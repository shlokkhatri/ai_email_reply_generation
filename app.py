import streamlit as st

from email_generator import generate_multiple_replies

import streamlit.components.v1 as components

def copy_to_clipboard(text):

    safe_text = (
        text
        .replace("\\", "\\\\")
        .replace("`", "\\`")
        .replace("${", "\\${")
    )

    components.html(
        f"""
        <button
            onclick="copyText()"
            style="
                background-color: #2563eb;
                color: white;
                padding: 10px 18px;
                border: none;
                border-radius: 8px;
                cursor: pointer;
                font-size: 15px;
            "
        >
            📋 Copy Email Reply
        </button>

        <script>
            const textToCopy = `{safe_text}`;

            async function copyText() {{
                try {{
                    await navigator.clipboard.writeText(textToCopy);
                    document.querySelector("button").innerText = "Copied!";
                }} catch (error) {{
                    console.error("Clipboard error:", error);
                }}
            }}
        </script>
        """,
        height=55
    )

st.set_page_config(
    page_title = "AI Reply Generator",
    page_icon = "📧",
    layout = "centered"
)

st.title("📧 AI Email Reply Generator")

st.write(
    "Generate professional email replies using GenAI"
)

if "generated_replies" not in st.session_state:
    st.session_state.generated_replies = {}

if "email_content" not in st.session_state:
    st.session_state.email_content = ""

if "tone" not in st.session_state:
    st.session_state.tone = "Professional"


st.subheader("Enter Recived Email")

email_content = st.text_area(
    "Paste your email here.",
    height = 200,
    placeholder = "Enter the email content..."
)

st.subheader("Select Reply Tones")

available_tones = [
    "Professional",
    "Friendly",
    "Formal",
    "Apologetic",
    "Short and Concise"
]

tone1 = st.selectbox(
    "Primary Tone (Required)",
    available_tones,
    index=0
)

tone2 = st.selectbox(
    "Secondary Tone (Optional)",
    ["None"] + available_tones,
    index=0
)

tone3 = st.selectbox(
    "Third Tone (Optional)",
    ["None"] + available_tones,
    index=0
)

def generate_reply():

    if not email_content.strip():
        st.warning("Please enter an email first.")
        return

    # Collect selected tones
    selected_tones = [
        tone for tone in [tone1, tone2, tone3]
        if tone != "None"
    ]

    # Check duplicate tones
    if len(selected_tones) != len(set(selected_tones)):
        st.warning("Please select different tones.")
        return

    with st.spinner("Generating email replies..."):

        replies = generate_multiple_replies(
            email_content,
            selected_tones
        )

    # Check API errors
    errors = {
        tone: reply
        for tone, reply in replies.items()
        if reply.startswith("Error generating email reply:")
    }

    if errors:
        for tone, error in errors.items():
            st.error(f"{tone}: {error}")
        return

    st.session_state.generated_replies = replies
    st.session_state.email_content = email_content
    st.session_state.tone = selected_tones



# Generate button
if st.button("Generate Reply", type="primary"):

    generate_reply()


# Display generated reply

if st.session_state.generated_replies:

    st.subheader("Generated Email Replies")

    for tone, reply in st.session_state.generated_replies.items():

        st.markdown(f"### {tone} Reply")

        st.text_area(
            f"{tone} Email Reply",
            value=reply,
            height=180,
            disabled=True,
            key=f"reply_{tone}"
        )

        copy_to_clipboard(reply)

        st.divider()

    if st.button("🔄 Regenerate All Replies"):
        generate_reply()


