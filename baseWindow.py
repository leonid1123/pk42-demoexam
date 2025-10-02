from PyQt6.QtWidgets import QApplication, QWidget, QGridLayout, QLabel, QListWidget, QPushButton


class BaseWindow(QWidget):
    def __init__(self, _user_role, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.setWindowTitle('Главное окно программы')
        layout = QGridLayout()
        self.setLayout(layout)
        self.setGeometry(20,20,800,500)
        user_role_text=""
        if _user_role == 1:
            user_role_text = "Гость"
        if _user_role == 2:
            user_role_text = "Авторизованный клиент"
        if _user_role == 3:
            user_role_text = "Манагер"
        if _user_role == 4:
            user_role_text = "Админ"


        self.user_name = QLabel(user_role_text)
        self.goods_lst = QListWidget()
        self.btn1 = QPushButton("Button1")
        self.btn2 = QPushButton("Button2")
        self.btn3 = QPushButton("Button3")
        layout.addWidget(self.user_name,0,2)
        layout.addWidget(self.goods_lst,1,0,3,3)
        layout.addWidget(self.btn1,4,0)
        layout.addWidget(self.btn2, 4, 1)
        layout.addWidget(self.btn3, 4, 2)
