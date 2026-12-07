
import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QComboBox,
    QListWidget, QTableWidget, QTableWidgetItem
)


# 1. Абстракция — қарапайым тапсырма
class SimpleTask:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name


# 2. Абстракция — маңызды тапсырма
class PriorityTask:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return "[ВАЖНО] " + self.name


# 3. Тізім түрінде көрсету
class ListTaskRenderer:
    def __init__(self, widget):
        self.widget = widget

    def render(self, tasks):
        self.widget.clear()

        for task in tasks:
            self.widget.addItem(task.get_name())


# 4. Кесте түрінде көрсету
class TableTaskRenderer:
    def __init__(self, widget):
        self.widget = widget

    def render(self, tasks):
        self.widget.setRowCount(0)

        for task in tasks:
            row = self.widget.rowCount()
            self.widget.insertRow(row)
            self.widget.setItem(
                row, 0, QTableWidgetItem(task.get_name())
            )


# 5. Негізгі терезе
class TaskWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Task Manager")
        self.setGeometry(300, 200, 450, 400)

        self.tasks = []

        # Негізгі орналасу
        layout = QVBoxLayout()

        # Тақырып
        title = QLabel("Тапсырмаларды басқару")
        layout.addWidget(title)

        # Тапсырма енгізу
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Тапсырма атауын енгізіңіз")
        layout.addWidget(self.task_input)

        # Тапсырма түрін таңдау
        self.type_box = QComboBox()
        self.type_box.addItems([
            "SimpleTask",
            "PriorityTask"
        ])
        layout.addWidget(self.type_box)

        # Көрсету тәсілін таңдау
        self.view_box = QComboBox()
        self.view_box.addItems([
            "List",
            "Table"
        ])
        layout.addWidget(self.view_box)

        # Қосу батырмасы
        add_button = QPushButton("Тапсырма қосу")
        add_button.clicked.connect(self.add_task)
        layout.addWidget(add_button)

        # Тізім
        self.list_widget = QListWidget()
        layout.addWidget(self.list_widget)

        # Кесте
        self.table_widget = QTableWidget()
        self.table_widget.setColumnCount(1)
        self.table_widget.setHorizontalHeaderLabels(["Тапсырма"])
        layout.addWidget(self.table_widget)

        # Тазалау батырмасы
        clear_button = QPushButton("Тазалау")
        clear_button.clicked.connect(self.clear_tasks)
        layout.addWidget(clear_button)

        self.setLayout(layout)

        self.change_view()

        self.view_box.currentIndexChanged.connect(
            self.change_view
        )

    # Тапсырма қосу
    def add_task(self):

        name = self.task_input.text()

        if name == "":
            return

        if self.type_box.currentText() == "SimpleTask":
            task = SimpleTask(name)
        else:
            task = PriorityTask(name)

        self.tasks.append(task)

        self.task_input.clear()

        self.show_tasks()

    # Тапсырмаларды көрсетуpy
    def show_tasks(self):

        if self.view_box.currentText() == "List":
            renderer = ListTaskRenderer(self.list_widget)
        else:
            renderer = TableTaskRenderer(self.table_widget)

        renderer.render(self.tasks)

    # Көрсету тәсілін өзгерту
    def change_view(self):

        if self.view_box.currentText() == "List":
            self.list_widget.show()
            self.table_widget.hide()
        else:
            self.list_widget.hide()
            self.table_widget.show()

        self.show_tasks()

    # Барлық тапсырманы тазалау
    def clear_tasks(self):

        self.tasks.clear()

        self.list_widget.clear()
        self.table_widget.setRowCount(0)


# Бағдарламаны іске қосу
app = QApplication(sys.argv)

window = TaskWindow()
window.show()

sys.exit(app.exec())
