
import customtkinter as ctk
from database import get_recent_detections
import os

BG = "#080F1E"
SIDEBAR = "#0B1628"
CARD = "#111F33"
CYAN = "#00D9FF"
GREEN = "#20E69A"
RED = "#FF647C"
WHITE = "#EAF8FF"
MUTED = "#91A9BE"
BORDER = "#263D58"


def history_page(root, username, on_back):

    for widget in root.winfo_children():
        widget.destroy()

    records = get_recent_detections(username, limit=100000)

    main = ctk.CTkFrame(root, fg_color=BG)
    main.pack(fill="both", expand=True)

    # Header
    header = ctk.CTkFrame(main, fg_color=SIDEBAR, height=80)
    header.pack(fill="x", padx=25, pady=(20, 15))
    header.pack_propagate(False)

    ctk.CTkLabel(
        header,
        text="DETECTION HISTORY",
        font=("Arial", 25, "bold"),
        text_color=CYAN
    ).pack(side="left", padx=25, pady=20)

    ctk.CTkButton(
        header,
        text="← Dashboard",
        command=on_back,
        fg_color="#263D58",
        hover_color="#087FAD",
        width=130
    ).pack(side="right", padx=20)

    # Statistics
    stats = ctk.CTkFrame(main, fg_color="transparent")
    stats.pack(fill="x", padx=25, pady=10)

    total = len(records)
    fresh = sum(1 for r in records if str(r[1]).lower() == "fresh")
    rotten = sum(1 for r in records if str(r[1]).lower() == "rotten")

    def stat_card(parent, title, value, color):
        card = ctk.CTkFrame(
            parent,
            fg_color=CARD,
            corner_radius=15,
            border_width=1,
            border_color=BORDER
        )
        card.pack(side="left", fill="x", expand=True, padx=8)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 14),
            text_color=MUTED
        ).pack(pady=(18, 5))

        ctk.CTkLabel(
            card,
            text=str(value),
            font=("Arial", 30, "bold"),
            text_color=color
        ).pack(pady=(0, 18))

    stat_card(stats, "TOTAL DETECTIONS", total, CYAN)
    stat_card(stats, "FRESH FRUITS", fresh, GREEN)
    stat_card(stats, "ROTTEN FRUITS", rotten, RED)

    # Search and filter
    controls = ctk.CTkFrame(main, fg_color="transparent")
    controls.pack(fill="x", padx=33, pady=(20, 12))

    search_entry = ctk.CTkEntry(
        controls,
        placeholder_text="Search by image filename...",
        height=42,
        width=350,
        fg_color=CARD,
        border_color=BORDER,
        text_color=WHITE
    )
    search_entry.pack(side="left", padx=(0, 12))

    filter_menu = ctk.CTkOptionMenu(
        controls,
        values=["All", "Fresh", "Rotten"],
        width=140,
        height=42,
        fg_color="#087FAD",
        button_color="#075E80",
        button_hover_color="#064B66"
    )
    filter_menu.pack(side="left")

    # Records heading
    ctk.CTkLabel(
        main,
        text="Recent Detection Records",
        font=("Arial", 19, "bold"),
        text_color=WHITE
    ).pack(anchor="w", padx=35, pady=(10, 8))

    # Scrollable records area
    scroll = ctk.CTkScrollableFrame(
        main,
        fg_color=SIDEBAR,
        corner_radius=15
    )
    scroll.pack(fill="both", expand=True, padx=25, pady=(0, 20))

    def show_records():

        for widget in scroll.winfo_children():
            widget.destroy()

        search_text = search_entry.get().strip().lower()
        selected_filter = filter_menu.get()

        filtered = []

        for record in records:
            image_path, prediction, confidence, created_at = record

            filename = os.path.basename(image_path)
            prediction_text = str(prediction).capitalize()

            if search_text and search_text not in filename.lower():
                continue

            if selected_filter != "All":
                if prediction_text.lower() != selected_filter.lower():
                    continue

            filtered.append(record)

        if not filtered:
            ctk.CTkLabel(
                scroll,
                text="No matching detection records found.",
                font=("Arial", 16),
                text_color=MUTED
            ).pack(pady=45)
            return

        for index, record in enumerate(filtered, start=1):

            image_path, prediction, confidence, created_at = record

            filename = os.path.basename(image_path)
            prediction_text = str(prediction).capitalize()

            status_color = (
                GREEN if prediction_text == "Fresh" else RED
            )

            confidence_text = (
                f"{confidence:.2f}%"
                if confidence is not None else "N/A"
            )

            card = ctk.CTkFrame(
                scroll,
                fg_color=CARD,
                corner_radius=13,
                border_width=1,
                border_color=BORDER
            )
            card.pack(fill="x", padx=12, pady=7)

            # Record number
            ctk.CTkLabel(
                card,
                text=f"#{index:03d}",
                font=("Arial", 16, "bold"),
                text_color=CYAN,
                width=65
            ).pack(side="left", padx=15, pady=18)

            # Image information
            info = ctk.CTkFrame(card, fg_color="transparent")
            info.pack(side="left", fill="x", expand=True, pady=12)

            ctk.CTkLabel(
                info,
                text=filename,
                font=("Arial", 15, "bold"),
                text_color=WHITE,
                anchor="w"
            ).pack(anchor="w")

            ctk.CTkLabel(
                info,
                text=f"Date & Time: {created_at}",
                font=("Arial", 12),
                text_color=MUTED,
                anchor="w"
            ).pack(anchor="w", pady=(5, 0))

            # Confidence
            confidence_frame = ctk.CTkFrame(
                card,
                fg_color="transparent",
                width=120
            )
            confidence_frame.pack(side="left", padx=10)

            ctk.CTkLabel(
                confidence_frame,
                text="CONFIDENCE",
                font=("Arial", 10, "bold"),
                text_color=MUTED
            ).pack()

            ctk.CTkLabel(
                confidence_frame,
                text=confidence_text,
                font=("Arial", 16, "bold"),
                text_color=CYAN
            ).pack(pady=4)

            # Status
            ctk.CTkLabel(
                card,
                text=prediction_text.upper(),
                font=("Arial", 12, "bold"),
                text_color=status_color,
                fg_color="#0B1628",
                corner_radius=8,
                width=95,
                height=35
            ).pack(side="right", padx=18, pady=18)

    ctk.CTkButton(
        controls,
        text="Search",
        command=show_records,
        height=42,
        fg_color=CYAN,
        text_color=BG,
        hover_color="#00AFCB"
    ).pack(side="left", padx=12)

    ctk.CTkButton(
        controls,
        text="Refresh",
        command=show_records,
        height=42,
        fg_color="#263D58",
        hover_color="#087FAD"
    ).pack(side="left")

    search_entry.bind(
        "<Return>",
        lambda event: show_records()
    )

    filter_menu.configure(command=lambda value: show_records())

    show_records()
