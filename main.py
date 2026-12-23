from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QLineEdit, QSpinBox, QDoubleSpinBox
from PySide6.QtWidgets import QMessageBox
from database import Database


class ContactsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle('Contacts')
        self.setGeometry(800, 200, 360, 330)

        self.phone_label = QLabel('Phone', self)
        self.phone_label.setGeometry(10, 20, 100, 30)

        self.phone = QLineEdit('', self)
        self.phone.setGeometry(110, 20, 110, 30)

        self.load_button = QPushButton('Load', self)
        self.load_button.setGeometry(230, 20, 110, 30)
        self.load_button.clicked.connect(self.load_contact)

        self.first_name_label = QLabel('First Name', self)
        self.first_name_label.setGeometry(10, 70, 100, 30)

        self.first_name = QLineEdit('', self)
        self.first_name.setGeometry(110, 70, 230, 30)

        self.last_name_label = QLabel('Last Name', self)
        self.last_name_label.setGeometry(10, 120, 100, 30)

        self.last_name = QLineEdit('', self)
        self.last_name.setGeometry(110, 120, 230, 30)

        self.age_label = QLabel('Age', self)
        self.age_label.setGeometry(10, 170, 100, 30)

        self.age = QSpinBox(self)
        self.age.setGeometry(110, 170, 110, 30)
        self.age.setRange(0, 120)
        self.age.setSpecialValueText('-')

        self.height_label = QLabel('Height [m]', self)
        self.height_label.setGeometry(10, 220, 100, 30)

        self.height = QDoubleSpinBox(self)
        self.height.setGeometry(110, 220, 110, 30)
        self.height.setRange(0, 2.5)
        self.height.setSingleStep(0.01)
        self.height.setSpecialValueText('-')

        self.add_button = QPushButton('Add', self)
        self.add_button.setGeometry(10, 280, 100, 30)
        self.add_button.clicked.connect(self.add_contact)

        self.update_button = QPushButton('Update', self)
        self.update_button.setGeometry(125, 280, 100, 30)
        self.update_button.clicked.connect(self.update_contact)

        self.clear_button = QPushButton('Clear', self)
        self.clear_button.setGeometry(240, 280, 100, 30)
        self.clear_button.clicked.connect(self.clear_fields)

    def get_age(self):
        return self.age.value() or None

    def get_height(self):
        return self.height.value() or None

    def load_contact(self):
        contact = self.db.get_contact(self.phone.text())
        if contact is None:
            QMessageBox.warning(self, 'Load', 'No contact with this phone')
            return
        first_name, last_name, phone, age, height = contact
        self.first_name.setText(first_name)
        self.last_name.setText(last_name)
        self.age.setValue(age or 0)
        self.height.setValue(height or 0)

    def add_contact(self):
        if not self.phone.text() or not self.first_name.text():
            QMessageBox.warning(self, 'Add', 'Phone and first name are required')
            return
        if self.db.add_contact(self.first_name.text(), self.last_name.text(), self.phone.text(), self.get_age(), self.get_height()):
            QMessageBox.information(self, 'Add', 'Contact added')
        else:
            QMessageBox.warning(self, 'Add', 'A contact with this phone already exists')

    def update_contact(self):
        if self.db.update_contact(self.phone.text(), self.first_name.text(), self.last_name.text(), self.get_age(), self.get_height()):
            QMessageBox.information(self, 'Update', 'Contact updated')
        else:
            QMessageBox.warning(self, 'Update', 'No contact with this phone')

    def clear_fields(self):
        self.phone.clear()
        self.first_name.clear()
        self.last_name.clear()
        self.age.setValue(0)
        self.height.setValue(0)


if __name__ == '__main__':
    app = QApplication()
    window = ContactsWindow()
    window.show()
    app.exec()
