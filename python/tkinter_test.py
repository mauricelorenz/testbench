import tkinter as tk

class SimpleApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Tkinter App")
        self.root.geometry("400x200")
        
        # Create a label for instructions
        self.instruction_label = tk.Label(root, text="Enter text below:", font=("Arial", 12))
        self.instruction_label.pack(pady=10)
        
        # Create a text entry field
        self.text_entry = tk.Entry(root, font=("Arial", 12), width=30)
        self.text_entry.pack(pady=10)
        
        # Create a button
        self.button = tk.Button(root, text="Display Text", command=self.display_text, font=("Arial", 11))
        self.button.pack(pady=10)
        
        # Create a label to display the entered text
        self.display_label = tk.Label(root, text="", font=("Arial", 12), fg="blue")
        self.display_label.pack(pady=20)
    
    def display_text(self):
        """Get text from entry field and display it in the label"""
        text = self.text_entry.get()
        self.display_label.config(text=f"You entered: {text}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleApp(root)
    root.mainloop()
