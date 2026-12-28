
import customtkinter as ctk

from database import get_stats, get_recent_detections
from analytics import analytics_page
from settings import settings_page


# ROBOTICS COLOR THEME
BG = "#080F1E"
SIDEBAR = "#0B1628"
CARD = "#111F33"
CARD_HOVER = "#172B43"
CYAN = "#00D9FF"
BLUE = "#087FAD"
GREEN = "#20E69A"
RED = "#FF647C"
WHITE = "#EAF8FF"
MUTED = "#91A9BE"
BORDER = "#263D58"


def dashboard_page(
    root,
    username,
    on_logout,
    on_detect,
    on_history,
    on_analytics,
    on_settings
):

    # Clear previous screen
    for widget in root.winfo_children():
        widget.destroy()

    root.title("Fresh vs Rotten Fruit Detection System")
    root.geometry("1250x750")
    root.minsize(1000, 650)
    root.configure(fg_color=BG)

    # Main layout
    main = ctk.CTkFrame(
        root,
        fg_color=BG,
        corner_radius=0
    )
    main.pack(fill="both", expand=True)

    total, fresh, rotten = get_stats(username)

    # SIDEBAR
    sidebar = ctk.CTkFrame(
        main,
        width=245,
        fg_color=SIDEBAR,
        corner_radius=0
    )
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    # Logo
    logo = ctk.CTkFrame(
        sidebar,
        fg_color="transparent"
    )
    logo.pack(fill="x", padx=20, pady=(30, 35))

    ctk.CTkLabel(
        logo,
        text="◈",
        font=("Arial", 38, "bold"),
        text_color=CYAN
    ).pack(side="left", padx=(0, 10))

    ctk.CTkLabel(
        logo,
        text="FRUIT DETECTION",
        font=("Arial", 19, "bold"),
        text_color=WHITE
    ).pack(side="left")

    ctk.CTkLabel(
        sidebar,
        text="CONTROL PANEL",
        font=("Arial", 11, "bold"),
        text_color=MUTED
    ).pack(anchor="w", padx=22, pady=(0, 12))

    # Menu button function
    def menu_button(text, command=None, active=False):

        ctk.CTkButton(
            sidebar,
            text=text,
            height=46,
            corner_radius=10,
            anchor="w",
            fg_color="#12334A" if active else "transparent",
            hover_color="#183B54",
            text_color=CYAN if active else WHITE,
            font=("Arial", 14, "bold" if active else "normal"),
            command=command
        ).pack(fill="x", padx=14, pady=5)

    menu_button(
        "⌂   Dashboard",
        active=True
    )

    menu_button(
        "◎   Detect Fruit",
        command=on_detect
    )

    ctk.CTkLabel(
        sidebar,
        text="MANAGEMENT",
        font=("Arial", 11, "bold"),
        text_color=MUTED
    ).pack(anchor="w", padx=22, pady=(28, 12))

    menu_button(
        "▤   Detection History",
        command=on_history
    )

    menu_button(
        "▥   Analytics & Reports",
        command=on_analytics
    )

    menu_button(
        "⚙   Settings",
        command=on_settings
    )

    # System status
    status = ctk.CTkFrame(
        sidebar,
        fg_color="#10283A",
        corner_radius=12,
        border_width=1,
        border_color=BORDER
    )
    status.pack(
        side="bottom",
        fill="x",
        padx=14,
        pady=(10, 15)
    )

    ctk.CTkLabel(
        status,
        text="●  SYSTEM ONLINE",
        text_color=GREEN,
        font=("Arial", 12, "bold")
    ).pack(anchor="w", padx=13, pady=(12, 3))

    ctk.CTkLabel(
        status,
        text="KNN MODEL READY",
        text_color=MUTED,
        font=("Arial", 10)
    ).pack(anchor="w", padx=13, pady=(0, 12))

    # Logout
    ctk.CTkButton(
        sidebar,
        text="↪   LOGOUT",
        height=42,
        corner_radius=10,
        fg_color="#492333",
        hover_color="#713047",
        text_color="#FF9CAF",
        font=("Arial", 13, "bold"),
        command=on_logout
    ).pack(
        side="bottom",
        fill="x",
        padx=14,
        pady=8
    )

    # MAIN CONTENT
    content = ctk.CTkFrame(
        main,
        fg_color=BG,
        corner_radius=0
    )
    content.pack(
        side="left",
        fill="both",
        expand=True,
        padx=30,
        pady=25
    )

    # Header
    header = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )
    header.pack(fill="x", pady=(0, 25))

    header_left = ctk.CTkFrame(
        header,
        fg_color="transparent"
    )
    header_left.pack(side="left")

    ctk.CTkLabel(
        header_left,
        text="CONTROL DASHBOARD",
        font=("Arial", 27, "bold"),
        text_color=WHITE
    ).pack(anchor="w")

    ctk.CTkLabel(
        header_left,
        text=f"Welcome, {username} | Fruit Detection System",
        font=("Arial", 13),
        text_color=MUTED
    ).pack(anchor="w", pady=(5, 0))

    ctk.CTkLabel(
        header,
        text="● SYSTEM ONLINE",
        font=("Arial", 12, "bold"),
        text_color=GREEN
    ).pack(side="right", padx=10)

    # STATISTICS
    stats_frame = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )
    stats_frame.pack(fill="x", pady=(0, 22))

    card_data = [
        ("TOTAL SCANS", total, "Images analyzed", CYAN, "▣"),
        ("FRESH FRUITS", fresh, "Fresh predictions", GREEN, "✓"),
        ("ROTTEN FRUITS", rotten, "Rotten predictions", RED, "⚠")
    ]

    for heading, number, description, color, symbol in card_data:

        card = ctk.CTkFrame(
            stats_frame,
            fg_color=CARD,
            corner_radius=15,
            border_width=1,
            border_color=BORDER
        )
        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=7
        )

        ctk.CTkLabel(
            card,
            text=symbol,
            font=("Arial", 25, "bold"),
            text_color=color
        ).pack(anchor="w", padx=18, pady=(16, 2))

        ctk.CTkLabel(
            card,
            text=heading,
            font=("Arial", 11, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=18, pady=(5, 0))

        ctk.CTkLabel(
            card,
            text=str(number),
            font=("Arial", 34, "bold"),
            text_color=color
        ).pack(anchor="w", padx=18, pady=(3, 0))

        ctk.CTkLabel(
            card,
            text=description,
            font=("Arial", 11),
            text_color=MUTED
        ).pack(anchor="w", padx=18, pady=(0, 17))

    # DETECTION PANEL
    detect_panel = ctk.CTkFrame(
        content,
        fg_color="#10283A",
        corner_radius=18,
        border_width=1,
        border_color=BLUE
    )
    detect_panel.pack(fill="x", pady=(0, 22))

    ctk.CTkLabel(
        detect_panel,
        text="◈  FRUIT CLASSIFICATION",
        font=("Arial", 20, "bold"),
        text_color=CYAN
    ).pack(anchor="w", padx=24, pady=(20, 8))

    ctk.CTkLabel(
        detect_panel,
        text="Upload a fruit image and let the KNN model analyze its quality.",
        font=("Arial", 13),
        text_color="#B0C9D8"
    ).pack(anchor="w", padx=24, pady=(0, 14))

    ctk.CTkButton(
        detect_panel,
        text="START DETECTION   →",
        height=45,
        width=230,
        corner_radius=10,
        fg_color=BLUE,
        hover_color="#09658A",
        text_color=WHITE,
        font=("Arial", 14, "bold"),
        command=on_detect
    ).pack(anchor="w", padx=24, pady=(0, 20))

    # RECENT ACTIVITY
    activity = ctk.CTkFrame(
        content,
        fg_color=CARD,
        corner_radius=15,
        border_width=1,
        border_color=BORDER
    )
    activity.pack(fill="both", expand=True)

    ctk.CTkLabel(
        activity,
        text="RECENT DETECTION ACTIVITY",
        font=("Arial", 17, "bold"),
        text_color=WHITE
    ).pack(anchor="w", padx=20, pady=(16, 10))

    records = get_recent_detections(
        username,
        limit=5
    )

    if not records:

        ctk.CTkLabel(
            activity,
            text="No detection records available yet.",
            font=("Arial", 13),
            text_color=MUTED
        ).pack(anchor="w", padx=20, pady=15)

    else:

        for image_path, prediction, confidence, created_at in records:

            filename = image_path.replace("\\", "/").split("/")[-1]

            row = ctk.CTkFrame(
                activity,
                fg_color=CARD_HOVER,
                corner_radius=8
            )
            row.pack(fill="x", padx=15, pady=4)

            result_color = GREEN if prediction == "Fresh" else RED

            ctk.CTkLabel(
                row,
                text=filename,
                font=("Arial", 12),
                text_color=WHITE
            ).pack(side="left", padx=12, pady=10)

            ctk.CTkLabel(
                row,
                text=prediction.upper(),
                font=("Arial", 11, "bold"),
                text_color=result_color
            ).pack(side="left", padx=15)

            confidence_text = (
                f"{confidence:.2f}%"
                if confidence is not None else "N/A"
            )

            ctk.CTkLabel(
                row,
                text=confidence_text,
                font=("Arial", 11),
                text_color=CYAN
            ).pack(side="right", padx=15)

            ctk.CTkLabel(
                row,
                text=created_at,
                font=("Arial", 10),
                text_color=MUTED
            ).pack(side="right", padx=10)
