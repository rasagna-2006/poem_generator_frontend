import gradio as gr
import requests
import os

API_URL = "https://poem-generator-backend-srtu.onrender.com/generate"

def generate(topic, style, lines):

    data = {
        "topic": topic,
        "style": style,
        "lines": int(lines)
    }

    response = requests.post(API_URL, json=data)

    return response.json()["poem"]


demo = gr.Interface(
    fn=generate,
    inputs=[
        gr.Textbox(label="Topic"),
        gr.Dropdown(
            [
                "Romantic",
                "Emotional",
                "Motivational",
                "Friendship",
                "Nature",
                "Funny",
                "Sad",
                "Inspirational"
            ],
            label="Poem Style"
        ),
        gr.Slider(4, 16, step=2, value=8, label="Number of Lines")
    ],
    outputs=gr.Textbox(label="Generated Poem", lines=16),
    title="AI Poem Generator",
    description="Generate beautiful poems using FastAPI + Gemini + Gradio"
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )
