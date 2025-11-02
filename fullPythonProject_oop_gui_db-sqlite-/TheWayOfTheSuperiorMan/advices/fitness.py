import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtGui import QFont, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt
from appDesign import showAdvices

class FitnessAdviceApp(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setWindowTitle('Fitness Tips')
        self.setGeometry(100, 100, 400, 500)  # Adjust the window size

        # Load and set the background image
        self.background_image_path = r"C:\Users\mostafa\Pictures\Screenshots\Screenshot 2024-08-24 142209.png"
        self.set_background_image()

        # Main layout
        main_layout = QVBoxLayout()

        # Create a horizontal layout for the back button and add it to the main layout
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
            "1. Exercise Regularly: Aim for at least 150 minutes of moderate aerobic activity per week.",
            "2. Strength Training: Include muscle-strengthening activities on 2 or more days a week.",
            "3. Stay Hydrated: Drink plenty of water throughout the day.",
            "4. Balanced Diet: Eat a variety of foods including fruits, vegetables, and lean proteins.",
            "5. Get Enough Sleep: Aim for 7-9 hours of quality sleep each night.",
            "6. Stretching: Incorporate stretching exercises to improve flexibility and prevent injury.",
            "7. Set Goals: Set achievable fitness goals to stay motivated.",
            "8. Listen to Your Body: Rest and recover when needed to avoid overtraining.",
            "9. Enjoy Your Workouts: Find activities you enjoy to make fitness a fun part of your routine."
        ]

        youtube_links = [
            ("Beginner Workout Routine", "https://www.youtube.com/watch?v=Zb6_Y_A5jKg"),
            ("Full Body Stretching Routine", "https://www.youtube.com/watch?v=U9yO8D59vRo"),
            ("Healthy Eating Tips", "https://www.youtube.com/watch?v=s1s5VFOJztA")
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
        # Implement the go_back method to handle the button click
        print("Back button clicked")
        self.close() # Close the current window
        self.w = showAdvices.ShowAdviceScreen()
        self.w.show()

def main():
    app = QApplication(sys.argv)
    window = FitnessAdviceApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
