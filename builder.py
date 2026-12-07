import sys
from turtle import color
from PyQt6 import (
    QApplication, QWidget, QVBoxLayout,
    QLabel, QPushButton, QLineEdit
)



class WindowBuilder:
    def __init__(self):
        self.window = QWidget()
        self.layout = QVBoxLayout()
        self.window.setLayout(self.layout)

    def set_title(self, title):
        self.window.setWindowTitle(title)
        return self

    def set_size(self, width, height):
        self.window.resize(width, height)
        return self

    def add_label(self, text):
        label = QLabel(text)
        self.layout.addWidget(label)
        return self

    def add_input(self, placeholder):
        field = QLineEdit()
        field.setPlaceholderText(placeholder)
        self.layout.addWidget(field)
        return self  

    def add_button(self, text, callback=None):
        button = QPushButton(text)
        
        if callback:
            button.clicked.connect(callback)
       
        self.layout.addWidget(button)
        return self

    
    def set_dark_theme(self):
        self.window.setStyleSheet("""
        QWidget {
            background-color: #222;
            color: white;
            font-size: 14px;
        }
        QLineEdit {
            background-color: #333;
            padding: 8px;
            border: 1px solid #555;
        }
        QPushButton {
            background-color: #2563eb;
            padding: 10px;
            border-radius: 5px;
        }
        """)
        return self

    def build(self):
        return self.window


class WindowDirector:
    def __init__(self, builder):
        self.builder = builder

    def construct_login_window(self):
        return (
                self.builder
                .set_title("Login Window")
                .set_size(400, 300)
                .add_label("Username:")
                .add_input("Enter your username")
                .add_label("Password:")
                .add_input("Enter your password")
                .add_button("Login", self.login_callback)
                .set_dark_theme()
                .build()
                )

    
app = QApplication(sys.argv)

builder = WindowBuilder()
director = WindowDirector(builder)

window = director.create_login_window()
window.show()





class ButtonBuilder:
    def __init__(self, color, text):
        self.color = color
        self.text = text

class LineEditBuilder:
    def __init__(self, placeholder):
        self.placeholder = placeholder


class MainWindow:
    def __init__(self):
        self.director = WidgetDirector()

        self.vertical_layout = QVBoxLayout()

        button = self.director.create_buttons(
            color="red",
            text="button text",
        )

        line_edit = self.director.create_line_edits(
            placeholder="type your login here",
        )

        dropdown = self.director.create_dropdowns(
            items=[
                 'бірінші зат',
                 'екінші зат',
         ],
        )

        checkbox = self.director.create_checkboxes(
            text="checkbox text",
        )

        self.vertical_layout.addWidget(button)
        self.vertical_layout.addWidget(line_edit)   
        self.vertical_layout.addWidget(dropdown)
        self.vertical_layout.addWidget(checkbox)