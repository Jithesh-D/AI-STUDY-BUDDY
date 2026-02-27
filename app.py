import gradio as gr
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    GEMINI_API_KEY = ""  

genai.configure(api_key=GEMINI_API_KEY)


model = genai.GenerativeModel('gemini-2.5-flash')

def explain_topic(topic):
    """Explain any study topic in simple terms"""
    if not topic:
        return "Please enter a topic to explain."
    
    prompt = f"""
    Explain the topic '{topic}' like you're teaching a 12-year-old child.
    Use simple words, fun examples, and keep it engaging.
    Make sure the explanation is easy to understand for beginners.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def summarize_notes(notes):
    """Summarize study notes provided by the user"""
    if not notes:
        return "Please enter your notes to summarize."
    
    prompt = f"""
    Summarize the following study notes in a short and clear way.
    Keep the main points but make it concise and easy to remember.
    
    Notes to summarize:
    {notes}
    
    Please provide:
    1. Main ideas (bullet points)
    2. Key takeaways (2-3 sentences)
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def generate_quiz(topic):
    """Generate 5 quiz questions (MCQs) from a topic"""
    if not topic:
        return "Please enter a topic for the quiz."
    
    prompt = f"""
    Create 5 multiple-choice questions about '{topic}' for studying.
    
    Format each question exactly like this:
    
    Question 1: [Question text]
    A) [Option A]
    B) [Option B]
    C) [Option C]
    D) [Option D]
    Correct Answer: [Letter]
    
    Question 2: [Question text]
    A) [Option A]
    B) [Option B]
    C) [Option C]
    D) [Option D]
    Correct Answer: [Letter]
    
    ...and so on for all 5 questions.
    
    Make questions beginner-friendly and educational.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def generate_flashcards(topic):
    """Generate flashcards (Question-Answer pairs)"""
    if not topic:
        return "Please enter a topic for flashcards."
    
    prompt = f"""
    Create 5 flashcards for studying '{topic}'.
    Each flashcard should have a question and its answer.
    
    Format exactly like this:
    
    Flashcard 1
    Q: [Question about the topic]
    A: [Simple, clear answer]
    
    Flashcard 2
    Q: [Question about the topic]
    A: [Simple, clear answer]
    
    Flashcard 3
    Q: [Question about the topic]
    A: [Simple, clear answer]
    
    Flashcard 4
    Q: [Question about the topic]
    A: [Simple, clear answer]
    
    Flashcard 5
    Q: [Question about the topic]
    A: [Simple, clear answer]
    
    Make questions and answers clear and educational.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def process_input(choice, user_input):
    """Main function to handle different features"""
    if choice == "Explain Topic":
        return explain_topic(user_input)
    elif choice == "Summarize Notes":
        return summarize_notes(user_input)
    elif choice == "Generate Quiz":
        return generate_quiz(user_input)
    elif choice == "Generate Flashcards":
        return generate_flashcards(user_input)
    else:
        return "Please select a valid option."


def create_ui():
    """Create the Gradio user interface"""
    
    with gr.Blocks(title="AI Study Buddy") as app:
        gr.Markdown("""
        # 📚 AI Study Buddy
        Your personal AI assistant for studying! Choose what you want to do below.
        """)
        
        with gr.Row():
            with gr.Column():
               
                feature_choice = gr.Dropdown(
                    choices=[
                        "Explain Topic",
                        "Summarize Notes", 
                        "Generate Quiz",
                        "Generate Flashcards"
                    ],
                    label="Select Feature",
                    value="Explain Topic"
                )
                
                user_input = gr.Textbox(
                    label="Your Input",
                    placeholder="Enter your topic or notes here...",
                    lines=4
                )
                
              
                submit_btn = gr.Button("Generate", variant="primary")
            
            with gr.Column():
            
                output = gr.Textbox(
                    label="Result",
                    lines=15
                )
        
    
        submit_btn.click(
            fn=process_input,
            inputs=[feature_choice, user_input],
            outputs=output
        )
        
       
        gr.Markdown("### Try these examples:")
        gr.Examples(
            examples=[
                ["Explain Topic", "Photosynthesis"],
                ["Summarize Notes", "The water cycle has four main stages: evaporation, condensation, precipitation, and collection. Evaporation is when sun heats water and turns it into vapor. Condensation is when water vapor cools and becomes clouds. Precipitation is when water falls as rain or snow. Collection is when water gathers in oceans and lakes."],
                ["Generate Quiz", "Solar System"],
                ["Generate Flashcards", "World War II"]
            ],
            inputs=[feature_choice, user_input]
        )
        
        gr.Markdown("---")
        gr.Markdown("💡 **Tip:** Replace the API key in app.py with your own Gemini API key")
    
    return app


if __name__ == "__main__":
    app = create_ui()
    app.launch(share=False, server_name="0.0.0.0", server_port=7860, theme=gr.themes.Soft())