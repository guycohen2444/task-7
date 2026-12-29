import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)

AUTHOR_NAME = "Guy Cohen"
AUTHOR_EMAIL = "guycohen24444@gmail.com"
LINKEDIN_URL = "https://www.linkedin.com/in/guy-cohen-4294a6366/"
GITHUB_REPO_URL = "https://github.com/guycohen2444/task-7"
ABOUT_IMAGE_NAME = "image.png"
LINK_STYLE = "color: #4f46e5; text-decoration: none; font-weight: bold;"


class AboutWindow(QDialog):
    """Styled About dialog displaying author photo, contact details, LinkedIn, and GitHub repo."""

    def __init__(self, app_title="Contacts Manager", parent=None):
        super().__init__(parent)
        self.setObjectName("aboutDialog")
        self.setWindowTitle("About")
        self.setFixedWidth(430)
        self.setModal(True)

        qss_path = Path(__file__).resolve().parent / "style.qss"
        if qss_path.exists():
            self.setStyleSheet(qss_path.read_text(encoding="utf-8"))

        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(20, 20, 20, 20)
        root_layout.setSpacing(14)

        # Gradient header strip
        header_frame = QFrame()
        header_frame.setObjectName("aboutHeader")
        header_layout = QVBoxLayout(header_frame)
        header_layout.setContentsMargins(16, 14, 16, 14)

        header_title = QLabel(app_title)
        header_title.setObjectName("aboutHeaderTitle")
        header_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(header_title)
        root_layout.addWidget(header_frame)

        card = QFrame()
        card.setObjectName("aboutCard")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(20, 20, 20, 20)
        card_layout.setSpacing(10)

        self.image_label = QLabel()
        self.image_label.setObjectName("aboutImage")
        self.image_label.setFixedSize(170, 170)
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        image_path = Path(__file__).resolve().parent / ABOUT_IMAGE_NAME
        pixmap = QPixmap(str(image_path))
        if image_path.exists() and not pixmap.isNull():
            scaled = pixmap.scaled(
                self.image_label.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
            self.image_label.setPixmap(scaled)
        else:
            self.image_label.setText(f"Missing {ABOUT_IMAGE_NAME}")

        self.name_label = QLabel(f"<b>Name:</b> {AUTHOR_NAME}")
        self.name_label.setObjectName("aboutMeta")

        self.email_label = QLabel(
            f'<b>Email:</b> <a href="mailto:{AUTHOR_EMAIL}" style="{LINK_STYLE}">{AUTHOR_EMAIL}</a>'
        )
        self.email_label.setObjectName("aboutMeta")
        self.email_label.setOpenExternalLinks(True)
        self.email_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextBrowserInteraction
        )

        self.link_label = QLabel(
            f'<b>LinkedIn:</b> <a href="{LINKEDIN_URL}" style="{LINK_STYLE}">My LinkedIn Profile</a>'
        )
        self.link_label.setObjectName("aboutLink")
        self.link_label.setOpenExternalLinks(True)
        self.link_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextBrowserInteraction
        )

        self.github_label = QLabel(
            f'<b>GitHub Repository:</b><br>'
            f'<a href="{GITHUB_REPO_URL}" style="{LINK_STYLE}">{GITHUB_REPO_URL}</a>'
        )
        self.github_label.setObjectName("aboutLink")
        self.github_label.setOpenExternalLinks(True)
        self.github_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextBrowserInteraction
        )
        self.github_label.setWordWrap(True)

        card_layout.addWidget(
            self.image_label, alignment=Qt.AlignmentFlag.AlignHCenter
        )
        card_layout.addSpacing(6)
        card_layout.addWidget(self.name_label)
        card_layout.addWidget(self.email_label)
        card_layout.addWidget(self.link_label)
        card_layout.addWidget(self.github_label)

        root_layout.addWidget(card)

        button_row = QHBoxLayout()
        button_row.addStretch()

        close_btn = QPushButton("Close")
        close_btn.setObjectName("searchButton")
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.clicked.connect(self.accept)
        button_row.addWidget(close_btn)

        root_layout.addLayout(button_row)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    qss_path = Path(__file__).resolve().parent / "style.qss"
    if qss_path.exists():
        app.setStyleSheet(qss_path.read_text(encoding="utf-8"))
    dialog = AboutWindow(app_title="Contacts Manager")
    dialog.show()
    sys.exit(app.exec())
