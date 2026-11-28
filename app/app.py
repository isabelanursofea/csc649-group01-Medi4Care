import sys
import os
import gradio as gr

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), '..')
    )
)

from src.chatbot import get_response

# Shown in the chat while the reply is being prepared (animated in style.css)
LOADING_HTML = (
    '<div class="medi-loader" role="status" aria-label="Preparing your answer">'
    '<span>🩺</span><span>💊</span><span>🌡️</span><span>🩹</span><span>❤️</span>'
    '</div>'
)

def chat_wrapper(message, history):
    user_text = message.get("text", "") if isinstance(message, dict) else str(message)

    if not user_text:
        yield "Please enter your question."
        return

    yield LOADING_HTML
    yield get_response(user_text, history)

#CSS
css_file_path = os.path.join(
    os.path.dirname(__file__),
    "style.css"
)

custom_css = ""

if os.path.exists(css_file_path):
    with open(css_file_path, "r", encoding="utf-8") as file:
        custom_css = file.read()

# UI
with gr.Blocks(
    css=custom_css,
    title="Medi4Care",
    theme=gr.themes.Soft(
        primary_hue="red",
        secondary_hue="gray",
        neutral_hue="slate"
    )
) as demo:

    # HEADER
    with gr.Row(elem_id="custom-header"):
        gr.HTML(

            """
            <div class="header-content">
                <div class="brand-name">
                    <span class="brand-main">Medi</span><span class="brand-highlight">4</span><span class="brand-main">Care</span>
                    <span class="brand-subtitle">
                        YOUR HEALTHCARE ASSISTANT
                    </span>
                </div>
            </div>
            """
        )

    # MAIN CONTENT
    with gr.Column(elem_id="main-container"):

        gr.HTML(
            """
            <div class="welcome-section">

                <div class="welcome-tag">
                    <span class="status-dot"></span>
                    YOUR HEALTH COMPANION
                </div>

            </div>
            """
        )

        # CHAT INTERFACE
        gr.ChatInterface(
            fn=chat_wrapper,

            chatbot=gr.Chatbot(
                height=400,
                show_label=False,
                elem_id="medi-chatbot",
                placeholder="Hello! How can we help you today?"
            ),

            textbox=gr.Textbox(
                placeholder="Ask a question",
                value="",
                lines=1,
                elem_id="medi-input",

                submit_btn="➤"
            ),

            examples=[
                "What is the common cold?",
                "What are the common symptoms of a cold?",
                "How does the common cold spread?",
                "What are the effective treatments for a cold?"
            ],

            cache_examples=False,

            # hide the default "processing | 1.9/0.9s" timer
            show_progress="hidden"
        )

    # DISCLAIMER
        gr.HTML(
            """
            <div class="textbox-disclaimer">
                General information about common illnesses only, not medical advice.
            </div>
            """,
            elem_id="chat-disclaimer"
        )

        # PRIVACY REMINDER
        gr.HTML(
            """
            <div class="disclaimer-content">

                <div class="disclaimer-text">

                    <b>PRIVACY REMINDER</b>

                    <p>
                        Please do not enter personal information such as
                        your full name, IC number, phone number or home address.
                    </p>

                </div>

            </div>
            """,
            elem_id="footer-disclaimer"
        )

        # INPUT RESPONSIVE
        demo.load(
        fn=None,
        inputs=None,
        outputs=None,
        js="""
        () => {
            const focusInput = () => {
                const textarea = document.querySelector('#medi-input textarea');
                if (textarea && !textarea.disabled) {
                    textarea.focus();
                }
            };

            document.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' && !e.shiftKey && e.target.matches('#medi-input textarea')) {
                    setTimeout(focusInput, 100);
                    setTimeout(focusInput, 500);
                }
            }, true);

            document.addEventListener('click', (e) => {
                if (e.target.closest('#medi-input button')) {
                    setTimeout(focusInput, 100);
                    setTimeout(focusInput, 500);
                }
            }, true);
        }
        """
    )

# LAUNCHER
if __name__ == "__main__":
    demo.launch()
