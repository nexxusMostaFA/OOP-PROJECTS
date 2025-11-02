import sys
from PyQt5.QtWidgets import QApplication, QWidget, QGridLayout, QPushButton, QLabel, QHBoxLayout
from PyQt5.QtGui import QFont, QPixmap
from PyQt5.QtCore import Qt
from problems import adhd, sleeping, social_media, video_games, weak_body, junk_food, depression, confidence_decreasing
from appDesign import welcomeScreen2

class ChooseProblemScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Choose Your Problem')
        self.setGeometry(100, 100, 800, 600)
        self.setup_ui()

    def setup_ui(self):
        # Create a grid layout
        grid_layout = QGridLayout(self)

        # Background image handling
        self.setStyleSheet("""
            QWidget {
                background-image: url('C:/Users/mostafa/Pictures/Screenshots/Screenshot 2024-08-24 132716.png');
                background-repeat: no-repeat;
                background-position: center;
                background-size: cover;
            }
        """)

        # Create a QLabel for the background image
        self.background_label = QLabel(self)
        self.pixmap = QPixmap(r"C:\Users\mostafa\Pictures\Screenshots\Screenshot 2024-08-24 132716.png")
        self.background_label.setPixmap(self.pixmap)
        self.background_label.setScaledContents(True)
        self.background_label.setGeometry(self.rect())  # Fill the entire widget
        self.background_label.lower()

        # Create a top layout for the back button
        top_layout = QHBoxLayout()
        top_layout.setContentsMargins(10, 10, 10, 0)  # Margins for spacing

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

        # Add the top layout to the main grid layout
        grid_layout.addLayout(top_layout, 0, 0, 1, 2, Qt.AlignLeft | Qt.AlignTop)

        # Create a list of button texts and their corresponding methods
        buttons_info = [
            ("ADHD", self.handle_adhd),
            ("SOCIAL MEDIA", self.handle_social_media),
            ("VIDEO GAMES", self.handle_video_games),
            ("WEAK BODY", self.handle_weak_body),
            ("JUNK FOOD", self.handle_junk_food),
            ("DEPRESSION", self.handle_depression),
            ("CONFIDENCE", self.handle_confidence),
            ("SLEEPING", self.handle_sleeping)
        ]

        # Create buttons and add them to the layout
        for i, (text, handler) in enumerate(buttons_info):
            button = QPushButton(text)
            button.setFont(QFont('Arial', 14, QFont.Bold))
            button.setStyleSheet("""
                background-color: #8e44ad;
                color: white;
                border-radius: 10px;
                padding: 10px;
            """)
            button.setFixedSize(180, 80)

            # Connect each button to its respective function
            button.clicked.connect(handler)

            # Calculate the position in the grid layout
            row = i // 2 + 1  # Start from row 1
            col = i % 2
            grid_layout.addWidget(button, row, col, Qt.AlignCenter)

        self.setLayout(grid_layout)

    def resizeEvent(self, event):
        # Adjust background image size to match the widget size
        self.background_label.setGeometry(self.rect())
        super().resizeEvent(event)

    def go_back(self):
        # Implement this method if you have a parent screen or another navigation logic
        print("Back button clicked")
        self.close()
        self.w = welcomeScreen2.WelcomeScreen()
        self.w.show()

    # Specific functions for each problem button
    def handle_adhd(self):
        print("You selected: ADHD")
        self.close()
        self.w = adhd.ADHDAdviceApp()
        self.w.show()

    def handle_social_media(self):
        print("You selected: Social Media")
        self.close()
        self.w = social_media.SocialMediaAdviceApp()
        self.w.show()

    def handle_video_games(self):
        print("You selected: Video Games")
        self.close()
        self.w = video_games.VideoGameAdviceApp()
        self.w.show()

    def handle_weak_body(self):
        print("You selected: Weak Body")
        self.close()
        self.w = weak_body.WeakBodyAdviceApp()
        self.w.show()

    def handle_junk_food(self):
        print("You selected: Junk Food")
        self.close()
        self.w = junk_food.JunkFoodAdviceApp()
        self.w.show()

    def handle_depression(self):
        print("You selected: Depression")
        self.close()
        self.w = depression.DepressionAdviceApp()
        self.w.show()

    def handle_confidence(self):
        print("You selected: Confidence")
        self.close()
        self.w = confidence_decreasing.ConfidenceAdviceApp()
        self.w.show()

    def handle_sleeping(self):
        print("You selected: Sleeping")
        self.close()
        self.w = sleeping.SleepingAdviceApp()
        self.w.show()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    screen = ChooseProblemScreen()
    screen.show()
    sys.exit(app.exec_())
