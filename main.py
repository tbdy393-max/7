from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QLineEdit, QSpinBox, QDoubleSpinBox
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QVBoxLayout, QTableWidget, QTableWidgetItem
from database import Database


class ContactsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setup_ui()
        self.update_stats()
        self.set_loaded(None)

    def setup_ui(self):
        self.setWindowTitle('Contacts')
        self.setObjectName('window')
        self.resize(900, 460)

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

        self.search_text = QLineEdit()
        self.search_text.setPlaceholderText('Part of a first or last name')
        self.search_text.returnPressed.connect(self.search_by_name)

        self.search_button = QPushButton('Search')
        self.search_button.clicked.connect(self.search_by_name)

        self.results = QTableWidget(0, 3)
        self.results.setHorizontalHeaderLabels(['First Name', 'Last Name', 'Phone'])
        self.results.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.results.horizontalHeader().setStretchLastSection(True)
        self.results.cellClicked.connect(self.result_clicked)

        search_title = QLabel('Search by Name')
        search_title.setObjectName('section')

        search = QGridLayout()
        search.setContentsMargins(16, 12, 16, 16)
        search.setSpacing(10)
        search.addWidget(search_title, 0, 0, 1, 2)
        search.addWidget(self.search_text, 1, 0)
        search.addWidget(self.search_button, 1, 1)
        search.addWidget(self.results, 2, 0, 1, 2)
        search_card = QWidget()
        search_card.setObjectName('card')
        search_card.setLayout(search)

        self.status = QLabel('')

        left = QVBoxLayout()
        left.setSpacing(12)
        left.addWidget(details_card)
        left.addLayout(buttons)
        left.addWidget(self.status)
        left.addStretch()

        cards = QHBoxLayout()
        cards.setSpacing(16)
        cards.addLayout(left)
        cards.addWidget(search_card)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(12)
        layout.addLayout(header)
        layout.addLayout(cards)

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

    def search_by_name(self):
        self.delete_button.setText('Delete')
        count = self.fill_results()
        self.show_status(f'Found {count} contacts', count == 0)

    def fill_results(self):
        contacts = self.db.search_by_name(self.search_text.text())
        self.results.setRowCount(len(contacts))
        for row, contact in enumerate(contacts):
            for col in range(3):
                self.results.setItem(row, col, QTableWidgetItem(contact[col]))
        return len(contacts)

    def contacts_changed(self):
        self.update_stats()
        if self.results.rowCount() > 0:
            self.fill_results()

    def result_clicked(self, row, col):
        self.clear_fields()
        self.phone.setText(self.results.item(row, 2).text())
        self.load_contact()

    def load_contact(self):
        contact = self.db.get_contact(self.phone.text().strip())
        if contact is None:
            self.show_status('No contact with this phone', True)
            return
        first_name, last_name, phone, age, height = contact
        self.first_name.setText(first_name)
        self.last_name.setText(last_name)
        self.age.setValue(age or 0)
        self.height.setValue(height or 0)
        self.set_loaded(phone)
        self.show_status(f'Loaded {first_name} {last_name}')

    def set_loaded(self, phone):
        self.loaded_phone = phone
        is_loaded = phone is not None
        self.phone.setReadOnly(is_loaded)
        self.load_button.setEnabled(not is_loaded)
        self.add_button.setEnabled(not is_loaded)
        self.update_button.setEnabled(is_loaded)
        self.delete_button.setEnabled(is_loaded)
        self.delete_button.setText('Delete')

    def add_contact(self):
        phone = self.phone.text().strip()
        if not phone.isdigit() or not 9 <= len(phone) <= 10:
            self.show_status('Phone must be 9-10 digits', True)
            return
        if not self.first_name.text():
            self.show_status('First name is required', True)
            return
        if self.db.add_contact(self.first_name.text(), self.last_name.text(), phone, self.get_age(), self.get_height()):
            self.contacts_changed()
            self.set_loaded(phone)
            self.show_status('Contact added')
        else:
            self.show_status('A contact with this phone already exists', True)

    def update_contact(self):
        self.delete_button.setText('Delete')
        if not self.first_name.text():
            self.show_status('First name is required', True)
            return
        if self.db.update_contact(self.loaded_phone, self.first_name.text(), self.last_name.text(), self.get_age(), self.get_height()):
            self.contacts_changed()
            self.show_status('Contact updated')
        else:
            self.show_status('No contact with this phone', True)

    def delete_contact(self):
        if self.delete_button.text() == 'Delete':
            self.delete_button.setText('Confirm delete')
            self.show_status('Click again to delete this contact', True)
            return
        if self.db.delete_contact(self.loaded_phone):
            self.clear_fields()
            self.contacts_changed()
            self.show_status('Contact deleted')
        else:
            self.show_status('No contact with this phone', True)

    def clear_fields(self):
        self.phone.clear()
        self.first_name.clear()
        self.last_name.clear()
        self.age.setValue(0)
        self.height.setValue(0)
        self.set_loaded(None)
        self.show_status('')

    def closeEvent(self, event):
        self.db.close()


if __name__ == '__main__':
    app = QApplication()
    with open('style.qss') as f:
        app.setStyleSheet(f.read())
    window = ContactsWindow()
    window.show()
    app.exec()
