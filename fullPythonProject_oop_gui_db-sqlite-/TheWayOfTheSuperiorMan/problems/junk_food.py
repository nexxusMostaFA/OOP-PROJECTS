import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtGui import QFont, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt
from appDesign import selectProblem  # Adjust import as necessary

class JunkFoodAdviceApp(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setWindowTitle('Junk Food Reduction Solutions')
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
            "1. Plan Your Meals: Prepare healthy meals and snacks ahead of time.",
            "2. Avoid Keeping Junk Food at Home: Keep your kitchen stocked with healthy options.",
            "3. Read Food Labels: Check for added sugars and unhealthy ingredients.",
            "4. Stay Hydrated: Drink water instead of sugary drinks.",
            "5. Find Healthy Alternatives: Swap junk food with fruits, nuts, or yogurt.",
            "6. Eat Regularly: Don't skip meals to avoid cravings.",
            "7. Practice Mindful Eating: Pay attention to what you eat and enjoy every bite.",
            "8. Manage Stress: Stress can lead to unhealthy eating habits.",
            "9. Set Realistic Goals: Gradually reduce junk food intake to make sustainable changes."
        ]

        youtube_links = [
            ("How to Stop Eating Junk Food", "https://www.youtube.com/watch?v=EjBiMZJGX_Q"),
            ("Healthy Snack Alternatives", "https://www.youtube.com/watch?v=Gpovqj8pJYU"),
            ("Mindful Eating Tips", "https://www.youtube.com/watch?v=xVOs18wEJb0")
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
    window = JunkFoodAdviceApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
