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

    user_text = user_text.strip()

    if not user_text:
        yield "", history
        return

    history = history + [
        {"role": "user", "content": user_text},
        {"role": "assistant", "content": LOADING_HTML}
    ]
    yield "", history

    reply = get_response(user_text, history[:-2])
    history[-1] = {"role": "assistant", "content": reply}
    yield "", history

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
        chatbot = gr.Chatbot(
            height=320,
            show_label=False,
            elem_id="medi-chatbot",
            placeholder="Hello! How can we help you today?"
        )

        # EXAMPLE QUESTION
        with gr.Row(elem_id="persistent-examples"):
            ex1 = gr.Button("What is the common cold?")
            ex2 = gr.Button("What are the common symptoms of a cold?")
            ex3 = gr.Button("How does the common cold spread?")
            ex4 = gr.Button("What are the effective treatments for a cold?")

        # INPUT TEXTBOX
        with gr.Row(elem_id="medi-input-row"):
            textbox = gr.Textbox(
                placeholder="Ask a question",
                value="",
                lines=1,
                show_label=False,
                elem_id="medi-input",
                submit_btn="➤",
                container=False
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
        textbox.submit(
            fn=chat_wrapper,
            inputs=[textbox, chatbot],
            outputs=[textbox, chatbot],
            show_progress="hidden"
        )

        for btn, question in [
            (ex1, "What is the common cold?"),
            (ex2, "What are the common symptoms of a cold?"),
            (ex3, "How does the common cold spread?"),
            (ex4, "What are the effective treatments for a cold?")
        ]:
            btn.click(
                fn=lambda q=question: q,
                inputs=None,
                outputs=textbox,
                show_progress="hidden"
            ).then(
                fn=chat_wrapper,
                inputs=[textbox, chatbot],
                outputs=[textbox, chatbot],
                show_progress="hidden"
            )
        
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
