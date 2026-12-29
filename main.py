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
        self.setObjectName("mainWindow")
        self.setWindowTitle("Contacts Manager")
        self.setMinimumSize(540, 525)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 18)
        main_layout.setSpacing(14)

        # Gradient header banner
        self.header_banner = QFrame()
        self.header_banner.setObjectName("headerBanner")
        header_row = QHBoxLayout(self.header_banner)
        header_row.setContentsMargins(20, 16, 20, 16)
        header_row.setSpacing(12)

        header_layout = QVBoxLayout()
        header_layout.setSpacing(2)

        self.title_label = QLabel("Contacts Manager")
        self.title_label.setObjectName("titleLabel")

        self.subtitle_label = QLabel("Manage contacts stored in contacts.db")
        self.subtitle_label.setObjectName("subtitleLabel")

        header_layout.addWidget(self.title_label)
        header_layout.addWidget(self.subtitle_label)

        self.about_button = QPushButton("About")
        self.about_button.setObjectName("aboutButton")
        self.about_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.about_button.clicked.connect(self.open_about_window)

        header_row.addLayout(header_layout)
        header_row.addStretch()
        header_row.addWidget(self.about_button, alignment=Qt.AlignmentFlag.AlignVCenter)
        main_layout.addWidget(self.header_banner)

        # Main card container
        self.card = QFrame()
        self.card.setObjectName("card")
        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(20, 18, 20, 20)
        card_layout.setSpacing(16)

        # Tinted search sub-panel
        self.search_panel = QFrame()
        self.search_panel.setObjectName("searchPanel")
        search_panel_layout = QVBoxLayout(self.search_panel)
        search_panel_layout.setContentsMargins(14, 12, 14, 12)
        search_panel_layout.setSpacing(8)

        search_label = QLabel("CONTACT LOOKUP")
        search_label.setObjectName("sectionLabel")
        search_panel_layout.addWidget(search_label)

        search_row = QHBoxLayout()
        search_row.setSpacing(10)

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Enter phone number (e.g. 051556006)")
        self.phone_input.textEdited.connect(self.on_phone_edited)
        self.phone_input.returnPressed.connect(self.search_by_phone)

        self.search_button = QPushButton("Search By Phone")
        self.search_button.setObjectName("searchButton")
        self.search_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.search_button.clicked.connect(self.search_by_phone)

        search_row.addWidget(self.phone_input, 1)
        search_row.addWidget(self.search_button)
        search_panel_layout.addLayout(search_row)
        card_layout.addWidget(self.search_panel)

        # Contact details form
        details_label = QLabel("CONTACT DETAILS")
        details_label.setObjectName("sectionLabel")
        card_layout.addWidget(details_label)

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
        self.add_button.setObjectName("addButton")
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

        # Status pill label
        self.status_label = QLabel()
        self.status_label.setObjectName("statusLabel")
        self.status_label.setWordWrap(True)
        self.set_status("Ready. Search a phone number or enter new contact details.", "info")
        main_layout.addWidget(self.status_label)

        main_layout.addStretch()
        self.setLayout(main_layout)

    def set_status(self, message, status_type="info"):
        self.status_label.setText(message)
        self.status_label.setProperty("statusType", status_type)
        self.status_label.style().unpolish(self.status_label)
        self.status_label.style().polish(self.status_label)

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
            self.set_status("Search cancelled: phone number is empty.", "warning")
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
            self.set_status(f"No contact found for '{phone}'.", "warning")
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
        self.set_status(
            f"Loaded contact: {contact['first_name']} {contact['last_name']} ({phone})",
            "success",
        )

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
            self.set_status("Add cancelled: missing required fields.", "warning")
            return

        added = self.db.add_contact(first_name, last_name, phone, age)
        if not added:
            QMessageBox.warning(
                self,
                "Duplicate Contact",
                f"A contact with phone '{phone}' already exists.",
            )
            self.set_status(f"Add failed: phone '{phone}' already exists.", "warning")
            return

        self.loaded_phone = phone
        self.update_button.setEnabled(True)
        self.delete_button.setEnabled(True)
        self.set_status(f"Added contact: {first_name} {last_name} ({phone})", "success")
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
            self.set_status("Update cancelled: missing required fields.", "warning")
            return

        age = self.get_age_value()
        updated = self.db.update_contact(self.loaded_phone, first_name, last_name, age)
        if updated:
            self.set_status(
                f"Updated contact: {first_name} {last_name} ({self.loaded_phone})",
                "success",
            )
            QMessageBox.information(self, "Success", "Contact updated successfully.")
        else:
            self.set_status("Update failed: contact not found.", "error")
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
            self.set_status("Delete cancelled.", "info")
            return

        deleted = self.db.delete_contact(phone_to_delete)
        if deleted:
            self.clear_fields()
            self.set_status(f"Deleted contact: {phone_to_delete}", "success")
            QMessageBox.information(self, "Success", "Contact deleted successfully.")
        else:
            self.set_status("Delete failed: contact not found.", "error")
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
        self.set_status("Fields cleared.", "info")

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
