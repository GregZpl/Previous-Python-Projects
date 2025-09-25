import tkinter as tk
from tkinter import filedialog, messagebox
from reportlab.pdfgen import canvas
from moviepy import VideoFileClip
import os



# ----------------- 
# --- Functions --- 
# -----------------


## Allow the user to select a file, either .txt or .mp4 ##
def browse_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("All supported", "*.txt *.mp4"),
                   ("Text files", "*.txt"),
                   ("Video files", "*.mp4")]
    )
    entry.delete(0, tk.END)       
    entry.insert(0, file_path)    


## Converts the file based on what the user selected ##
def convert_file():
    file_input = entry.get()


    ## Checks if a file has been selected by the user ##
    if not file_input:
        messagebox.showerror("Error", "Please choose a file first.")
        return

    option = choice.get()  
    
    try:
        if option == "TXT → PDF":
            ## Asks the user where they want to save the new .pdf file ##
            save_path = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf")]
            )
            if not save_path:
                return

            ## Reads the text from the chosen .txt file ##
            with open(file_input, "r", encoding="utf-8") as f:
                text = f.read()

            ## Creates a very simple .pdf from the text file chose ##
            c = canvas.Canvas(save_path)
            c.drawString(100, 750, text[:2000])  
            c.save()

        elif option == "MP4 → MP3":
            ## Asks the user where they want to save the new .mp3 file ##
            save_path = filedialog.asksaveasfilename(
                defaultextension=".mp3",
                filetypes=[("MP3 files", "*.mp3")]
            )
            if not save_path:
                return

            ## Extracts the audio from video ##
            video = VideoFileClip(file_input)
            video.audio.write_audiofile(save_path)
            video.close()

        messagebox.showinfo("Done", f"File converted successfully!\nSaved as:\n{os.path.basename(save_path)}")

    except Exception as e:
        messagebox.showerror("Error", str(e))



# ----------------
# --- Base GUI ---
# ----------------


root = tk.Tk()
root.title("Simple File Converter")
root.geometry("400x200")   ## Makes more room for the buttons ##



## Shows the file path that the user has chose via file manager ##
entry = tk.Entry(root, width=40)
entry.pack(pady=10)


## Creates the Browse utton ##
btn_Browse = tk.Button(root, text="Browse File", command=browse_file)
btn_Browse.pack()


## Dropdown menu for the conversion choice ##
choice = tk.StringVar(value="TXT → PDF")
tk.OptionMenu(root, choice, "TXT → PDF", "MP4 → MP3").pack(pady=15)  # Added extra space for better visuals and ease of use ##


## Creates the Convert button ##
btn_Convert = tk.Button(root, text="Convert", command=convert_file)
btn_Convert.pack(pady=10)


## Runs the entire program ##
root.mainloop()
