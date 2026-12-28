import customtkinter as ctk
from tkinter import messagebox
import sqlite3
import hashlib
import os

# ================= DATABASE =================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "fruit_users.db")


# ================= THEME =================

BG = "#080F1E"
CARD = "#111F33"
CYAN = "#00D9FF"
BLUE = "#087FAD"
WHITE = "#EAF8FF"
MUTED = "#91A9BE"
BORDER = "#263D58"
GREEN = "#20E69A"


# ================= CREATE DATABASE =================

def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            salt TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# ================= PASSWORD HASHING =================

def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        100000
    ).hex()


# ================= REGISTER USER =================

def register_user(username, password):
    create_database()

    conn = None

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id FROM users WHERE username = ?",
            (username,)
        )

        if cursor.fetchone() is not None:
            return False

        salt = os.urandom(16).hex()
        hashed_password = hash_password(password, salt)

        cursor.execute(
            """
            INSERT INTO users (username, password, salt)
            VALUES (?, ?, ?)
            """,
            (username, hashed_password, salt)
        )

        conn.commit()
        return True

    finally:
        if conn:
            conn.close()


# ================= LOGIN USER =================

def login_user(username, password):
    create_database()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password, salt FROM users WHERE username = ?",
        (username,)
    )

    user = cursor.fetchone()
    conn.close()

    if user is None:
        return False

    stored_password, salt = user
    entered_password = hash_password(password, salt)

    return entered_password == stored_password


# ================= PAGE SETUP =================

def setup_page(root, page_title):

    for widget in root.winfo_children():
        widget.destroy()

    root.unbind("<Return>")
    root.title(f"Fresh vs Rotten Fruit Detection | {page_title}")
    root.geometry("1150x750")
    root.minsize(950, 650)
    root.configure(fg_color=BG)


# ================= HEADER =================

def add_header(parent):

    ctk.CTkLabel(
        parent,
        text="◈  FRUIT DETECTION SYSTEM",
        font=("Arial", 28, "bold"),
        text_color=CYAN
    ).pack(pady=(35, 5))

    ctk.CTkLabel(
        parent,
        text="SMART FRUIT CLASSIFICATION PLATFORM",
        font=("Arial", 12, "bold"),
        text_color=MUTED
    ).pack(pady=(0, 20))


# ================= FOOTER =================

def add_footer(parent):

    ctk.CTkLabel(
        parent,
        text="POWERED BY KNN MACHINE LEARNING",
        font=("Arial", 10, "bold"),
        text_color=MUTED
    ).pack(pady=20)


# ================= LOGIN PAGE =================

def authentication_page(root, on_login):

    setup_page(root, "Login")

    main = ctk.CTkFrame(
        root,
        fg_color=BG,
        corner_radius=0
    )
    main.pack(fill="both", expand=True)

    add_header(main)

    card = ctk.CTkFrame(
        main,
        width=440,
        height=490,
        fg_color=CARD,
        corner_radius=20,
        border_width=1,
        border_color=BORDER
    )

    card.pack(expand=True)
    card.pack_propagate(False)

    ctk.CTkLabel(
        card,
        text="LOGIN",
        font=("Arial", 26, "bold"),
        text_color=CYAN
    ).pack(pady=(35, 8))

    ctk.CTkLabel(
        card,
        text="Access your account",
        font=("Arial", 12),
        text_color=MUTED
    ).pack(pady=(0, 30))

    # Username

    ctk.CTkLabel(
        card,
        text="USERNAME",
        font=("Arial", 11, "bold"),
        text_color=MUTED
    ).pack(anchor="w", padx=45)

    username_entry = ctk.CTkEntry(
        card,
        width=350,
        height=43,
        placeholder_text="Enter your username",
        fg_color="#0B1628",
        border_color=BORDER,
        text_color=WHITE
    )
    username_entry.pack(pady=(7, 20))

    # Password

    ctk.CTkLabel(
        card,
        text="PASSWORD",
        font=("Arial", 11, "bold"),
        text_color=MUTED
    ).pack(anchor="w", padx=45)

    password_frame = ctk.CTkFrame(
        card,
        fg_color="transparent",
        width=350,
        height=43
    )
    password_frame.pack(pady=(7, 25))
    password_frame.pack_propagate(False)

    password_entry = ctk.CTkEntry(
        password_frame,
        width=295,
        height=43,
        placeholder_text="Enter your password",
        show="*",
        fg_color="#0B1628",
        border_color=BORDER,
        text_color=WHITE
    )
    password_entry.pack(side="left", fill="y")

    visible = False

    def toggle_password():

        nonlocal visible

        visible = not visible

        password_entry.configure(
            show="" if visible else "*"
        )

        eye_button.configure(
            text="◉" if visible else "👁"
        )

    eye_button = ctk.CTkButton(
        password_frame,
        text="👁",
        width=50,
        height=43,
        fg_color="#172B43",
        hover_color="#263D58",
        text_color=CYAN,
        command=toggle_password
    )
    eye_button.pack(side="right")

    # Login function

    def login():

        username = username_entry.get().strip()
        password = password_entry.get()

        if not username or not password:

            messagebox.showwarning(
                "Missing Information",
                "Please enter your username and password."
            )
            return

        try:

            if login_user(username, password):

                root.unbind("<Return>")
                on_login(username)

            else:

                messagebox.showerror(
                    "Login Failed",
                    "Invalid username or password."
                )

        except Exception as error:

            messagebox.showerror(
                "Login Error",
                str(error)
            )

    # Login button

    ctk.CTkButton(
        card,
        text="LOGIN TO DASHBOARD  →",
        width=350,
        height=48,
        corner_radius=10,
        fg_color=BLUE,
        hover_color="#09658A",
        text_color=WHITE,
        font=("Arial", 14, "bold"),
        command=login
    ).pack(pady=(0, 15))

    ctk.CTkLabel(
        card,
        text="Registered users only",
        font=("Arial", 10),
        text_color=MUTED
    ).pack(pady=(0, 12))

    # Create account option

    ctk.CTkLabel(
        card,
        text="Don't have an account?",
        font=("Arial", 11),
        text_color=MUTED
    ).pack(pady=(5, 8))

    ctk.CTkButton(
        card,
        text="CREATE NEW ACCOUNT  +",
        width=350,
        height=45,
        corner_radius=10,
        fg_color="#087F62",
        hover_color="#096B54",
        text_color=WHITE,
        font=("Arial", 13, "bold"),
        command=lambda: register_page(root, on_login)
    ).pack()

    root.bind("<Return>", lambda event: login())
    username_entry.focus()

    add_footer(main)


# ================= REGISTRATION PAGE =================

def register_page(root, on_login):

    setup_page(root, "Create Account")

    main = ctk.CTkFrame(
        root,
        fg_color=BG,
        corner_radius=0
    )
    main.pack(fill="both", expand=True)

    add_header(main)

    card = ctk.CTkFrame(
        main,
        width=440,
        height=490,
        fg_color=CARD,
        corner_radius=20,
        border_width=1,
        border_color=BORDER
    )

    card.pack(expand=True)
    card.pack_propagate(False)

    # Back to login

    ctk.CTkButton(
        card,
        text="← BACK TO LOGIN",
        width=125,
        height=35,
        fg_color="#172B43",
        hover_color="#263D58",
        text_color=WHITE,
        font=("Arial", 11, "bold"),
        command=lambda: authentication_page(root, on_login)
    ).pack(anchor="w", padx=25, pady=(20, 0))

    ctk.CTkLabel(
        card,
        text="CREATE ACCOUNT",
        font=("Arial", 24, "bold"),
        text_color=GREEN
    ).pack(pady=(25, 8))

    ctk.CTkLabel(
        card,
        text="Register a new account",
        font=("Arial", 12),
        text_color=MUTED
    ).pack(pady=(0, 25))

    # New username

    ctk.CTkLabel(
        card,
        text="NEW USERNAME",
        font=("Arial", 11, "bold"),
        text_color=MUTED
    ).pack(anchor="w", padx=45)

    username_entry = ctk.CTkEntry(
        card,
        width=350,
        height=43,
        placeholder_text="Create a username",
        fg_color="#0B1628",
        border_color=BORDER,
        text_color=WHITE
    )
    username_entry.pack(pady=(7, 18))

    # New password

    ctk.CTkLabel(
        card,
        text="NEW PASSWORD",
        font=("Arial", 11, "bold"),
        text_color=MUTED
    ).pack(anchor="w", padx=45)

    password_frame = ctk.CTkFrame(
        card,
        fg_color="transparent",
        width=350,
        height=43
    )
    password_frame.pack(pady=(7, 20))
    password_frame.pack_propagate(False)

    password_entry = ctk.CTkEntry(
        password_frame,
        width=295,
        height=43,
        placeholder_text="Create a password",
        show="*",
        fg_color="#0B1628",
        border_color=BORDER,
        text_color=WHITE
    )
    password_entry.pack(side="left", fill="y")

    visible = False

    def toggle_password():

        nonlocal visible

        visible = not visible

        password_entry.configure(
            show="" if visible else "*"
        )

        eye_button.configure(
            text="◉" if visible else "👁"
        )

    eye_button = ctk.CTkButton(
        password_frame,
        text="👁",
        width=50,
        height=43,
        fg_color="#172B43",
        hover_color="#263D58",
        text_color=CYAN,
        command=toggle_password
    )
    eye_button.pack(side="right")

    # Register function

    def register():

        username = username_entry.get().strip()
        password = password_entry.get()

        if not username or not password:

            messagebox.showwarning(
                "Missing Information",
                "Please enter a new username and password."
            )
            return

        if len(username) < 3:

            messagebox.showwarning(
                "Invalid Username",
                "Username must contain at least 3 characters."
            )
            return

        if len(password) < 8:

            messagebox.showwarning(
                "Weak Password",
                "Password must contain at least 8 characters."
            )
            return

        try:

            if register_user(username, password):

                messagebox.showinfo(
                    "Account Created",
                    "Account created successfully!\nPlease log in."
                )

                authentication_page(root, on_login)

            else:

                messagebox.showerror(
                    "Username Exists",
                    "This username is already registered.\n"
                    "Please choose another username."
                )

        except Exception as error:

            messagebox.showerror(
                "Registration Error",
                str(error)
            )

    # Create account button

    ctk.CTkButton(
        card,
        text="CREATE NEW ACCOUNT  +",
        width=350,
        height=48,
        corner_radius=10,
        fg_color="#087F62",
        hover_color="#096B54",
        text_color=WHITE,
        font=("Arial", 14, "bold"),
        command=register
    ).pack(pady=(0, 12))

    ctk.CTkLabel(
        card,
        text="Minimum 8 characters password",
        font=("Arial", 10),
        text_color=MUTED
    ).pack()

    username_entry.focus()

    add_footer(main)


# ================= COMPATIBILITY =================

def welcome_page(root, on_login):
    authentication_page(root, on_login)