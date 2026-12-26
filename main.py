import tkinter as tk
from tkinter import filedialog
from docx2pdf import convert

def convert_word_to_pdf():
    word_file = filedialog.askopenfilename(filetypes=[("Word Files", "*.docx")])
    if word_file:
        convert(word_file)
        status_label.config(text=f"Conversion complete for: {word_file}")
