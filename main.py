import tkinter as tk
from tkinter import filedialog
from docx2pdf import convert

def convert_word_to_pdf():
    word_file = filedialog.askopenfilename(filetypes=[("Word Files", "*.docx")])
    if word_file:
        convert(word_file)
        status_label.config(text=f"Conversion complete for: {word_file}")

# Create a basic Tkinter window
root = tk.Tk()
root.title("Word to PDF Converter")

# Create and configure the main frame
main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack()

# Create and configure the conversion button
convert_button = tk.Button(main_frame, text="Convert Word to PDF", command=convert_word_to_pdf)
convert_button.pack()

# Create a label for status messages
status_label = tk.Label(main_frame, text="")
status_label.pack()

# Start the Tkinter main loop
root.mainloop()
