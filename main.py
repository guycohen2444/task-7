import os

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QFormLayout,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from about import AboutWindow
from database import Database


class ContactsWindow(QWidget):
    def __init__(self, db_path=None):
        super().__init__()
        self.about_window = AboutWindow(app_title="Contacts Manager", parent=self)
        self.db = Database(db_path)
        self.loaded_phone = None
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Contacts Manager")
        self.setMinimumSize(500, 420)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(22, 20, 22, 18)
        main_layout.setSpacing(14)

        # Header
        header_row = QHBoxLayout()
        header_layout = QVBoxLayout()
        header_layout.setSpacing(2)

        self.title_label = QLabel("Contacts Manager")
        self.title_label.setObjectName("titleLabel")

        self.subtitle_label = QLabel("Manage contacts stored in contacts.db")
        self.subtitle_label.setObjectName("subtitleLabel")

        header_layout.addWidget(self.title_label)
        header_layout.addWidget(self.subtitle_label)

        self.about_button = QPushButton("About")
        self.about_button.setObjectName("secondaryButton")
        self.about_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.about_button.clicked.connect(self.open_about_window)

        header_row.addLayout(header_layout)
        header_row.addStretch()
        header_row.addWidget(self.about_button, alignment=Qt.AlignmentFlag.AlignTop)
        main_layout.addLayout(header_row)

        # Card container
        self.card = QFrame()
        self.card.setObjectName("card")
        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(20, 20, 20, 20)
        card_layout.setSpacing(16)

        # Search row
        search_label = QLabel("Phone Number")
        search_label.setObjectName("sectionLabel")
        card_layout.addWidget(search_label)

        search_row = QHBoxLayout()
        search_row.setSpacing(10)

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Enter phone number (e.g. 051556006)")
        self.phone_input.textEdited.connect(self.on_phone_edited)
        self.phone_input.returnPressed.connect(self.search_by_phone)

        self.search_button = QPushButton("Search By Phone")
        self.search_button.setObjectName("primaryButton")
        self.search_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.search_button.clicked.connect(self.search_by_phone)

        search_row.addWidget(self.phone_input, 1)
        search_row.addWidget(self.search_button)
        card_layout.addLayout(search_row)

        # Contact details form
        form_layout = QFormLayout()
        form_layout.setHorizontalSpacing(14)
        form_layout.setVerticalSpacing(12)

        self.first_name_input = QLineEdit()
        self.first_name_input.setPlaceholderText("First name")

        self.last_name_input = QLineEdit()
        self.last_name_input.setPlaceholderText("Last name")

        age_row = QHBoxLayout()
        age_row.setSpacing(10)

        self.age_checkbox = QCheckBox("Include Age")
        self.age_checkbox.setChecked(False)
        self.age_checkbox.toggled.connect(self.toggle_age_input)

        self.age_spinbox = QSpinBox()
        self.age_spinbox.setRange(0, 200)
        self.age_spinbox.setValue(0)
        self.age_spinbox.setEnabled(False)

        age_row.addWidget(self.age_checkbox)
        age_row.addWidget(self.age_spinbox, 1)

        form_layout.addRow("First Name:", self.first_name_input)
        form_layout.addRow("Last Name:", self.last_name_input)
        form_layout.addRow("Age (Optional):", age_row)
        card_layout.addLayout(form_layout)

        # Action buttons row
        buttons_row = QHBoxLayout()
        buttons_row.setSpacing(10)

        self.add_button = QPushButton("Add")
        self.add_button.setObjectName("primaryButton")
        self.add_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_button.clicked.connect(self.add_contact)

        self.update_button = QPushButton("Update")
        self.update_button.setObjectName("successButton")
        self.update_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.update_button.setEnabled(False)
        self.update_button.clicked.connect(self.update_contact)

        self.delete_button = QPushButton("Delete")
        self.delete_button.setObjectName("dangerButton")
        self.delete_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.delete_button.setEnabled(False)
        self.delete_button.clicked.connect(self.delete_contact)

        self.clear_button = QPushButton("Clear")
        self.clear_button.setObjectName("secondaryButton")
        self.clear_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.clear_button.clicked.connect(self.clear_fields)

        buttons_row.addWidget(self.add_button)
        buttons_row.addWidget(self.update_button)
        buttons_row.addWidget(self.delete_button)
        buttons_row.addWidget(self.clear_button)
        card_layout.addLayout(buttons_row)

        main_layout.addWidget(self.card)

        # Status bar label
        self.status_label = QLabel("Ready. Search a phone number or enter new contact details.")
        self.status_label.setObjectName("statusLabel")
        self.status_label.setWordWrap(True)
        main_layout.addWidget(self.status_label)

        main_layout.addStretch()
        self.setLayout(main_layout)

    def toggle_age_input(self, checked):
        self.age_spinbox.setEnabled(checked)

    def get_age_value(self):
        if self.age_checkbox.isChecked():
            return self.age_spinbox.value()
        return None

    def on_phone_edited(self, text):
        matches_loaded = (
            self.loaded_phone is not None and text.strip() == self.loaded_phone
        )
        self.update_button.setEnabled(matches_loaded)
        self.delete_button.setEnabled(matches_loaded)

    def search_by_phone(self):
        phone = self.phone_input.text().strip()
        if not phone:
            QMessageBox.warning(self, "Missing Phone", "Please enter a phone number to search.")
            self.status_label.setText("Search cancelled: phone number is empty.")
            return

        contact = self.db.get_contact(phone)
        if contact is None:
            self.loaded_phone = None
            self.update_button.setEnabled(False)
            self.delete_button.setEnabled(False)
            QMessageBox.information(
                self,
                "Contact Not Found",
                f"No contact found with phone number '{phone}'.",
            )
            self.status_label.setText(f"No contact found for '{phone}'.")
            return

        self.loaded_phone = contact["phone"]
        self.first_name_input.setText(contact["first_name"] or "")
        self.last_name_input.setText(contact["last_name"] or "")

        if contact["age"] is not None:
            self.age_checkbox.setChecked(True)
            self.age_spinbox.setValue(int(contact["age"]))
        else:
            self.age_checkbox.setChecked(False)
            self.age_spinbox.setValue(0)

        self.update_button.setEnabled(True)
        self.delete_button.setEnabled(True)
        self.status_label.setText(f"Loaded contact: {contact['first_name']} {contact['last_name']} ({phone})")

    def add_contact(self):
        phone = self.phone_input.text().strip()
        first_name = self.first_name_input.text().strip()
        last_name = self.last_name_input.text().strip()
        age = self.get_age_value()

        if not phone or not first_name or not last_name:
            QMessageBox.warning(
                self,
                "Missing Details",
                "Please enter phone number, first name, and last name.",
            )
            self.status_label.setText("Add cancelled: missing required fields.")
            return

        added = self.db.add_contact(first_name, last_name, phone, age)
        if not added:
            QMessageBox.warning(
                self,
                "Duplicate Contact",
                f"A contact with phone '{phone}' already exists.",
            )
            self.status_label.setText(f"Add failed: phone '{phone}' already exists.")
            return

        self.loaded_phone = phone
        self.update_button.setEnabled(True)
        self.delete_button.setEnabled(True)
        self.status_label.setText(f"Added contact: {first_name} {last_name} ({phone})")
        QMessageBox.information(self, "Success", "Contact added successfully.")

    def update_contact(self):
        phone = self.phone_input.text().strip()
        if self.loaded_phone is None or phone != self.loaded_phone:
            QMessageBox.warning(
                self,
                "No Contact Loaded",
                "Please search and load a contact by phone before updating.",
            )
            return

        first_name = self.first_name_input.text().strip()
        last_name = self.last_name_input.text().strip()
        if not first_name or not last_name:
            QMessageBox.warning(
                self,
                "Missing Details",
                "Please enter both first name and last name.",
            )
            self.status_label.setText("Update cancelled: missing required fields.")
            return

        age = self.get_age_value()
        updated = self.db.update_contact(self.loaded_phone, first_name, last_name, age)
        if updated:
            self.status_label.setText(
                f"Updated contact: {first_name} {last_name} ({self.loaded_phone})"
            )
            QMessageBox.information(self, "Success", "Contact updated successfully.")
        else:
            self.status_label.setText("Update failed: contact not found.")
            QMessageBox.warning(self, "Update Failed", "Could not update the contact.")

    def delete_contact(self):
        if self.loaded_phone is None:
            QMessageBox.warning(
                self,
                "No Contact Loaded",
                "Please search and load a contact by phone before deleting.",
            )
            return

        phone_to_delete = self.loaded_phone
        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Are you sure you want to delete contact '{phone_to_delete}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            self.status_label.setText("Delete cancelled.")
            return

        deleted = self.db.delete_contact(phone_to_delete)
        if deleted:
            self.clear_fields()
            self.status_label.setText(f"Deleted contact: {phone_to_delete}")
            QMessageBox.information(self, "Success", "Contact deleted successfully.")
        else:
            self.status_label.setText("Delete failed: contact not found.")
            QMessageBox.warning(self, "Delete Failed", "Could not delete the contact.")

    def clear_fields(self):
        self.loaded_phone = None
        self.phone_input.clear()
        self.first_name_input.clear()
        self.last_name_input.clear()
        self.age_checkbox.setChecked(False)
        self.age_spinbox.setValue(0)
        self.update_button.setEnabled(False)
        self.delete_button.setEnabled(False)
        self.status_label.setText("Fields cleared.")

    def open_about_window(self):
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()

    def closeEvent(self, event):
        self.about_window.close()
        self.db.close()
        event.accept()


if __name__ == "__main__":
    app = QApplication()
    qss_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "style.qss")
    if os.path.exists(qss_path):
        with open(qss_path, "r", encoding="utf-8") as style_file:
            app.setStyleSheet(style_file.read())
    window = ContactsWindow()
    window.show()
    app.exec()
