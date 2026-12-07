import sys
import sqlite3

from PyQt6.QtWidgets import (QApplication, QWidget, QLineEdit, QPushButton,
                             QListWidget, QVBoxLayout, QHBoxLayout,)


class Database:
    _instance = None

    def __init__(self):
        if Database._instance is not None:
            raise RuntimeError("Database already exists")

        self.conn = sqlite3.connect(":memory:")

        self.conn.execute(
            "CREATE TABLE products(id INTEGER PRIMARY KEY, name TEXT)"
        )

        self.conn.commit()
        Database._instance = self

    @classmethod
    def instance(cls):
        if cls._instance is None:
            cls()
        return cls._instance

    def execute(self, sql, params=()):
        cur = self.conn.execute(sql, params)
        self.conn.commit()
        return cur

    def fetch_all(self, sql, params=()):
        cur = self.conn.execute(sql, params)
        return cur.fetchall()


class ProductListWidget(QListWidget):
    def refresh(self):
        self.clear()
        rows = Database.instance().fetch_all("SELECT name FROM products" )
        self.addItems([r[0] for r in rows])


class AddProductWidget(QWidget):
    def __init__(self, list_widget: ProductListWidget):
        super().__init__()
        self.list_widget = list_widget
        self.input = QLineEdit()
        btn = QPushButton("Қосу")
        btn.clicked.connect(self.add)
        layout = QHBoxLayout(self)
        layout.addWidget(self.input)
        layout.addWidget(btn)

    def add(self):
        Database.instance().execute(
            "INSERT INTO products(name) VALUES (?)", (self.input.text(),))
        self.input.clear()
        self.list_widget.refresh()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = QWidget()
    products = ProductListWidget()
    layout = QVBoxLayout(window)
    layout.addWidget(AddProductWidget(products))
    layout.addWidget(products)
    window.show()
    print(Database.instance() is Database.instance())  # True
    sys.exit(app.exec())