import os
import random
import sys

from PySide6 import QtCore, QtGui, QtWidgets

from backend.randomizer import BuildRandomizer


class Main(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        # Safe Path Handling
        root = os.path.dirname(os.path.dirname(__file__))
        assets_path = os.path.join(root, 'assets')

        # Spinner
        self.phase = 0
        self.phase_spin = 0
        self.max_phase_spins = 15
        self.spin_timer = QtCore.QTimer(self)
        self.spin_timer.setInterval(100)
        self.spin_timer.timeout.connect(self._spin_step)
        self.current_item_index = 0

        # init backend
        self.randomizer = BuildRandomizer()
        self.randomizer.load_data()
        self.final_build = None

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
        self.randomize_btn = QtWidgets.QPushButton("Randomize Build")
        self.randomize_btn.setFixedHeight(36)
        self.randomize_btn.setCursor(QtCore.Qt.PointingHandCursor)
        self.randomize_btn.setStyleSheet("""
            QPushButton {
                font-size: 14px;
                font-weight: bold;
                border-radius: 8px;
                padding: 6px 20px;
            }
        """)

        button_layout = QtWidgets.QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.randomize_btn)
        button_layout.addStretch()

        content_layout.addLayout(left_panel)
        content_layout.addLayout(items_container)
        root_layout.addLayout(content_layout)
        root_layout.addStretch()
        root_layout.addLayout(button_layout)

        self.randomize_btn.clicked.connect(self.start_randomize)

    @QtCore.Slot()
    def start_randomize(self):
        if self.spin_timer.isActive():
            return

        self.final_build = self.randomizer.randomize()

        self.phase = 0
        self.phase_spin = 0

        self.randomize_btn.setEnabled(False)
        self.spin_timer.start()

    @staticmethod
    def _set_pixmap(label, path, size):
        label.setPixmap(
            QtGui.QPixmap(path).scaled(
                size, size,
                QtCore.Qt.KeepAspectRatio,
                QtCore.Qt.SmoothTransformation
            )
        )

    def _spin_step(self):
        # Champion
        if self.phase == 0:
            if self.phase_spin < self.max_phase_spins:
                self._set_pixmap(
                    self.character,
                    random.choice(self.randomizer.champions),
                    128
                )
                self.phase_spin += 1
                return

            self._set_pixmap(self.character, self.final_build[0], 128)
            self.phase += 1
            self.phase_spin = 0
            return

        # Role
        if self.phase == 1:
            if self.phase_spin < self.max_phase_spins // 2:
                self.role.setText(random.choice(self.randomizer.roles))
                self.phase_spin += 1
                return

            self.role.setText(self.final_build[1])
            self.phase += 1
            self.phase_spin = 0
            return

        # Spell D
        if self.phase == 2:
            if self.phase_spin < self.max_phase_spins:
                self._set_pixmap(
                    self.spell1,
                    random.choice(self.randomizer.spells),
                    64
                )
                self.phase_spin += 1
                return

            self._set_pixmap(self.spell1, self.final_build[2], 64)
            self.phase += 1
            self.phase_spin = 0
            return

        # Spell F
        if self.phase == 3:
            if self.phase_spin < self.max_phase_spins:
                self._set_pixmap(
                    self.spell2,
                    random.choice(self.randomizer.spells),
                    64
                )
                self.phase_spin += 1
                return

            self._set_pixmap(self.spell2, self.final_build[3], 64)
            self.phase += 1
            self.phase_spin = 0
            self.current_item_index = 0
            return

        # Items
        if 4 <= self.phase <= 9:
            if self.phase_spin < self.max_phase_spins:
                self._set_pixmap(
                    self.items[self.current_item_index],
                    random.choice(self.randomizer.items),
                    64
                )
                self.phase_spin += 1
                return

            self._set_pixmap(
                self.items[self.current_item_index],
                self.final_build[4][self.current_item_index],
                64
            )

            self.phase += 1
            self.phase_spin = 0
            self.current_item_index += 1
            return

        self.spin_timer.stop()
        self.randomize_btn.setEnabled(True)


if __name__ == '__main__':
    app = QtWidgets.QApplication([])

    widget = Main()
    widget.show()

    sys.exit(app.exec())
