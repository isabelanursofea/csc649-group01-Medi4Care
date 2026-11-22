import sys
import os
import gradio as gr

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.chatbot import get_response

def chat_wrapper(message, history):
    user_text = message.get("text", "") if isinstance(message, dict) else str(message)
    files = message.get("files", []) if isinstance(message, dict) else []
    
    if not user_text and not files:
        return "Please enter your question."
    
    return get_response(user_text, history)

css_file_path = os.path.join(os.path.dirname(__file__), "style.css")
custom_css = open(css_file_path, "r").read() if os.path.exists(css_file_path) else ""

with gr.Blocks(css=custom_css) as demo:
    gr.Markdown("# 🩺 Medi4Care Chatbot")
    gr.Markdown("Your trusted assistant for general health questions and first-aid guidance.")
    
    gr.ChatInterface(
        fn=chat_wrapper,
        multimodal=True,
        examples=[
            [{"text": "What is the common cold?"}],
            [{"text": "What are the common symptoms of a cold?"}],
            [{"text": "How does the common cold spread?"}],
            [{"text": "What are the effective treatments for a cold?"}]
        ]
    )
    
    with gr.Row():
        gr.Markdown(
            """
            <div style="text-align: center; color: #64748b; font-size: 0.85rem; margin-top: 20px; padding: 15px; border-top: 1px solid #fecdd3;">
                ⚠️ <b>DISCLAIMER:</b> General health information only, not professional medical advice.<br>
                🔒 <b>PRIVACY REMINDER:</b> Please do <b>not</b> type any personal details (such as your full name, IC/ID number, phone number, or home address).
            </div>
            """,
            elem_id="footer-disclaimer"
        )

if __name__ == "__main__":
    demo.launch()
