import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PyQt5.QtGui import QFont, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt
from appDesign import selectProblem, showAdvices

class WelcomeScreen(QWidget):
    def __init__(self):
        super().__init__()

        # Set up the window
        self.setWindowTitle("Welcome Screen")
        self.setGeometry(100, 100, 800, 500)  # Adjust the window size for a more spacious look
        self.setupUI()

    def setupUI(self):
        # Set the background image
        self.background_image_path = r"C:\Users\mostafa\Pictures\Screenshots\Screenshot 2024-08-24 132716.png"
        self.set_background_image()

        # Overlay layout for content
        overlay_layout = QVBoxLayout(self)
        overlay_layout.setContentsMargins(0, 0, 0, 0)
        overlay_layout.setAlignment(Qt.AlignTop)

        # Create a label for the welcome message
        welcome_label = QLabel("WELCOME, WHAT'S YOUR PROBLEM ?", self)
        welcome_label.setFont(QFont('Arial', 24, QFont.Bold))
        welcome_label.setAlignment(Qt.AlignCenter)
        welcome_label.setStyleSheet("color: white; margin-top: 40px;")  # Add margin for spacing

        # Create buttons
        choose_problem_button = QPushButton('CHOOSE PROBLEM', self)
        show_solutions_button = QPushButton('SHOW ADVICES', self)

        # Connect buttons to functions
        choose_problem_button.clicked.connect(self.choose_problem)
        show_solutions_button.clicked.connect(self.show_solutions)

        # Style the buttons to be black
        button_style = """
            QPushButton {
                font-size: 20px;
                padding: 15px;
                background-color: black;  /* Black color */
                color: white;
                border-radius: 10px;
                border: 2px solid white;
            }
            QPushButton:hover {
                background-color: #333333;  /* Darker gray for hover effect */
            }
        """
        choose_problem_button.setStyleSheet(button_style)
        show_solutions_button.setStyleSheet(button_style)

        # Create layout for buttons
        button_layout = QHBoxLayout()
        button_layout.setAlignment(Qt.AlignCenter)
        button_layout.setSpacing(20)  # Add spacing between buttons
        button_layout.addWidget(choose_problem_button)
        button_layout.addWidget(show_solutions_button)

        # Add widgets to the overlay layout
        overlay_layout.addWidget(welcome_label)
        overlay_layout.addSpacing(50)  # Add spacing to move buttons down
        overlay_layout.addLayout(button_layout)

    def set_background_image(self):
        # Set the background image
        self.background_image = QPixmap(self.background_image_path)
        self.set_palette()

    def set_palette(self):
        # Adjust the background image to fit the window size
        background_image = self.background_image.scaled(self.size(), Qt.IgnoreAspectRatio, Qt.SmoothTransformation)
        palette = QPalette()
        palette.setBrush(QPalette.Background, QBrush(background_image))
        self.setPalette(palette)

    def resizeEvent(self, event):
        # Handle resizing of the window and adjust the background image size
        self.set_palette()
        super().resizeEvent(event)

    # Define the functions for button actions
    def choose_problem(self):
        print("Choose Problem button clicked")
        self.close()
        self.v = selectProblem.ChooseProblemScreen()
        self.v.show()

    def show_solutions(self):
        print("Show Solutions button clicked")
        self.close()
        self.v1 = showAdvices.ShowAdviceScreen()
        self.v1.show()

def main():
    app = QApplication(sys.argv)
    window = WelcomeScreen()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
