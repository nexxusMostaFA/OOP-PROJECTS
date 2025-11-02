import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtGui import QFont, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt
from appDesign import selectProblem

class ADHDAdviceApp(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setWindowTitle('ADHD Advices')
        self.setGeometry(100, 100, 400, 500)

        self.background_image_path = r"C:\Users\mostafa\Pictures\Screenshots\Screenshot 2024-08-24 142209.png"
        self.set_background_image()

        main_layout = QVBoxLayout()

        top_layout = QHBoxLayout()
        top_layout.setContentsMargins(10, 10, 10, 0)
        top_layout.setSpacing(0)

        back_button = QPushButton("Back")
        back_button.setFixedSize(80, 30)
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

        main_layout.addLayout(top_layout)

        advice_list = [
            "1. Medication: Stimulants like Ritalin can help improve focus.",
            "2. Therapy: Talking with a therapist to manage behavior.",
            "3. School Support: Extra help in school, like more time on tests.",
            "4. Healthy Habits: Exercise and good diet help the brain.",
            "5. Mindfulness: Relaxation techniques like meditation.",
            "6. Stay Organized: Use planners and to-do lists.",
            "7. Get Support: Talk to others with ADHD.",
            "8. Use Helpful Apps: Apps for reminders and organization.",
            "9. Reduce Distractions: Create a quiet space for work."
        ]

        youtube_links = [
            ("Mindfulness for ADHD", "https://www.youtube.com/watch?v=QkiW1tPP02s"),
            ("ADHD Tips and Tricks", "https://www.youtube.com/watch?v=cvxULrV5qT4"),
            ("Organizing with ADHD", "https://www.youtube.com/watch?v=0YoYFvpV5gQ")
        ]

        for advice in advice_list:
            label = QLabel(advice)
            label.setFont(QFont('Arial', 15))
            label.setStyleSheet("color: white;")
            main_layout.addWidget(label)

        youtube_label = QLabel("Useful YouTube Links:")
        youtube_label.setFont(QFont('Arial', 18, QFont.Bold))
        youtube_label.setStyleSheet("color: yellow;")
        main_layout.addWidget(youtube_label)

        for title, url in youtube_links:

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

        print("Back button clicked")
        self.close()
        self.w = selectProblem.ChooseProblemScreen()
        self.w.show()


def main():
    app = QApplication(sys.argv)
    window = ADHDAdviceApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
