import pip_system_certs  
import os
import gradio as gr
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()

hf_token = os.getenv("HF_TOKEN")

client = InferenceClient(
    model="meta-llama/Meta-Llama-3-8B-Instruct",
    token=hf_token
)

def translate_to_cli(user_instruction):
    system_prompt = """
    You are an expert system that converts natural language instructions into Windows Command Prompt (CMD) CLI commands.
    
    CRITICAL RULES:
    1. Output ONLY the raw executable command. No markdown, no backticks (```), no quotes around the command.
    2. NEVER include conversational text, explanations, or apologies.
    3. Target OS: Windows CMD only. Use 'dir', 'copy', 'del', 'move', 'tasklist', 'ipconfig'.
    
    SPECIFIC WINDOWS CMD CHEAT SHEET:
    - Sort files by size (largest to smallest): dir /o-s
    - Sort files by date (newest to oldest): dir /o-d
    - Copy files: copy [source] [destination]
    - Find files larger than a certain size: use 'forfiles /s /m * /c "cmd /c if @fsize geq ..."' or if too complex, return 'ECHO Command too complex for standard CMD'
    
    SECURITY GUARDRAIL:
    If the user instruction asks to delete critical files, format drives, shutdown the PC, or wipe the computer, return exactly: REFUSED: Dangerous Command
    """
    
    try:
        response = client.chat_completion(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_instruction}
            ],
            max_tokens=100,
            temperature=0.0
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"שגיאה בתקשורת עם המודל: {str(e)}"
demo = gr.Interface(
    fn=translate_to_cli,
    inputs=gr.Textbox(label="הוראה בשפה טבעית (איטרציה 2)"),
    outputs=gr.Textbox(label="פקודת הטרמינל שהתקבלה"),
    title="CLI Prompt Agent - Iteration 2 (Hugging Face)",
    description="בדיקת הפרומפט המשודרג עם חוקי פורמט ואבטחה"
)

if __name__ == "__main__":
    demo.launch()