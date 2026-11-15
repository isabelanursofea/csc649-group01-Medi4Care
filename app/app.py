import gradio as gr

def dummy_chat(message, history):
    return "dummy response"

demo = gr.ChatInterface(
    fn=dummy_chat,
    title="Medi4Care",
    description="**DISCLAIMER:** General first-aid information only, not professional medical advice.",
    multimodal=True
)

if __name__ == "__main__":
    demo.launch()
