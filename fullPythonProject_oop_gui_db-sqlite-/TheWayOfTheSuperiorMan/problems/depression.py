import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtGui import QFont, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt
from appDesign import selectProblem  # Assuming this is your import for handling navigation

class DepressionAdviceApp(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setWindowTitle('Depression Management Solutions')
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
            "1. Talk to Someone: Sharing your feelings with a friend or family member.",
            "2. Professional Help: Seek therapy or counseling for support.",
            "3. Stay Active: Engage in regular physical activity to boost your mood.",
            "4. Set Small Goals: Accomplishing small tasks can improve your confidence.",
            "5. Eat Well: A balanced diet helps maintain your physical and mental health.",
            "6. Avoid Alcohol and Drugs: These can worsen depression symptoms.",
            "7. Practice Mindfulness: Techniques like meditation can reduce stress.",
            "8. Get Enough Sleep: Aim for 7-9 hours of sleep each night.",
            "9. Engage in Hobbies: Find activities that you enjoy to keep your mind occupied."
        ]

        youtube_links = [
            ("How to Deal with Depression", "https://www.youtube.com/watch?v=1Kc1IjXtF38"),
            ("Meditation for Depression", "https://www.youtube.com/watch?v=1vx8iUvfyCY"),
            ("Exercise and Mental Health", "https://www.youtube.com/watch?v=dSf71aYVNn4")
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
        self.set_background_image()
        super().resizeEvent(event)

    def go_back(self):
        self.close()
        self.previous_screen = selectProblem.ChooseProblemScreen()
        self.previous_screen.show()

def main():
    app = QApplication(sys.argv)
    window = DepressionAdviceApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
