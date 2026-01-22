import os
import sys

from PySide6 import QtCore, QtGui, QtWidgets

from backend.randomizer import BuildRandomizer


class Main(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        # Safe Path Handling
        root = os.path.dirname(os.path.dirname(__file__))
        assets_path = os.path.join(root, 'assets')

        # init backend
        self.randomizer = BuildRandomizer()
        self.randomizer.load_data()

        # App Props
        self.setFixedSize(400, 400)
        self.setWindowTitle("League of Legends Build Randomizer")
        self.setWindowIcon(QtGui.QIcon(os.path.join(assets_path, 'unknown.png')))

        # Root Layout
        root_layout = QtWidgets.QVBoxLayout(self)
        root_layout.setContentsMargins(20, 20, 20, 20)
        root_layout.setSpacing(10)

        # Content Layout
        content_layout = QtWidgets.QHBoxLayout()
        content_layout.setSpacing(30)

        # Left Panel
        left_panel = QtWidgets.QVBoxLayout()
        left_panel.setSpacing(8)
        left_panel.setContentsMargins(0, 10, 0, 0)
        left_panel.setAlignment(QtCore.Qt.AlignTop)

        self.character = QtWidgets.QLabel()
        self.character.setFixedSize(128, 128)
        self.character.setPixmap(
            QtGui.QPixmap(os.path.join(assets_path, 'unknown.png')).scaled(
                128, 128,
                QtCore.Qt.KeepAspectRatio,
                QtCore.Qt.SmoothTransformation
            )
        )

        self.role = QtWidgets.QLabel("???")
        self.role.setStyleSheet("font-size: 24px; font-weight: bold;")

        self.spell1 = QtWidgets.QLabel()
        self.spell1.setFixedSize(64, 64)
        self.spell1.setPixmap(
            QtGui.QPixmap(os.path.join(assets_path, 'unknown.png')).scaled(
                64, 64,
                QtCore.Qt.KeepAspectRatio,
                QtCore.Qt.SmoothTransformation
            )
        )

        self.spell2 = QtWidgets.QLabel()
        self.spell2.setFixedSize(64, 64)
        self.spell2.setPixmap(
            QtGui.QPixmap(os.path.join(assets_path, 'unknown.png')).scaled(
                64, 64,
                QtCore.Qt.KeepAspectRatio,
                QtCore.Qt.SmoothTransformation
            )
        )

        left_panel.addWidget(self.character)
        left_panel.addWidget(self.role)
        left_panel.addWidget(self.spell1)
        left_panel.addWidget(self.spell2)

        # Right Pannel
        items_container = QtWidgets.QVBoxLayout()
        items_container.setContentsMargins(0, 180, 0, 0)
        items_container.setAlignment(QtCore.Qt.AlignTop)

        items_layout = QtWidgets.QGridLayout()
        items_layout.setSpacing(4)
        items_layout.setContentsMargins(0, 0, 0, 0)
        items_layout.setAlignment(QtCore.Qt.AlignLeft)

        self.items = []

        for i in range(6):
            item = QtWidgets.QLabel()
            item.setFixedSize(64, 64)
            item.setPixmap(
                QtGui.QPixmap(os.path.join(assets_path, 'unknown.png')).scaled(
                    64, 64,
                    QtCore.Qt.KeepAspectRatio,
                    QtCore.Qt.SmoothTransformation
                )
            )
            self.items.append(item)

            items_layout.addWidget(item, i // 3, i % 3)

        items_container.addLayout(items_layout)

        # Button
        randomize_btn = QtWidgets.QPushButton("Randomize Build")
        randomize_btn.setFixedHeight(36)
        randomize_btn.setCursor(QtCore.Qt.PointingHandCursor)
        randomize_btn.setStyleSheet("""
            QPushButton {
                font-size: 14px;
                font-weight: bold;
                border-radius: 8px;
                padding: 6px 20px;
            }
        """)

        button_layout = QtWidgets.QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(randomize_btn)
        button_layout.addStretch()

        content_layout.addLayout(left_panel)
        content_layout.addLayout(items_container)
        root_layout.addLayout(content_layout)
        root_layout.addStretch()
        root_layout.addLayout(button_layout)

        randomize_btn.clicked.connect(self.randomize_controller)

    @QtCore.Slot()
    def randomize_controller(self):
        rand_build = self.randomizer.randomize()

        self.character.setPixmap(
            QtGui.QPixmap(rand_build[0]).scaled(
                128, 128,
                QtCore.Qt.KeepAspectRatio,
                QtCore.Qt.SmoothTransformation
            )
        )
        self.role.setText(rand_build[1])
        self.spell1.setPixmap(
            QtGui.QPixmap(rand_build[2]).scaled(
                64, 64,
                QtCore.Qt.KeepAspectRatio,
                QtCore.Qt.SmoothTransformation
            )
        )
        self.spell2.setPixmap(
            QtGui.QPixmap(rand_build[3]).scaled(
                64, 64,
                QtCore.Qt.KeepAspectRatio,
                QtCore.Qt.SmoothTransformation
            )
        )

        innr_items = rand_build[4]
        for i in range(len(self.items)):
            self.items[i].setPixmap(
                QtGui.QPixmap(innr_items[i]).scaled(
                    64, 64,
                    QtCore.Qt.KeepAspectRatio,
                    QtCore.Qt.SmoothTransformation
                )
            )


if __name__ == '__main__':
    app = QtWidgets.QApplication([])

    widget = Main()
    widget.show()

    sys.exit(app.exec())
