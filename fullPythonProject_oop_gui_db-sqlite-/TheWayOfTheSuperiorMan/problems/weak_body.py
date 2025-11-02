import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtGui import QFont, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt
from appDesign import selectProblem  # Adjust import as necessary

class WeakBodyAdviceApp(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setWindowTitle('Weak Body Improvement Solutions')
        self.setGeometry(100, 100, 400, 500)  # Adjust the window size

        # Load and set the background image
        self.background_image_path = r"C:\Users\mostafa\Pictures\Screenshots\Screenshot 2024-08-24 142209.png"
        self.set_background_image()

        # Main layout
        main_layout = QVBoxLayout()

        # Create a horizontal layout for the back button
        top_layout = QHBoxLayout()
        top_layout.setContentsMargins(10, 10, 10, 0)  # Margins for spacing
        top_layout.setSpacing(0)  # No spacing between button and the left edge

        # Back Button
        back_button = QPushButton("Back")
        back_button.setFixedSize(80, 30)  # Set a smaller size for the button
        back_button.setStyleSheet("""
            QPushButton {
                background-color: red;
                color: white;
                border-radius: 5px;
                font: bold 14px;
                padding: 5px;
            }
            QPushButton:hover {
                background-color: darkred;
            }
        """)
        back_button.clicked.connect(self.go_back)
        top_layout.addWidget(back_button)

        # Add the top layout to the main layout
        main_layout.addLayout(top_layout)

        # Create advice labels
        advice_list = [
            "1. Regular Exercise: Start with light exercises and gradually increase intensity.",
            "2. Balanced Diet: Eat a variety of foods rich in proteins, vitamins, and minerals.",
            "3. Stay Hydrated: Drink plenty of water throughout the day.",
            "4. Get Enough Sleep: Aim for 7-9 hours of sleep per night to help recovery.",
            "5. Avoid Overtraining: Give your body time to rest and recover.",
            "6. Strength Training: Include exercises like squats, push-ups, and lifting weights.",
            "7. Consistent Routine: Stick to a regular exercise schedule.",
            "8. Listen to Your Body: Don't ignore pain; rest if needed.",
            "9. Seek Professional Guidance: Consult a trainer or physiotherapist for personalized advice."
        ]

        youtube_links = [
            ("Beginner Strength Training Routine", "https://www.youtube.com/watch?v=2tM1LFFxeKg"),
            ("Nutrition Tips for Building Strength", "https://www.youtube.com/watch?v=yzkPAcEGjbs"),
            ("Hydration and Exercise", "https://www.youtube.com/watch?v=3bf9B6j-Vl0")
        ]

        for advice in advice_list:
            label = QLabel(advice)
            label.setFont(QFont('Arial', 15))
            label.setStyleSheet("color: white;")  # Set text color to contrast with the background
            main_layout.addWidget(label)

        # Create a clearer and larger label for "Useful YouTube Links"
        youtube_label = QLabel("Useful YouTube Links:")
        youtube_label.setFont(QFont('Arial', 18, QFont.Bold))  # Set a bigger and bold font
        youtube_label.setStyleSheet("color: yellow;")  # Change the color to stand out
        main_layout.addWidget(youtube_label)

        for title, url in youtube_links:
            # Set each link as a clickable QLabel with HTML formatting
            link_label = QLabel(f'<a href="{url}" style="color: white;">{title}</a>')
            link_label.setFont(QFont('Arial', 12))
            link_label.setTextFormat(Qt.RichText)
            link_label.setTextInteractionFlags(Qt.TextBrowserInteraction)
            link_label.setOpenExternalLinks(True)
            link_label.setStyleSheet("color: white;")
            main_layout.addWidget(link_label)

        self.setLayout(main_layout)

    def set_background_image(self):
        background_image = QPixmap(self.background_image_path)
        background_image = background_image.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)

        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(background_image))
        self.setPalette(palette)

    def resizeEvent(self, event):
        # Handle resizing of the window and adjust the background image size
        self.set_background_image()
        super().resizeEvent(event)

    def go_back(self):
        # Navigate back to the previous screen
        self.close()
        self.previous_screen = selectProblem.ChooseProblemScreen()  # Adjust as needed
        self.previous_screen.show()

def main():
    app = QApplication(sys.argv)
    window = WeakBodyAdviceApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
