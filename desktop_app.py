import customtkinter as ctk

from database import initialize_database
from auth import authentication_page
from dashboard import dashboard_page
from history import history_page
from analytics import analytics_page
from settings import settings_page
from detection import detection_page

initialize_database()

root = ctk.CTk()
current_username = None


def open_dashboard(username):
    global current_username
    current_username = username

    dashboard_page(
        root,
        username,
        on_logout=logout,
        on_detect=detect_fruit,
        on_history=open_history,
        on_analytics=open_analytics,
        on_settings=open_settings
    )


def logout():
    global current_username
    current_username = None
    authentication_page(root, open_dashboard)


def open_history():
    history_page(
        root,
        current_username,
        on_back=lambda: open_dashboard(current_username)
    )


def detect_fruit():
    detection_page(
        root,
        current_username,
        on_back=lambda: open_dashboard(current_username)
    )


def open_analytics():
    analytics_page(
        root,
        current_username,
        on_back=lambda: open_dashboard(current_username)
    )


def open_settings():
    settings_page(
        root,
        current_username,
        on_back=lambda: open_dashboard(current_username)
    )


root.title("Fresh vs Rotten Fruit Detection")
root.geometry("1150x750")
root.minsize(950, 650)

authentication_page(root, open_dashboard)

root.mainloop()