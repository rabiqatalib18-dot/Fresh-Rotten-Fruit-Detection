
import customtkinter as ctk
from tkinter import messagebox
import sqlite3
import hashlib
import os

BG = "#080F1E"
CARD = "#111F33"
CARD_HOVER = "#172B43"
CYAN = "#00D9FF"
BLUE = "#087FAD"
GREEN = "#20E69A"
RED = "#FF647C"
WHITE = "#EAF8FF"
MUTED = "#91A9BE"
BORDER = "#263D58"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "fruit_users.db")


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        100000
    ).hex()


def settings_page(root, username, on_back):

    for widget in root.winfo_children():
        widget.destroy()

    root.title("Fresh vs Rotten Fruit Detection | Settings")
    root.geometry("1250x750")
    root.configure(fg_color=BG)

    main = ctk.CTkFrame(root, fg_color=BG, corner_radius=0)
    main.pack(fill="both", expand=True, padx=35, pady=30)

    header = ctk.CTkFrame(main, fg_color="transparent")
    header.pack(fill="x", pady=(0, 25))

    ctk.CTkLabel(
        header,
        text="APPLICATION SETTINGS",
        font=("Arial", 27, "bold"),
        text_color=WHITE
    ).pack(side="left")

    ctk.CTkButton(
        header,
        text="← BACK TO DASHBOARD",
        width=190,
        height=40,
        fg_color=BLUE,
        hover_color="#09658A",
        command=on_back
    ).pack(side="right")

    # Account information
    account = ctk.CTkFrame(
        main,
        fg_color=CARD,
        corner_radius=15,
        border_width=1,
        border_color=BORDER
    )
    account.pack(fill="x", pady=(0, 20))

    ctk.CTkLabel(
        account,
        text="ACCOUNT INFORMATION",
        font=("Arial", 18, "bold"),
        text_color=CYAN
    ).pack(anchor="w", padx=22, pady=(20, 10))

    ctk.CTkLabel(
        account,
        text=f"Username:  {username}",
        font=("Arial", 15),
        text_color=WHITE
    ).pack(anchor="w", padx=22, pady=(0, 20))

    # Change password
    password_card = ctk.CTkFrame(
        main,
        fg_color=CARD,
        corner_radius=15,
        border_width=1,
        border_color=BORDER
    )
    password_card.pack(fill="x", pady=(0, 20))

    ctk.CTkLabel(
        password_card,
        text="CHANGE PASSWORD",
        font=("Arial", 18, "bold"),
        text_color=CYAN
    ).pack(anchor="w", padx=22, pady=(20, 12))

    current_entry = ctk.CTkEntry(
        password_card,
        placeholder_text="Enter current password",
        show="*",
        width=350,
        height=42
    )
    current_entry.pack(anchor="w", padx=22, pady=7)

    new_entry = ctk.CTkEntry(
        password_card,
        placeholder_text="Enter new password (minimum 8 characters)",
        show="*",
        width=350,
        height=42
    )
    new_entry.pack(anchor="w", padx=22, pady=7)

    confirm_entry = ctk.CTkEntry(
        password_card,
        placeholder_text="Confirm new password",
        show="*",
        width=350,
        height=42
    )
    confirm_entry.pack(anchor="w", padx=22, pady=7)

    def update_password():
        current_password = current_entry.get()
        new_password = new_entry.get()
        confirm_password = confirm_entry.get()

        if not current_password or not new_password or not confirm_password:
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all password fields."
            )
            return

        if len(new_password) < 8:
            messagebox.showwarning(
                "Weak Password",
                "New password must contain at least 8 characters."
            )
            return

        if new_password != confirm_password:
            messagebox.showerror(
                "Password Error",
                "New password and confirmation do not match."
            )
            return

        if current_password == new_password:
            messagebox.showwarning(
                "Password Error",
                "New password must be different from the current password."
            )
            return

        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()

            cursor.execute(
                "SELECT password, salt FROM users WHERE username = ?",
                (username,)
            )
            user = cursor.fetchone()

            if user is None:
                conn.close()
                messagebox.showerror(
                    "Account Error",
                    "User account was not found."
                )
                return

            stored_password, old_salt = user

            if hash_password(current_password, old_salt) != stored_password:
                conn.close()
                messagebox.showerror(
                    "Incorrect Password",
                    "Your current password is incorrect."
                )
                return

            new_salt = os.urandom(16).hex()
            new_hash = hash_password(new_password, new_salt)

            cursor.execute(
                """
                UPDATE users
                SET password = ?, salt = ?
                WHERE username = ?
                """,
                (new_hash, new_salt, username)
            )

            conn.commit()
            conn.close()

            current_entry.delete(0, "end")
            new_entry.delete(0, "end")
            confirm_entry.delete(0, "end")

            messagebox.showinfo(
                "Success",
                "Your password has been changed successfully."
            )

        except Exception as error:
            messagebox.showerror("Database Error", str(error))

    ctk.CTkButton(
        password_card,
        text="UPDATE PASSWORD",
        width=200,
        height=42,
        fg_color=BLUE,
        hover_color="#09658A",
        font=("Arial", 13, "bold"),
        command=update_password
    ).pack(anchor="w", padx=22, pady=(12, 20))

    # Application information
    info = ctk.CTkFrame(
        main,
        fg_color=CARD,
        corner_radius=15,
        border_width=1,
        border_color=BORDER
    )
    info.pack(fill="x")

    ctk.CTkLabel(
        info,
        text="APPLICATION INFORMATION",
        font=("Arial", 18, "bold"),
        text_color=CYAN
    ).pack(anchor="w", padx=22, pady=(18, 10))

    ctk.CTkLabel(
        info,
        text="Application: Fresh vs Rotten Fruit Detection System\n"
             "Classification Method: K-Nearest Neighbors (KNN)\n"
             "Interface: CustomTkinter Desktop Application",
        font=("Arial", 13),
        text_color=MUTED,
        justify="left"
    ).pack(anchor="w", padx=22, pady=(0, 20))
