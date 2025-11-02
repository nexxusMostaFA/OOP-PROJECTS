import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtGui import QFont, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt
from appDesign import selectProblem  # Adjust import as necessary

class SleepingAdviceApp(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setWindowTitle('Sleeping Improvement Solutions')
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
            "1. Stick to a Sleep Schedule: Go to bed and wake up at the same time every day.",
            "2. Create a Relaxing Bedtime Routine: Engage in calming activities before bed.",
            "3. Limit Screen Time: Avoid screens at least an hour before bedtime.",
            "4. Make Your Bedroom Comfortable: Keep it cool, dark, and quiet.",
            "5. Avoid Heavy Meals Before Bed: Eat light in the evening and avoid caffeine.",
            "6. Exercise Regularly: Engage in physical activity during the day to help sleep.",
            "7. Manage Stress: Practice relaxation techniques like deep breathing or meditation.",
            "8. Avoid Naps During the Day: If needed, keep naps short and early.",
            "9. Seek Professional Help: If sleep problems persist, consult a healthcare provider."
        ]

        youtube_links = [
            ("Tips for Better Sleep", "https://www.youtube.com/watch?v=93OVyL0y3FM"),
            ("Relaxation Techniques for Sleep", "https://www.youtube.com/watch?v=a2LpjceyEbU"),
            ("Understanding Sleep and Insomnia", "https://www.youtube.com/watch?v=W2IYAEK0FCA")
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
    window = SleepingAdviceApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
