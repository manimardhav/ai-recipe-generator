import tkinter as tk
from tkinter import scrolledtext
from openai import OpenAI

# Initialize OpenAI
client = OpenAI(api_key="YOUR_API_KEY")

# Function to generate recipe
def generate_recipe():
    ingredients = ingredient_input.get("1.0", tk.END).strip()
    if not ingredients:
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, "⚠️ Please enter some ingredients.")
        return

    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, "⏳ Generating recipe... Please wait...\n")

    window.update()  # refresh UI while waiting

    # Call OpenAI API
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a master chef who writes creative recipes."},
            {"role": "user", "content": f"Create a recipe using: {ingredients}"}
        ]
    )

    reply = response.choices[0].message["content"]

    # Show output
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, reply)

# GUI Window
window = tk.Tk()
window.title("AI Recipe Generator")
window.geometry("650x700")
window.configure(bg="#f3f4f6")

# Title
title = tk.Label(window, text="AI Recipe Generator", 
                 font=("Helvetica", 22, "bold"), 
                 fg="#4f46e5", bg="#f3f4f6")
title.pack(pady=20)

# Input label
input_label = tk.Label(window, text="Enter Ingredients:", 
                       font=("Helvetica", 14), bg="#f3f4f6")
input_label.pack()

# Ingredients Text Box
ingredient_input = scrolledtext.ScrolledText(window, width=60, height=6, font=("Helvetica", 12))
ingredient_input.pack(pady=10)

# Generate Button
generate_btn = tk.Button(window, text="Generate Recipe", font=("Helvetica", 14, "bold"),
                         bg="#4f46e5", fg="white", padx=20, pady=10, 
                         command=generate_recipe)
generate_btn.pack(pady=15)

# Output Section
output_label = tk.Label(window, text="Generated Recipe:", 
                        font=("Helvetica", 14), bg="#f3f4f6")
output_label.pack()

# Output Text Box
output_box = scrolledtext.ScrolledText(window, width=60, height=20, font=("Helvetica", 12))
output_box.pack(pady=10)

window.mainloop()