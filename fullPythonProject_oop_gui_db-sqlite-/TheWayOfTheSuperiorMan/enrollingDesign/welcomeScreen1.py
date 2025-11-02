from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout
from PyQt5.QtGui import QFont, QPalette, QColor, QPixmap
from PyQt5.QtCore import Qt
from enrollingDesign import signIn, signUp

class WelcomeScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Welcome Screen")
        self.setGeometry(100, 100, 600, 400)

        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("#8A2BE2"))  # Violet color
        self.setPalette(palette)

        main_layout = QVBoxLayout()

        # Set the background image
        self.setAutoFillBackground(True)
        self.background_label = QLabel(self)  # Make it an instance variable
        self.pixmap = QPixmap(r"C:\Users\mostafa\Pictures\Screenshots\Screenshot 2024-08-24 132716.png")  # Corrected path
        self.background_label.setPixmap(self.pixmap)
        self.background_label.setScaledContents(True)
        self.background_label.lower()  # Ensure background is behind other widgets

        welcome_label = QLabel("WELCOME TO THE APP")
        welcome_label.setFont(QFont("Arial", 24, QFont.Bold))
        welcome_label.setStyleSheet("color: white;")
        welcome_label.setAlignment(Qt.AlignCenter)

        sign_in_button = QPushButton("Sign In")
        sign_in_button.setFont(QFont("Arial", 18))
        sign_in_button.setStyleSheet("background-color: #FFFFFF; color: #8A2BE2; padding: 15px;")
        sign_in_button.setFixedSize(250, 70)
        sign_in_button.setCursor(Qt.PointingHandCursor)
        sign_in_button.clicked.connect(self.sign_in)

        sign_up_label = QLabel("Sign up if you don't have an account")
        sign_up_label.setFont(QFont("Arial", 10))
        sign_up_label.setStyleSheet("color: white;")

        sign_up_button = QPushButton("Sign Up")
        sign_up_button.setFont(QFont("Arial", 14))
        sign_up_button.setStyleSheet("background-color: #FFFFFF; color: #8A2BE2; padding: 10px;")
        sign_up_button.setFixedSize(150, 50)
        sign_up_button.setCursor(Qt.PointingHandCursor)
        sign_up_button.clicked.connect(self.sign_up)

        sign_up_layout = QVBoxLayout()
        sign_up_layout.addWidget(sign_up_label)
        sign_up_layout.addWidget(sign_up_button)
        sign_up_layout.setAlignment(Qt.AlignRight)

        main_layout.addStretch(1)
        main_layout.addWidget(welcome_label, alignment=Qt.AlignCenter)
        main_layout.addStretch(1)
        main_layout.addWidget(sign_in_button, alignment=Qt.AlignCenter)
        main_layout.addStretch(1)
        main_layout.addLayout(sign_up_layout)
        main_layout.addStretch(1)

        self.setLayout(main_layout)

    def resizeEvent(self, event):
        """Adjust the background label size on window resize."""
        self.background_label.setGeometry(0, 0, self.width(), self.height())
        super().resizeEvent(event)

    def sign_in(self):
        self.sscreen = signIn.SignInScreen()
        self.sscreen.show()
        self.close()

    def sign_up(self):
        self.sign_up_screen = signUp.SignUpScreen()
        self.sign_up_screen.show()
        self.close()

if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    welcome_screen = WelcomeScreen()
    welcome_screen.show()
    sys.exit(app.exec_())
