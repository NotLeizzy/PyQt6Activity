import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout
)
from PyQt6.QtCore import Qt


class StudentGreetingApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # 1. Setup Main Window Container
        self.setWindowTitle("Student Greeting App")
        self.resize(300, 250)

        # 2. Create Widgets
        self.name_label = QLabel("Enter your name:")
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("e.g., Evan")

        self.course_label = QLabel("Enter your course:")
        self.course_input = QLineEdit()
        self.course_input.setPlaceholderText("e.g., BSCS")

        self.submit_btn = QPushButton("Submit")
        
        # Result label starts blank and will update on click
        self.result_label = QLabel("")
        # Centering the text and making it bold for emphasis
        self.result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.result_label.setStyleSheet("font-weight: bold; color: #2c3e50;")

        # 3. Connect Event Trigger (Signal to Slot)
        self.submit_btn.clicked.connect(self.display_greeting)

        # 4. Setup Layout
        layout = QVBoxLayout()
        layout.addWidget(self.name_label)
        layout.addWidget(self.name_input)
        layout.addWidget(self.course_label)
        layout.addWidget(self.course_input)
        layout.addWidget(self.submit_btn)
        layout.addWidget(self.result_label)

        # Apply layout to the window container
        self.setLayout(layout)

    def display_greeting(self):
        """Event handler for the submit button click."""
        name = self.name_input.text().strip()
        course = self.course_input.text().strip()

        # Validation to make sure fields aren't completely empty
        if name and course:
            self.result_label.setText(f"Hello, {name} from {course}!")
        else:
            self.result_label.setText("Please fill out both fields!")


# Main execution block
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StudentGreetingApp()
    window.show()
    sys.exit(app.exec())