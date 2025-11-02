from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox
from PyQt5.QtGui import QFont, QPalette, QColor, QPixmap
from PyQt5.QtCore import Qt
from database import persons_database

from enrollingDesign import signIn


class SignUpScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.db = persons_database.Database()  # Initialize the database object
        self.initUI()

    def initUI(self):
        # Set up the window
        self.setWindowTitle("Sign Up Screen")
        self.setGeometry(100, 100, 400, 400)

        # Set the violet background color
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("#8A2BE2"))  # Violet color
        self.setPalette(palette)

        # Create the layout
        main_layout = QVBoxLayout()

        # Set the background image
        self.setAutoFillBackground(True)
        self.background_label = QLabel(self)
        self.pixmap = QPixmap(r"C:\Users\mostafa\Pictures\Screenshots\Screenshot 2024-08-24 132716.png")
        self.background_label.setPixmap(self.pixmap)
        self.background_label.setScaledContents(True)
        self.background_label.setGeometry(0, 0, self.width(), self.height())
        self.background_label.lower()  # Ensure background is behind other widgets

        # Create the top label
        top_label = QLabel("PLEASE, FILL ALL THE DATA")
        top_label.setFont(QFont("Arial", 20, QFont.Bold))
        top_label.setStyleSheet("color: white;")
        top_label.setAlignment(Qt.AlignCenter)

        # Create the labels and line edits for Name, Password, ID, and Problem
        name_label = QLabel("Name")
        name_label.setFont(QFont("Arial", 14))
        name_label.setStyleSheet("color: white;")

        self.name_entry = QLineEdit()
        self.name_entry.setFont(QFont("Arial", 12))
        self.name_entry.setFixedWidth(250)

        password_label = QLabel("Password")
        password_label.setFont(QFont("Arial", 14))
        password_label.setStyleSheet("color: white;")

        self.password_entry = QLineEdit()
        self.password_entry.setFont(QFont("Arial", 12))
        self.password_entry.setFixedWidth(250)
        self.password_entry.setEchoMode(QLineEdit.Password)  # To hide the password input

        id_label = QLabel("ID")
        id_label.setFont(QFont("Arial", 14))
        id_label.setStyleSheet("color: white;")

        self.id_entry = QLineEdit()
        self.id_entry.setFont(QFont("Arial", 12))
        self.id_entry.setFixedWidth(250)

        problem_label = QLabel("Problem")
        problem_label.setFont(QFont("Arial", 14))
        problem_label.setStyleSheet("color: white;")

        self.problem_entry = QLineEdit()
        self.problem_entry.setFont(QFont("Arial", 12))
        self.problem_entry.setFixedWidth(250)

        submit_button = QPushButton("Submit Data")
        submit_button.setFont(QFont("Arial", 14))
        submit_button.setStyleSheet("background-color: #FF0000; color: #FFFFFF; padding: 10px;")
        submit_button.setFixedSize(150, 50)
        submit_button.setCursor(Qt.PointingHandCursor)
        submit_button.clicked.connect(self.submit_data)

        # Add widgets to the main layout
        main_layout.addStretch(1)
        main_layout.addWidget(top_label)
        main_layout.addStretch(1)
        main_layout.addWidget(name_label, alignment=Qt.AlignCenter)
        main_layout.addWidget(self.name_entry, alignment=Qt.AlignCenter)
        main_layout.addWidget(password_label, alignment=Qt.AlignCenter)
        main_layout.addWidget(self.password_entry, alignment=Qt.AlignCenter)
        main_layout.addWidget(id_label, alignment=Qt.AlignCenter)
        main_layout.addWidget(self.id_entry, alignment=Qt.AlignCenter)
        main_layout.addWidget(problem_label, alignment=Qt.AlignCenter)
        main_layout.addWidget(self.problem_entry, alignment=Qt.AlignCenter)
        main_layout.addStretch(1)
        main_layout.addWidget(submit_button, alignment=Qt.AlignCenter)
        main_layout.addStretch(1)

        self.setLayout(main_layout)

    def resizeEvent(self, event):
        """Adjust the background label size on window resize."""
        self.background_label.setGeometry(0, 0, self.width(), self.height())
        super().resizeEvent(event)

    def submit_data(self):
        name = self.name_entry.text()
        password = self.password_entry.text()
        id_value = self.id_entry.text()
        problem = self.problem_entry.text()

        if not name or not password or not id_value or not problem:
            QMessageBox.warning(self, "Input Error", "Please fill all the fields", QMessageBox.Ok)
            return

        try:
            self.db.insert(name, password, id_value, problem)
            QMessageBox.information(self, "Success", "DATA INSERTED SUCCESSFULLY", QMessageBox.Ok)

            self.close()
            self.w1 = signIn.SignInScreen()
            self.w1.show()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to insert data: {e}", QMessageBox.Ok)


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    sign_up_screen = SignUpScreen()
    sign_up_screen.show()
    sys.exit(app.exec_())
