import pip_system_certs  
import os
import gradio as gr
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

gcp_key = os.getenv("GCP_API_KEY")

client = genai.Client(
    api_key=gcp_key
)

def translate_to_cli(user_instruction):
    system_prompt = """
    You are a system that converts natural language instructions into terminal CLI commands.
    Return only the command itself and nothing else.
    """
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_instruction,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
            ),
        )
        return response.text.strip()
    except Exception as e:
        return f"שגיאה בתקשורת עם המודל: {str(e)}"

demo = gr.Interface(
    fn=translate_to_cli,
    inputs=gr.Textbox(label="הוראה בשפה טבעית (למשל: תראה לי איזה קבצים יש בתיקייה)"),
    outputs=gr.Textbox(label="פקודת הטרמינל שהתקבלה"),
    title="CLI Prompt Agent - MVP (Gemini Free)",
    description="גרסה ראשונית לבדיקת הפרומפט הבסיסי"
)

if __name__ == "__main__":
    demo.launch()