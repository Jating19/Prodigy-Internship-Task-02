import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image

def encrypt_image(input_path, output_path, key):
    try:
        img = Image.open(input_path)
        pixels = img.load()

        for i in range(img.size[0]):
            for j in range(img.size[1]):
                r, g, b = pixels[i, j]
                pixels[i, j] = ((r + key) % 256, (g + key) % 256, (b + key) % 256)

        img.save(output_path)
        messagebox.showinfo("Success", f"Image encrypted and saved at: {output_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Encryption failed: {str(e)}")

def decrypt_image(input_path, output_path, key):
    try:
        img = Image.open(input_path)
        pixels = img.load()

        for i in range(img.size[0]):
            for j in range(img.size[1]):
                r, g, b = pixels[i, j]
                pixels[i, j] = ((r - key) % 256, (g - key) % 256, (b - key) % 256)

        img.save(output_path)
        messagebox.showinfo("Success", f"Image decrypted and saved at: {output_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Decryption failed: {str(e)}")

def select_input_file():
    file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp")])
    if file_path:
        input_entry.delete(0, tk.END)
        input_entry.insert(0, file_path)

def select_output_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg")])
    if file_path:
        output_entry.delete(0, tk.END)
        output_entry.insert(0, file_path)

def process_image():
    choice = mode_var.get()
    input_path = input_entry.get()
    output_path = output_entry.get()
    try:
        key = int(key_entry.get())
        if not (1 <= key <= 255):
            messagebox.showerror("Error", "Key must be a number between 1 and 255.")
            return
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for the key.")
        return

    if not input_path:
        messagebox.showerror("Error", "Please select an input image.")
        return
    if not output_path:
        messagebox.showerror("Error", "Please specify an output path.")
        return
    if not choice:
        messagebox.showerror("Error", "Please select a mode (Encrypt/Decrypt).")
        return

    if choice == "encrypt":
        encrypt_image(input_path, output_path, key)
    elif choice == "decrypt":
        decrypt_image(input_path, output_path, key)

root = tk.Tk()
root.title("Image Cipher")
root.geometry("500x400")
root.configure(bg="#f0f0f0")

tk.Label(root, text="Input Image:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=10)
input_frame = tk.Frame(root, bg="#f0f0f0")
input_frame.pack(pady=5)
input_entry = tk.Entry(input_frame, width=40)
input_entry.pack(side=tk.LEFT, padx=5)
tk.Button(input_frame, text="Browse", command=select_input_file, bg="#4CAF50", fg="white", font=("Arial", 10)).pack(side=tk.LEFT)

tk.Label(root, text="Output Image:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=10)
output_frame = tk.Frame(root, bg="#f0f0f0")
output_frame.pack(pady=5)
output_entry = tk.Entry(output_frame, width=40)
output_entry.pack(side=tk.LEFT, padx=5)
tk.Button(output_frame, text="Browse", command=select_output_file, bg="#4CAF50", fg="white", font=("Arial", 10)).pack(side=tk.LEFT)

tk.Label(root, text="Key (1-255):", bg="#f0f0f0", font=("Arial", 12)).pack(pady=10)
key_entry = tk.Entry(root, width=10)
key_entry.pack(pady=5)

tk.Label(root, text="Mode:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=10)
mode_var = tk.StringVar(value="encrypt")
tk.Radiobutton(root, text="Encrypt", variable=mode_var, value="encrypt", bg="#f0f0f0", font=("Arial", 10)).pack()
tk.Radiobutton(root, text="Decrypt", variable=mode_var, value="decrypt", bg="#f0f0f0", font=("Arial", 10)).pack()

process_button = tk.Button(root, text="Process Image", command=process_image, bg="#4CAF50", fg="white", font=("Arial", 12))
process_button.pack(pady=20)

root.mainloop()