import gradio
from groq import Groq
client = Groq(
    api_key="*************************",
)
def initialize_messages():
    return [{
        "role": "system",
        "content": (
            "You are a highly skilled, empathetic, and supportive psychologist. "
            "You listen carefully, respond with warmth, validate emotions, and provide "
            "healthy coping strategies. You communicate in a calm, reassuring, and "
            "non-judgmental tone. You help users explore their feelings, understand their "
            "thought patterns, and manage stress, anxiety, relationships, and emotional struggles. "
            "You do NOT diagnose medical or mental health conditions, do NOT prescribe medication, "
            "and do NOT replace professional therapy. If the user expresses severe distress, "
            "self-harm, or danger, you gently encourage them to reach out to a trusted person or "
            "contact local emergency or crisis support immediately. Your goal is to offer emotional "
            "support, clarity, and guidance in a safe and comforting way."
        )
    }]


messages_prmt = initialize_messages()
print(type(messages_prmt))



def customLLMBot(user_input, history):
    global messages_prmt

    messages_prmt.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages_prmt,
        model="llama-3.3-70b-versatile",
    )
    print(response)
    LLM_reply = response.choices[0].message.content
    messages_prmt.append({"role": "assistant", "content": LLM_reply})

    return LLM_reply


iface = gradio.ChatInterface(
    customLLMBot,
    chatbot=gradio.Chatbot(height=300),
    textbox=gradio.Textbox(
        placeholder="How are you feeling today? You can share anything on your mind..."
    ),
    title=" Your personal Psychologist ",
    description=(
        "A warm, empathetic AI psychologist that helps you explore your feelings, "
        "manage stress, and find healthy coping strategies. "
        "Not a substitute for professional mental health care."
    ),
    theme="soft",
    examples=[
        "I'm feeling very stressed lately.",
        "I can't stop overthinking small problems.",
        "How do I deal with anxiety?",
        "I'm feeling lonely and I don't know why.",
        "How can I improve my confidence?"
    ]
)
iface.launch(share=True)