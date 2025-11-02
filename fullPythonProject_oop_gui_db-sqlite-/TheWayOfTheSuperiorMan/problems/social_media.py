import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtGui import QFont, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt
from appDesign import selectProblem  # Adjust import as necessary

class SocialMediaAdviceApp(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setWindowTitle('Social Media Addiction Solutions')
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
            "1. Set Time Limits: Decide how much time you want to spend on social media each day and stick to it.",
            "2. Turn Off Notifications: Disable social media notifications to reduce distractions.",
            "3. Create No-Screen Zones: Designate certain places or times where you don't use your phone.",
            "4. Find Hobbies: Engage in activities you enjoy, like reading or exercising.",
            "5. Use Apps to Track Usage: Use apps to monitor your social media time.",
            "6. Unfollow Unnecessary Accounts: Reduce the content you see by unfollowing non-essential accounts.",
            "7. Take Social Media Breaks: Try taking short breaks from social media.",
            "8. Be Mindful: Ask yourself why you want to open a social media app.",
            "9. Seek Support: Talk to friends or family if you need help reducing social media use."
        ]

        youtube_links = [
            ("How to Overcome Social Media Addiction", "https://www.youtube.com/watch?v=zmWFUXDJo-g"),
            ("Tips to Reduce Social Media Use", "https://www.youtube.com/watch?v=Jr3ha03MsK0"),
            ("Finding Balance in a Digital World", "https://www.youtube.com/watch?v=aSxQ5KJtKs8")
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
    window = SocialMediaAdviceApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
