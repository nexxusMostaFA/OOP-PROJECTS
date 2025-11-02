import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtGui import QFont, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt
from appDesign import showAdvices

class TestosteroneAdviceApp(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setWindowTitle('Testosterone Tips')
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
            "1. Regular Exercise: Engage in strength training and high-intensity interval training (HIIT).",
            "2. Balanced Diet: Include healthy fats, protein, and vegetables in your diet.",
            "3. Quality Sleep: Aim for 7-9 hours of restful sleep each night.",
            "4. Manage Stress: Practice stress-reducing techniques like meditation or yoga.",
            "5. Healthy Weight: Maintain a healthy weight to support hormonal balance.",
            "6. Avoid Alcohol and Drugs: Excessive alcohol and drug use can lower testosterone levels.",
            "7. Stay Hydrated: Drink plenty of water throughout the day.",
            "8. Get Sunlight: Sun exposure helps in vitamin D production, which supports testosterone levels.",
            "9. Consult a Healthcare Provider: Seek medical advice if you have concerns about your testosterone levels."
        ]

        youtube_links = [
            ("Boost Your Testosterone Naturally", "https://www.youtube.com/watch?v=RI4gwPlb_dI"),
            ("Best Exercises for Testosterone", "https://www.youtube.com/watch?v=R2V8dmF0XtE"),
            ("Nutrition Tips for Hormone Health", "https://www.youtube.com/watch?v=PhG4-fFjyMs")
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
    window = TestosteroneAdviceApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
