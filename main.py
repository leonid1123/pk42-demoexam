#https://github.com/leonid1123/pk42-demoexam
import sys
from pathlib import Path
import hashlib
from db_manager import Db
from baseWindow import BaseWindow
from PyQt6.QtWidgets import (QApplication, QWidget,
                             QGridLayout, QLabel, QLineEdit,
                             QPushButton, QListWidget, QMainWindow)


class MainWindow(QMainWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.base_window = None
        self.user_role = None
        self.work_base = Db()
        self.setWindowTitle('Авторизация')
        main_widget = QWidget()
        layout = QGridLayout()
        main_widget.setLayout(layout)
        self.setCentralWidget(main_widget)
        layout.addWidget(QLabel("Логин"), 0, 0)
        layout.addWidget(QLabel("Пароль"), 1, 0)
        self.login_entry = QLineEdit()
        self.pass_entry = QLineEdit()
        layout.addWidget(self.login_entry, 0, 1)
        layout.addWidget(self.pass_entry, 1, 1)
        self.btn = QPushButton("Вход")
        self.btn.clicked.connect(self.do_everything)
        layout.addWidget(self.btn, 2, 0, 1, 2)
        self.guest_entry_btn = QPushButton("Гостевой вход")
        self.guest_entry_btn.clicked.connect(self.guest_login)
        layout.addWidget(self.guest_entry_btn, 3, 0, 1, 2)
        self.show()

    def do_everything(self):
        user_login_input = self.login_entry.text().strip()
        sql = "SELECT password, role FROM users WHERE login=%s"
        self.work_base.cur.execute(
            sql,
            (user_login_input,)
        )
        ans = self.work_base.cur.fetchone()
        if ans:
            db_password = ans[0]
            self.user_role = ans[1]
            print(db_password)
            user_input_password = self.pass_entry.text().strip()

            tmp = hashlib.sha256()
            tmp.update(user_input_password.encode())
            user_input_password_hash = tmp.hexdigest()
            print(user_input_password_hash)
            if db_password == user_input_password_hash:
                self.base_window = BaseWindow(self.user_role)
                self.work_base.cur.close()
                self.work_base.cnx.close()
                self.base_window.show()

    def guest_login(self):
        self.base_window = BaseWindow(1)
        self.work_base.cur.close()
        self.work_base.cnx.close()
        self.base_window.show()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyleSheet(Path('login.qss').read_text())
    window = MainWindow()
    sys.exit(app.exec())
