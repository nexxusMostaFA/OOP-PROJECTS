import sys
from PyQt5.QtWidgets import QApplication, QWidget, QGridLayout, QPushButton, QLabel, QHBoxLayout
from PyQt5.QtGui import QFont, QPixmap
from PyQt5.QtCore import Qt
from appDesign import welcomeScreen2
from advices import fitness,meditation,cold_shower,spirituality,testosterone,carnevore_diet

class ShowAdviceScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Show Advice')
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
            ("Fitness", self.handle_fitness),
            ("Carnivore Diet", self.handle_carnivore_diet),
            ("Spirituality", self.handle_spirituality),
            ("Testosterone", self.handle_testosterone),
            ("Meditation", self.handle_meditation),
            ("Cold Shower", self.handle_cold_shower)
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

    # Specific functions for each advice button
    def handle_fitness(self):
        print("You selected: Fitness")
        self.close()
        self.w=fitness.FitnessAdviceApp()
        self.w.show()

    def handle_carnivore_diet(self):
        print("You selected: Carnivore Diet")
        self.close()
        self.w = carnevore_diet.CarnivoreDietAdviceApp()
        self.w.show()

    def handle_spirituality(self):
        print("You selected: Spirituality")
        self.close()
        self.w = spirituality.SpiritualityAdviceApp()
        self.w.show()

    def handle_testosterone(self):
        print("You selected: Testosterone")
        self.close()
        self.w = testosterone.TestosteroneAdviceApp()
        self.w.show()

    def handle_meditation(self):
        print("You selected: Meditation")
        self.close()
        self.w = meditation.MeditationAdviceApp()
        self.w.show()

    def handle_cold_shower(self):
        print("You selected: Cold Shower")
        self.close()
        self.w = cold_shower.ColdShowerAdviceApp()
        self.w.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    screen = ShowAdviceScreen()
    screen.show()
    sys.exit(app.exec_())
