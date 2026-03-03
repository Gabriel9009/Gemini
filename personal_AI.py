
import customtkinter as ctk
from google import genai


API_KEY = 'AIzaSyDASjVDfV5OiCb2RKKCsrtJ_x4l2E1AhiI'
client = genai.Client(api_key=API_KEY)


def generate_response():
    user_input = entry.get()
    
    if not user_input.strip():
        return

    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=user_input
        )
        output_box.delete("1.0", "end")
        output_box.insert("end", response.text)
    except Exception as e:
        output_box.delete("1.0", "end")
        output_box.insert("end", f"Error: {e}")


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Gemini AI Chat")
app.geometry("600x500")


title_label = ctk.CTkLabel(app, text="Gemini AI Assistant", font=("Arial", 20))
title_label.pack(pady=10)


entry = ctk.CTkEntry(app, width=500, height=40)
entry.pack(pady=10)


generate_button = ctk.CTkButton(app, text="Generate", command=generate_response)
generate_button.pack(pady=10)

output_box = ctk.CTkTextbox(app, width=550, height=250)
output_box.pack(pady=10)

app.mainloop()