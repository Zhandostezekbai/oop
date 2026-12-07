from PyQt6 import QtWidgets

class BaseWindowCreator(QtWidgets.QMainWindow):
    def __init__(self, window_title, lable_text, parent=None):
        super(BaseWindowCreator, self).__init__(parent)

        self.setWindowTitle(window_title)

        self.central_widget = QtWidgets.QWidgets()

        self.setCentralWidget(self.central_widget)

        layout = QtWidgets.QVBoxLayout()
        self.central_Widget.setLayout(layout)
        label = QtWidgets.QLabel(label_text)
        layout.addWidget(label)


class WindowFactory:
    def create(self,window_type,parent_window):
        if window_type == "second":
            base_window_creator = BaseWindowCreator("екінші терезе аты", "екінші терезе", parent_window)
            return base_window_creator
        elif window_type == "third":
            base_window_creator = BaseWindowCreator("ушінші терезе аты", "үшінші терезе", parent_window)
            return base_window_creator
        else:
            return ValueError("терезе типі табылмады")