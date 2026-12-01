import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QPushButton, QVBoxLayout,QMessageBox, QLabel)


class InfoNotification(QMessageBox):
    def __init__(self, parent, text: str):
        super().__init__(parent)
        self.setIcon(QMessageBox.Icon.Information)
        self.setWindowTitle("Aqparat")
        self.setText(text)


class WarningNotification(QMessageBox):
    def __init__(self, parent, text: str):
        super().__init__(parent)
        self.setIcon(QMessageBox.Icon.Warning)
        self.setWindowTitle("Eskertu")
        self.setText(text)


class ErrorNotification(QMessageBox):
    def __init__(self, parent, text: str):
        super().__init__(parent)
        self.setIcon(QMessageBox.Icon.Critical)
        self.setWindowTitle("Qate")
        self.setText(text)


class NotificationCreator:
    def create_notification(self, parent, text: str):
        raise NotImplementedError

    def notify(self, parent, text: str):
        box = self.create_notification(parent, text)
        box.exec()


class MainWindow(QWidget):
    def __init__(self, creators: dict[str, NotificationCreator]):
        super().__init__()

        self.setWindowTitle("Habarlamalar")
        

        layout = QVBoxLayout(self)

        self.result_label = QLabel("...")
        layout.addWidget(self.result_label)

        for title, creator in creators.items():
            btn = QPushButton(title)

            btn.clicked.connect(lambda _, c=creator, t=title:self.show_notification(c, t))
            self.resize(300, 200)
            layout.addWidget(btn)

    def show_notification(self, creator, title):
        self.result_label.setText(f"Нәтиже: {title} хабарламасы")

        creator.notify(self, f"{title} habarlamasy")


class InfoCreator(NotificationCreator):
    def create_notification(self, parent, text):
        return InfoNotification(parent, text)


class WarningCreator(NotificationCreator):
    def create_notification(self, parent, text):
        return WarningNotification(parent, text)


class ErrorCreator(NotificationCreator):
    def create_notification(self, parent, text):
        return ErrorNotification(parent, text)


if __name__ == '__main__':
    app = QApplication(sys.argv)

    creators = {
        "Information": InfoCreator(),
        "Warning": WarningCreator(),
        "Error": ErrorCreator()
    }

    window = MainWindow(creators)
    window.show()

    sys.exit(app.exec())