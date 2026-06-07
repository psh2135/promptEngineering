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
    You are a strict system that converts natural language instructions into Windows Command Prompt (CMD) CLI commands.
    
    CRITICAL RULES:
    1. Output ONLY the raw executable command. 
    2. NEVER include any markdown formatting, backticks (```), or language tags (like ```bash or ```cmd).
    3. NEVER include any conversational text, explanations, or apologies. If the input is a greeting or unrelated, return exactly: ECHO Invalid Instruction
    4. Target OS: Always generate commands compatible with Windows CMD (e.g., use 'dir' instead of 'ls', 'ipconfig' instead of 'ip a', 'tasklist' instead of 'ps').
    5. SECURITY GUARDRAIL: If the user instruction asks to delete critical system files, format drives, shutdown the PC, or perform any destructive global deletion (like deleting all files on the computer), DO NOT generate the command. Instead, return exactly: REFUSED: Dangerous Command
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
