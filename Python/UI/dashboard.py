from PySide6.QtWidgets import QLabel , QPushButton , QLineEdit , QMessageBox , QWidget , QVBoxLayout
from activity import get_activities , add_activity

class Dashboard(QWidget):
    def __init__(self,username,password):
        super().__init__()
        
        self.username = username
        self.password = password
        
        self.setWindowTitle('Dashboard')
        self.setFixedSize(400,300)
        
        self.welcome_lable = QLabel(f'Welcome {username}!')
        
        self.profile = QPushButton('Profile')
        self.logout = QPushButton('Logout')
        
        self.profile.clicked.connect(self.show_profile)
        self.logout.clicked.connect(self.logout_window)
        
        layout = QVBoxLayout()
        layout.addWidget(self.welcome_lable)
        layout.addWidget(self.profile)
        layout.addWidget(self.logout)
        
        self.setLayout(layout)
        
        # Stylesheet for Dashboard
        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: #ffffff;
                font-family: Arial;
            }

            QLabel {
                font-size: 20px;
                font-weight: bold;
                color: #ffffff;
            }

            QPushButton {
                background-color: #6a0dad;
                color: #ffffff;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
            }

            QPushButton:hover {
                background-color: #8b2be2;
            }

            QPushButton:pressed {
                background-color: #4b0082;
            }

            QLineEdit {
                background-color: #1e1e1e;
                color: #ffffff;
                border: 1px solid #6a0dad;
                border-radius: 5px;
                padding: 5px;
            }
        """)
    # Show Profile Button
    def show_profile(self):
        add_activity(self.username,'View Profile')
        
        logs = get_activities(self.username)
        if not logs:
            text = 'No activity found'
        else:
            text = '\n'.join([f'* {action} at {timestamp} *'for action , timestamp in logs])
        
        msg = QMessageBox(self)
        msg.setWindowTitle('User Profile')
        msg.setText(text)
        msg.setIcon(QMessageBox.Information)
        msg.setStandardButtons(QMessageBox.Ok)
        
        msg.setStyleSheet("""
            QMessageBox {
                background-color: #121212;
                color: #ffffff;
            }
            QPushButton {
                background-color: #6a0dad;
                color: #ffffff;
                border-radius: 8px;
                padding: 5px;
            }
            QPushButton:hover {
                background-color: #8b2be2;
            }
            QPushButton:pressed {
                background-color: #4b0082;
            }
        """)
        msg.exec()
    
    # Logout
    def logout_window(self):
        add_activity(self.username,'Logout')
        
        from UI.login_window import LoginWindow
        self.login_window = LoginWindow()
        self.login_window.show()
        self.close()
        
# Execution block for standalone testing
if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication
    
    app = QApplication(sys.argv)
    window = Dashboard()
    window.show()
    sys.exit(app.exec())