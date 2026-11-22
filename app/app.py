import sys
import os
import gradio as gr

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Mengimport fungsi backend sebenar buatan rakan anda
from src.chatbot import get_response

def chat_wrapper(message, history):
    user_text = message.get("text", "") if isinstance(message, dict) else str(message)
    files = message.get("files", []) if isinstance(message, dict) else []
    
    if not user_text and not files:
        return "Please enter your question."
    
    return get_response(user_text, history)

css_file_path = os.path.join(os.path.dirname(__file__), "style.css")

demo = gr.ChatInterface(
    fn=chat_wrapper,
    title="Medi4Care",
    description=(
        "**DISCLAIMER:** General health information only, not professional medical advice.\n\n"
        "**PRIVACY REMINDER:** Please do **not** type any personal details (such as your full name, IC/ID number, phone number, or home address)."
    ),
    multimodal=True,
    css=css_file_path if os.path.exists(css_file_path) else None,
    examples=[
        [{"text": "What is the common cold?"}],
        [{"text": "What are the common symptoms of a cold?"}],
        [{"text": "How does the common cold spread?"}],
        [{"text": "What are the effective treatments for a cold?"}]
    ]
)

if __name__ == "__main__":
    demo.launch()
