from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QLineEdit, QSpinBox, QDoubleSpinBox
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QVBoxLayout
from database import Database


class ContactsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setup_ui()
        self.update_stats()

    def setup_ui(self):
        self.setWindowTitle('Contacts')
        self.setObjectName('window')
        self.resize(460, 440)

        self.title = QLabel('Contacts')
        self.title.setObjectName('title')

        self.stats = QLabel('')
        self.stats.setObjectName('stats')

        header = QHBoxLayout()
        header.addWidget(self.title)
        header.addStretch()
        header.addWidget(self.stats)

        self.phone = QLineEdit()
        self.phone.setPlaceholderText('Phone number')
        self.phone.returnPressed.connect(self.load_contact)

        self.load_button = QPushButton('Load')
        self.load_button.clicked.connect(self.load_contact)

        self.first_name = QLineEdit()
        self.last_name = QLineEdit()

        self.age = QSpinBox()
        self.age.setRange(0, 120)
        self.age.setToolTip('0 = not given')

        self.height = QDoubleSpinBox()
        self.height.setRange(0, 2.5)
        self.height.setSingleStep(0.01)
        self.height.setToolTip('0 = not given')

        details_title = QLabel('Details')
        details_title.setObjectName('section')

        details = QGridLayout()
        details.setContentsMargins(16, 12, 16, 16)
        details.setSpacing(10)
        details.addWidget(details_title, 0, 0, 1, 3)
        details.addWidget(QLabel('Phone'), 1, 0)
        details.addWidget(self.phone, 1, 1)
        details.addWidget(self.load_button, 1, 2)
        details.addWidget(QLabel('First Name'), 2, 0)
        details.addWidget(self.first_name, 2, 1, 1, 2)
        details.addWidget(QLabel('Last Name'), 3, 0)
        details.addWidget(self.last_name, 3, 1, 1, 2)
        details.addWidget(QLabel('Age'), 4, 0)
        details.addWidget(self.age, 4, 1)
        details.addWidget(QLabel('Height [m]'), 5, 0)
        details.addWidget(self.height, 5, 1)
        details_card = QWidget()
        details_card.setObjectName('card')
        details_card.setLayout(details)

        self.add_button = QPushButton('Add')
        self.add_button.setObjectName('add_button')
        self.add_button.clicked.connect(self.add_contact)

        self.update_button = QPushButton('Update')
        self.update_button.setObjectName('update_button')
        self.update_button.clicked.connect(self.update_contact)

        self.delete_button = QPushButton('Delete')
        self.delete_button.setObjectName('delete_button')
        self.delete_button.clicked.connect(self.delete_contact)

        self.clear_button = QPushButton('Clear')
        self.clear_button.setObjectName('clear_button')
        self.clear_button.clicked.connect(self.clear_fields)

        buttons = QHBoxLayout()
        buttons.addWidget(self.add_button)
        buttons.addWidget(self.update_button)
        buttons.addWidget(self.delete_button)
        buttons.addStretch()
        buttons.addWidget(self.clear_button)

        self.status = QLabel('')

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(12)
        layout.addLayout(header)
        layout.addWidget(details_card)
        layout.addLayout(buttons)
        layout.addWidget(self.status)
        layout.addStretch()

    def show_status(self, text, error=False):
        self.status.setText(text)
        if error:
            self.status.setStyleSheet('color: #c62828;')
        else:
            self.status.setStyleSheet('color: #2e7d32;')

    def update_stats(self):
        count, average_age = self.db.get_stats()
        if average_age is None:
            self.stats.setText(f'{count} contacts')
        else:
            self.stats.setText(f'{count} contacts  ·  average age {average_age:.1f}')

    def get_age(self):
        return self.age.value() or None

    def get_height(self):
        return self.height.value() or None

    def load_contact(self):
        contact = self.db.get_contact(self.phone.text())
        if contact is None:
            self.show_status('No contact with this phone', True)
            return
        first_name, last_name, phone, age, height = contact
        self.first_name.setText(first_name)
        self.last_name.setText(last_name)
        self.age.setValue(age or 0)
        self.height.setValue(height or 0)
        self.show_status(f'Loaded {first_name} {last_name}')

    def add_contact(self):
        if not self.phone.text() or not self.first_name.text():
            self.show_status('Phone and first name are required', True)
            return
        if self.db.add_contact(self.first_name.text(), self.last_name.text(), self.phone.text(), self.get_age(), self.get_height()):
            self.update_stats()
            self.show_status('Contact added')
        else:
            self.show_status('A contact with this phone already exists', True)

    def update_contact(self):
        if self.db.update_contact(self.phone.text(), self.first_name.text(), self.last_name.text(), self.get_age(), self.get_height()):
            self.update_stats()
            self.show_status('Contact updated')
        else:
            self.show_status('No contact with this phone', True)

    def delete_contact(self):
        if self.delete_button.text() == 'Delete':
            self.delete_button.setText('Confirm delete')
            self.show_status('Click again to delete this contact', True)
            return
        self.delete_button.setText('Delete')
        if self.db.delete_contact(self.phone.text()):
            self.clear_fields()
            self.update_stats()
            self.show_status('Contact deleted')
        else:
            self.show_status('No contact with this phone', True)

    def clear_fields(self):
        self.delete_button.setText('Delete')
        self.phone.clear()
        self.first_name.clear()
        self.last_name.clear()
        self.age.setValue(0)
        self.height.setValue(0)
        self.show_status('')


if __name__ == '__main__':
    app = QApplication()
    with open('style.qss') as f:
        app.setStyleSheet(f.read())
    window = ContactsWindow()
    window.show()
    app.exec()
