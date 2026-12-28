
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image
import os

from classification import classify_fruit
from database import save_detection

BG = "#080F1E"
CARD = "#111F33"
CYAN = "#00D9FF"
GREEN = "#20E69A"
RED = "#FF647C"
WHITE = "#EAF8FF"
MUTED = "#91A9BE"


def detection_page(root, username, on_back):

    for widget in root.winfo_children():
        widget.destroy()

    selected_image = {"path": None}

    main = ctk.CTkFrame(root, fg_color=BG)
    main.pack(fill="both", expand=True)

    header = ctk.CTkFrame(main, fg_color=CARD, height=75)
    header.pack(fill="x", padx=25, pady=20)
    header.pack_propagate(False)

    ctk.CTkLabel(
        header,
        text="FRUIT DETECTION CENTER",
        font=("Arial", 24, "bold"),
        text_color=CYAN
    ).pack(side="left", padx=25, pady=20)

    ctk.CTkButton(
        header,
        text="← Dashboard",
        command=on_back,
        fg_color="#263D58",
        hover_color="#087FAD"
    ).pack(side="right", padx=20)

    content = ctk.CTkFrame(main, fg_color="transparent")
    content.pack(fill="both", expand=True, padx=35, pady=10)

    left = ctk.CTkFrame(content, fg_color=CARD, corner_radius=18)
    left.pack(side="left", fill="both", expand=True, padx=(0, 15))

    ctk.CTkLabel(
        left,
        text="Upload Fruit Image",
        font=("Arial", 22, "bold"),
        text_color=WHITE
    ).pack(pady=(25, 15))

    preview = ctk.CTkLabel(
        left,
        text="No Image Selected",
        width=350,
        height=280,
        fg_color="#0B1628",
        corner_radius=12,
        text_color=MUTED
    )
    preview.pack(padx=25, pady=10)

    def select_image():
        path = filedialog.askopenfilename(
            title="Select Fruit Image",
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png *.bmp")
            ]
        )

        if not path:
            return

        try:
            img = Image.open(path)
            img.thumbnail((350, 280))

            photo = ctk.CTkImage(
                light_image=img,
                dark_image=img,
                size=img.size
            )

            preview.configure(image=photo, text="")
            preview.image = photo

            selected_image["path"] = path
            result_label.configure(
                text="Image selected. Ready for detection.",
                text_color=CYAN
            )

        except Exception as error:
            messagebox.showerror("Image Error", str(error))

    ctk.CTkButton(
        left,
        text="＋  Select Fruit Image",
        height=45,
        fg_color="#087FAD",
        hover_color="#075E80",
        command=select_image
    ).pack(fill="x", padx=35, pady=15)

    right = ctk.CTkFrame(content, fg_color=CARD, corner_radius=18)
    right.pack(side="right", fill="both", expand=True, padx=(15, 0))

    ctk.CTkLabel(
        right,
        text="Detection Results",
        font=("Arial", 22, "bold"),
        text_color=WHITE
    ).pack(pady=(30, 25))

    result_label = ctk.CTkLabel(
        right,
        text="Waiting for image...",
        font=("Arial", 17),
        text_color=MUTED,
        wraplength=350
    )
    result_label.pack(pady=20)

    prediction_label = ctk.CTkLabel(
        right,
        text="—",
        font=("Arial", 38, "bold"),
        text_color=CYAN
    )
    prediction_label.pack(pady=15)

    confidence_label = ctk.CTkLabel(
        right,
        text="Confidence: —",
        font=("Arial", 18),
        text_color=WHITE
    )
    confidence_label.pack(pady=10)

    def detect():
        path = selected_image["path"]

        if not path:
            messagebox.showwarning(
                "No Image",
                "Please select a fruit image first."
            )
            return

        try:
            result_label.configure(
                text="Processing image...",
                text_color=CYAN
            )
            root.update_idletasks()

            prediction, confidence = classify_fruit(path)

            prediction = str(prediction).strip().capitalize()

            confidence_percent = (
                confidence * 100 if confidence is not None else 0
            )

            if prediction.lower() not in ("fresh", "rotten"):
                raise ValueError(
                    "Unexpected prediction returned by the model."
                )

            save_detection(
                username,
                path,
                prediction,
                confidence_percent
            )

            prediction_label.configure(
                text=prediction.upper(),
                text_color=(
                    GREEN if prediction == "Fresh" else RED
                )
            )

            confidence_label.configure(
                text=f"Confidence: {confidence_percent:.2f}%"
            )

            result_label.configure(
                text="Detection completed successfully!",
                text_color=GREEN
            )

        except Exception as error:
            messagebox.showerror("Detection Error", str(error))
            result_label.configure(
                text="Detection failed.",
                text_color=RED
            )

    ctk.CTkButton(
        right,
        text="⚡  Detect Fruit",
        height=50,
        font=("Arial", 17, "bold"),
        fg_color=CYAN,
        text_color="#080F1E",
        hover_color="#00AFCB",
        command=detect
    ).pack(fill="x", padx=35, pady=35)

    ctk.CTkLabel(
        main,
        text="FRESH VS ROTTEN FRUIT DETECTION SYSTEM",
        text_color=MUTED,
        font=("Arial", 11)
    ).pack(pady=12)
