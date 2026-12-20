
import tkinter as tk
from pathlib import Path
from PIL import Image, ImageDraw, ImageTk


ASSETS = Path(__file__).parent.parent / "assets"


# Load image and change its size
def load_image(canvas, path, width, height, circle=False, fade=1.0):

    file = ASSETS / path

    if not file.exists():
        print(f"Image not found: {file}")
        return None

    size = (max(1, round(width)), max(1, round(height)))
    image = Image.open(file).convert("RGBA").resize(size, Image.LANCZOS)

    # Remove the black corners around male and female
    if circle:
        mask = Image.new("L", size, 0)
        ImageDraw.Draw(mask).ellipse(
            [2, 2, size[0] - 3, size[1] - 3], fill=255
        )
        image.putalpha(mask)

    # Make the waves lighter
    if fade < 1:
        image.putalpha(image.getchannel("A").point(lambda a: int(a * fade)))

    photo = ImageTk.PhotoImage(image)
    canvas.photos.append(photo)

    return photo


# Draw a card with rounded corners
def rounded_card(canvas, x1, y1, x2, y2, r, color, border):

    points = [
        x1 + r, y1, x1 + r, y1, x2 - r, y1, x2 - r, y1, x2, y1,
        x2, y1 + r, x2, y1 + r, x2, y2 - r, x2, y2 - r, x2, y2,
        x2 - r, y2, x2 - r, y2, x1 + r, y2, x1 + r, y2, x1, y2,
        x1, y2 - r, x1, y2 - r, x1, y1 + r, x1, y1 + r, x1, y1
    ]

    canvas.create_polygon(points, smooth=True, fill=color, outline=border)


# Create statistics card
def stat_card(canvas, s, y, title, value, color, line, image, symbol=""):

    rounded_card(canvas, 25 * s, y * s, 655 * s, (y + 105) * s,
                 22 * s, color, line)

    middle = (y + 52) * s

    # Circle behind the students icon
    if not symbol:
        canvas.create_oval(48 * s, middle - 39 * s, 126 * s, middle + 39 * s,
                           fill="#C9DCFF", outline="")

    if image is not None:
        canvas.create_image(87 * s, middle, image=image)

    canvas.create_line(150 * s, (y + 20) * s, 150 * s, (y + 85) * s,
                       fill=line, width=2)

    canvas.create_text(175 * s, (y + 32) * s, text=title, anchor="w",
                       fill="#122A6B", font=("Arial", -int(19 * s), "bold"))

    canvas.create_text(175 * s, (y + 72) * s, text=str(value), anchor="w",
                       fill="#0B1F4D", font=("Arial", -int(40 * s), "bold"))

    # Male or female sign on the right
    if symbol:
        canvas.create_text(590 * s, middle, text=symbol, fill=line,
                           font=("Segoe UI Symbol", -int(80 * s), "bold"))


# Draw Home page
def draw_home(canvas, total, male, female):

    width = canvas.winfo_width()
    height = canvas.winfo_height()
    s = min(width / 680, height / 600)

    canvas.delete("all")
    canvas.photos = []

    # Waves: top left and bottom right
    top = load_image(canvas, "images/wave_top.png", 190 * s, 200 * s,
                     fade=0.35)
    bottom = load_image(canvas, "images/wave_bottom.png", 380 * s, 200 * s,
                        fade=0.6)

    if top is not None:
        canvas.create_image(0, 0, image=top, anchor="nw")

    if bottom is not None:
        canvas.create_image(width, height, image=bottom, anchor="se")

    # Page title
    canvas.create_text(25 * s, 34 * s, text="Dashboard", anchor="w",
                       fill="#0B1F4D", font=("Arial", -int(34 * s), "bold"))

    canvas.create_text(25 * s, 66 * s, text="Overview of your students",
                       anchor="w", fill="#34467A",
                       font=("Arial", -int(16 * s)))

    # Graduation cap
    cap = load_image(canvas, "images/graduate.png", 85 * s, 85 * s)

    if cap is not None:
        canvas.create_image(655 * s, 47 * s, image=cap, anchor="e")

    # Statistics cards
    stat_card(canvas, s, 95, "Total Students", total, "#DCE9FF", "#8FB6F5",
              load_image(canvas, "dashboard icons/students.png",
                         58 * s, 58 * s))

    stat_card(canvas, s, 212, "Male Students", male, "#DEF8EA", "#6FCBA5",
              load_image(canvas, "images/male.png", 82 * s, 82 * s,
                         circle=True), "♂")

    
    stat_card(canvas, s, 329, "Female Students", female, "#EEE2FF", "#A98BEA",
                load_image(canvas, "images/female.png", 82 * s, 82 * s,
                            circle=True), "♀")

        # Welcome section
    rounded_card(canvas, 25 * s, 446 * s, 655 * s, 521 * s, 22 * s,
                    "#DDEAFF", "#B7CFFA")

    canvas.create_text(50 * s, 473 * s, text="Welcome to UniTrack!",
                        anchor="w", fill="#122A6B",
                        font=("Arial", -int(18 * s), "bold"))

    canvas.create_text(
            50 * s, 499 * s, anchor="w", fill="#34467A",
            text="Manage your students and track their information easily.",
            font=("Arial", -int(14 * s))
        )


# Home page function
def home_page(parent, total=0, male=0, female=0):

    canvas = tk.Canvas(parent, bg="#EAF1FC", highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # Draw again when the window size changes
    canvas.bind(
        "<Configure>",
        lambda event: draw_home(canvas, total, male, female)
    )
