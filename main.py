
import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import pywt
import numpy as np
import os
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Wavelet-Based Image Compression Engine")
root.geometry("900x650")

selected_image = None
original_photo = None
compressed_photo = None

def select_image():
    global selected_image

    selected_image = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if selected_image:
        messagebox.showinfo("Selected", "Image selected successfully!")

def compress_image():
    global original_photo, compressed_photo

    if not selected_image:
        messagebox.showwarning("Warning", "Please select an image first!")
        return

    img = cv2.imread(selected_image, 0)

    threshold = int(threshold_entry.get())

    LL, (LH, HL, HH) = pywt.dwt2(img, 'haar')

    LH[np.abs(LH) < threshold] = 0
    HL[np.abs(HL) < threshold] = 0
    HH[np.abs(HH) < threshold] = 0

    reconstructed = pywt.idwt2((LL, (LH, HL, HH)), 'haar')
    reconstructed = reconstructed[:img.shape[0], :img.shape[1]]
    reconstructed = np.clip(reconstructed, 0, 255).astype(np.uint8)
    os.makedirs("compressed", exist_ok=True)
    output_path = "compressed/gui_compressed.jpg"
    cv2.imwrite(output_path, reconstructed,
                [cv2.IMWRITE_JPEG_QUALITY, 50])

    original_size = os.path.getsize(selected_image)
    compressed_size = os.path.getsize(output_path)
    ratio = original_size / compressed_size

    psnr = cv2.PSNR(img, cv2.imread(output_path, 0))

    original_display = Image.fromarray(img)
    original_display.thumbnail((350, 300))
    original_photo = ImageTk.PhotoImage(original_display)

    compressed_display = Image.fromarray(reconstructed)
    compressed_display.thumbnail((350, 300))
    compressed_photo = ImageTk.PhotoImage(compressed_display)

    original_label.config(image=original_photo)
    compressed_label.config(image=compressed_photo)

    result_label.config(
        text=f"PSNR: {psnr:.2f} dB\n"
             f"Compression Ratio: {ratio:.2f}\n"
             f"Original Size: {original_size} bytes\n"
             f"Compressed Size: {compressed_size} bytes"
    )

title_label = tk.Label(
    root,
    text="Wavelet-Based Image Compression Engine",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=15)

select_button = tk.Button(
    root, text="Select Image",
    command=select_image,
    font=("Arial", 12)
)
select_button.pack(pady=10)

tk.Label(root, text="Enter Threshold:", font=("Arial", 12)).pack()

threshold_entry = tk.Entry(root, font=("Arial", 12))
threshold_entry.insert(0, "20")
threshold_entry.pack(pady=5)

compress_button = tk.Button(
    root, text="Compress Image",
    command=compress_image,
    font=("Arial", 12),
    bg="lightgreen"
)
compress_button.pack(pady=15)

image_frame = tk.Frame(root)
image_frame.pack(pady=10)

tk.Label(image_frame, text="Original Image",
         font=("Arial", 13, "bold")).grid(row=0, column=0)

tk.Label(image_frame, text="Compressed Image",
         font=("Arial", 13, "bold")).grid(row=0, column=1)

original_label = tk.Label(image_frame)
original_label.grid(row=1, column=0, padx=15)

compressed_label = tk.Label(image_frame)
compressed_label.grid(row=1, column=1, padx=15)

result_label = tk.Label(
    root, text="Results will appear here",
    font=("Arial", 12)
)
result_label.pack(pady=15)

root.mainloop()
