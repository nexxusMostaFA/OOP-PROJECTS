from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox
from PyQt5.QtGui import QFont, QPalette, QColor, QPixmap
from PyQt5.QtCore import Qt
from appDesign import welcomeScreen2
from database import persons_database


class SignInScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.db = persons_database.Database()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Sign In Screen")
        self.setGeometry(400, 400, 400, 400)

        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("#8A2BE2"))
        self.setPalette(palette)

        main_layout = QVBoxLayout()

        # Set the background image
        self.setAutoFillBackground(True)
        self.background_label = QLabel(self)  # Make it an instance variable
        self.pixmap = QPixmap(r"C:\Users\mostafa\Pictures\Screenshots\Screenshot 2024-08-24 132716.png")
        self.background_label.setPixmap(self.pixmap)
        self.background_label.setScaledContents(True)
        self.background_label.setGeometry(0, 0, self.width(), self.height())
        self.background_label.lower()

        welcome_label = QLabel("PLEASE, FILL ALL INFO")
        welcome_label.setFont(QFont("Arial", 20, QFont.Bold))
        welcome_label.setStyleSheet("color: white;")
        welcome_label.setAlignment(Qt.AlignCenter)

        name_label = QLabel("Name")
        name_label.setFont(QFont("Arial", 14))
        name_label.setStyleSheet("color: white;")

        self.name_entry = QLineEdit()
        self.name_entry.setFont(QFont("Arial", 12))
        self.name_entry.setFixedWidth(200)

        password_label = QLabel("Password")
        password_label.setFont(QFont("Arial", 14))
        password_label.setStyleSheet("color: white;")

        self.password_entry = QLineEdit()
        self.password_entry.setFont(QFont("Arial", 12))
        self.password_entry.setFixedWidth(200)
        self.password_entry.setEchoMode(QLineEdit.Password)

        id_label = QLabel("ID")
        id_label.setFont(QFont("Arial", 14))
        id_label.setStyleSheet("color: white;")

        self.id_entry = QLineEdit()
        self.id_entry.setFont(QFont("Arial", 12))
        self.id_entry.setFixedWidth(200)

        sign_in_button = QPushButton("Sign In")
        sign_in_button.setFont(QFont("Arial", 16))
        sign_in_button.setStyleSheet("background-color: #FF0000; color: #FFFFFF; padding: 10px;")
        sign_in_button.setFixedSize(150, 50)
        sign_in_button.setCursor(Qt.PointingHandCursor)
        sign_in_button.clicked.connect(self.sign)

        main_layout.addStretch(1)
        main_layout.addWidget(welcome_label)
        main_layout.addStretch(1)
        main_layout.addWidget(name_label, alignment=Qt.AlignCenter)
        main_layout.addWidget(self.name_entry, alignment=Qt.AlignCenter)
        main_layout.addWidget(password_label, alignment=Qt.AlignCenter)
        main_layout.addWidget(self.password_entry, alignment=Qt.AlignCenter)
        main_layout.addWidget(id_label, alignment=Qt.AlignCenter)
        main_layout.addWidget(self.id_entry, alignment=Qt.AlignCenter)
        main_layout.addStretch(1)
        main_layout.addWidget(sign_in_button, alignment=Qt.AlignCenter)
        main_layout.addStretch(1)

        self.setLayout(main_layout)

    def resizeEvent(self, event):
        """Adjust the background label size on window resize."""
        self.background_label.setGeometry(0, 0, self.width(), self.height())
        super().resizeEvent(event)

    def sign(self):
        # Get the input values
        name = self.name_entry.text()
        password = self.password_entry.text()
        id_value = self.id_entry.text()

        print(f"Name: {name}, Password: {password}, ID: {id_value}")  # Debug print statement

        # Check user credentials
        self.db=persons_database.Database()
        result = self.db.check_user(name, password, id_value)  # Corrected method call

        if result == 3:
            QMessageBox.information(self, "Success", "Sign In Successful", QMessageBox.Ok)
            self.close()
            self.w1 = welcomeScreen2.WelcomeScreen()
            self.w1.show()
        elif result == 2:
            QMessageBox.warning(self, "Error", "ID does not match", QMessageBox.Ok)
        elif result == 1:
            QMessageBox.warning(self, "Error", "Password does not match", QMessageBox.Ok)
        else:
            QMessageBox.critical(self, "Error", "Invalid data", QMessageBox.Ok)


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    sign_in_screen = SignInScreen()
    sign_in_screen.show()
    sys.exit(app.exec_())

