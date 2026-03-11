import gradio as gr
from transformers import pipeline

# pipeline Hugging Face
classifier = pipeline("sentiment-analysis")

def analyse_sentiment(texte):
    return classifier(texte)

# interface Gradio
interface = gr.Interface(
    fn=analyse_sentiment,
    inputs=gr.Textbox(lines=3, placeholder="Tape ton texte ici..."),
    outputs="label"
)

interface.launch()