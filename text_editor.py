from tkinter import *
from tkinter import filedialog, messagebox

# Create main window
root = Tk()
root.title("My Text Editor")
root.geometry("700x500")

# Create Text Area
text_area = Text(root, undo=True)
text_area.pack(fill=BOTH, expand=1)

# Create Menu Bar
menu_bar = Menu(root)
root.config(menu=menu_bar)

# ----- File Menu -----
def new_file():
    text_area.delete(1.0, END)

def open_file():
    file_path = filedialog.askopenfilename(defaultextension=".txt",
                                           filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if file_path:
        text_area.delete(1.0, END)
        with open(file_path, "r") as file:
            text_area.insert(END, file.read())

def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                             filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if file_path:
        with open(file_path, "w") as file:
            file.write(text_area.get(1.0, END))
        messagebox.showinfo("Save File", "File saved successfully!")

def exit_editor():
    root.destroy()

# Add File Menu
file_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_editor)

# ----- Edit Menu -----
def cut_text():
    text_area.event_generate("<<Cut>>")

def copy_text():
    text_area.event_generate("<<Copy>>")

def paste_text():
    text_area.event_generate("<<Paste>>")

edit_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Edit", menu=edit_menu)
edit_menu.add_command(label="Cut", command=cut_text)
edit_menu.add_command(label="Copy", command=copy_text)
edit_menu.add_command(label="Paste", command=paste_text)

# Run the App
root.mainloop()
