
import customtkinter as ctk
from tkinter import filedialog, messagebox
from database import get_stats, get_recent_detections
import csv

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


def analytics_page(root, username, on_back):

    for widget in root.winfo_children():
        widget.destroy()

    root.title("Fresh vs Rotten Fruit Detection | Analytics")
    root.geometry("1250x750")
    root.configure(fg_color=BG)

    total, fresh, rotten = get_stats(username)

    fresh_percent = (fresh / total * 100) if total else 0
    rotten_percent = (rotten / total * 100) if total else 0

    main = ctk.CTkFrame(root, fg_color=BG, corner_radius=0)
    main.pack(fill="both", expand=True, padx=30, pady=25)

    header = ctk.CTkFrame(main, fg_color="transparent")
    header.pack(fill="x", pady=(0, 25))

    ctk.CTkLabel(
        header,
        text="ANALYTICS & REPORTS",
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

    # Statistics cards
    stats_frame = ctk.CTkFrame(main, fg_color="transparent")
    stats_frame.pack(fill="x", pady=(0, 22))

    cards = [
        ("TOTAL DETECTIONS", total, CYAN),
        ("FRESH FRUITS", fresh, GREEN),
        ("ROTTEN FRUITS", rotten, RED)
    ]

    for heading, number, color in cards:
        card = ctk.CTkFrame(
            stats_frame,
            fg_color=CARD,
            corner_radius=15,
            border_width=1,
            border_color=BORDER
        )
        card.pack(side="left", fill="both", expand=True, padx=7)

        ctk.CTkLabel(
            card,
            text=heading,
            font=("Arial", 12, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=18, pady=(18, 5))

        ctk.CTkLabel(
            card,
            text=str(number),
            font=("Arial", 34, "bold"),
            text_color=color
        ).pack(anchor="w", padx=18, pady=(0, 18))

    # Percentage analysis
    analysis_card = ctk.CTkFrame(
        main,
        fg_color=CARD,
        corner_radius=15,
        border_width=1,
        border_color=BORDER
    )
    analysis_card.pack(fill="x", pady=(0, 20))

    ctk.CTkLabel(
        analysis_card,
        text="FRESH VS ROTTEN ANALYSIS",
        font=("Arial", 18, "bold"),
        text_color=WHITE
    ).pack(anchor="w", padx=20, pady=(18, 12))

    for label, percentage, color in [
        ("Fresh Fruits", fresh_percent, GREEN),
        ("Rotten Fruits", rotten_percent, RED)
    ]:
        row = ctk.CTkFrame(analysis_card, fg_color="transparent")
        row.pack(fill="x", padx=20, pady=8)

        ctk.CTkLabel(
            row,
            text=label,
            text_color=WHITE,
            font=("Arial", 13, "bold")
        ).pack(side="left")

        ctk.CTkLabel(
            row,
            text=f"{percentage:.1f}%",
            text_color=color,
            font=("Arial", 13, "bold")
        ).pack(side="right")

        bar = ctk.CTkProgressBar(
            analysis_card,
            height=13,
            progress_color=color,
            fg_color=CARD_HOVER
        )
        bar.pack(fill="x", padx=20, pady=(0, 10))
        bar.set(percentage / 100)

    # Recent records
    records_card = ctk.CTkFrame(
        main,
        fg_color=CARD,
        corner_radius=15,
        border_width=1,
        border_color=BORDER
    )
    records_card.pack(fill="both", expand=True, pady=(0, 15))

    ctk.CTkLabel(
        records_card,
        text="DETECTION SUMMARY",
        font=("Arial", 17, "bold"),
        text_color=WHITE
    ).pack(anchor="w", padx=20, pady=(15, 8))

    records = get_recent_detections(username, limit=100)

    if not records:
        ctk.CTkLabel(
            records_card,
            text="No detection records available yet.",
            text_color=MUTED
        ).pack(anchor="w", padx=20, pady=15)
    else:
        for image_path, prediction, confidence, created_at in records[:6]:
            row = ctk.CTkFrame(
                records_card,
                fg_color=CARD_HOVER,
                corner_radius=8
            )
            row.pack(fill="x", padx=15, pady=3)

            filename = image_path.replace("\\", "/").split("/")[-1]
            color = GREEN if prediction == "Fresh" else RED

            ctk.CTkLabel(
                row,
                text=filename[:35],
                text_color=WHITE,
                font=("Arial", 11)
            ).pack(side="left", padx=10, pady=8)

            ctk.CTkLabel(
                row,
                text=str(prediction).upper(),
                text_color=color,
                font=("Arial", 11, "bold")
            ).pack(side="left", padx=10)

            confidence_text = (
                f"{confidence:.2f}%"
                if confidence is not None else "N/A"
            )

            ctk.CTkLabel(
                row,
                text=confidence_text,
                text_color=CYAN,
                font=("Arial", 11)
            ).pack(side="right", padx=12)

    def export_report():
        all_records = get_recent_detections(username, limit=100000)

        if not all_records:
            messagebox.showinfo(
                "No Data",
                "There are no detection records to export."
            )
            return

        file_path = filedialog.asksaveasfilename(
            title="Save Detection Report",
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            initialfile="fruit_detection_report.csv"
        )

        if not file_path:
            return

        try:
            with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
                writer = csv.writer(file)

                writer.writerow([
                    "Image Name",
                    "Prediction",
                    "Confidence (%)",
                    "Date and Time"
                ])

                for image_path, prediction, confidence, created_at in all_records:
                    filename = image_path.replace("\\", "/").split("/")[-1]

                    writer.writerow([
                        filename,
                        prediction,
                        confidence if confidence is not None else "N/A",
                        created_at
                    ])

            messagebox.showinfo(
                "Report Exported",
                "Your CSV report has been saved successfully."
            )

        except Exception as error:
            messagebox.showerror("Export Error", str(error))

    ctk.CTkButton(
        main,
        text="↓  EXPORT DETECTION REPORT (CSV)",
        height=45,
        fg_color=BLUE,
        hover_color="#09658A",
        font=("Arial", 13, "bold"),
        command=export_report
    ).pack(anchor="e")
