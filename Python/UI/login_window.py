from PySide6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout , QMessageBox
from db import connection , Error
from activity import add_activity


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("User Login")
        self.setFixedSize(350, 300)

        # Input fields
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password) # Hide password

        # Login button
        self.login_button = QPushButton("Login")
        self.login_button.clicked.connect(self.handle_login)
        
        self.register_button = QPushButton("Register Page")
        self.register_button.clicked.connect(self.open_register)

        # Vertical layout
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Login"))
        layout.addWidget(self.username_input)
        layout.addWidget(self.password_input)
        layout.addWidget(self.login_button)
        layout.addWidget(self.register_button)

        self.setLayout(layout)
        
        # Stylesheet for login window
        self.setStyleSheet("""
           /* Overall window background */
            LoginWindow{
                background-color : #1A192E    
            }
            
            QWidget {
                background_color : #1A192E;
                color: #ffffff;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                font-size: 14px;
            }
            
            /* Label title */
            QLabel {
                font-size: 24px;
                font-weight: bold;
                color: #ffffff;
                margin-bottom: 20px;
            }
            
            /* QLineEdit */
            QLineEdit {
                padding: 10px;
                border-radius: 8px;
                border: 1px solid #555;
                background-color: #2a2a3d;
                color: #ffffff;
            }
            QLineEdit:focus {
                border: 1px solid #5a5cff;
                background-color: #2e2e44;
            }

            /* QPushButton */
            QPushButton {
                background-color: #5a5cff;
                color: white;
                font-weight: bold;
                padding: 10px;
                border-radius: 8px;
                border: none;
                margin-top: 15px;
            }
            QPushButton:hover {
                background-color: #7a7cff;
            }
            QPushButton:pressed {
                background-color: #3f3fff;
            }
        """)
    # =============================================================================================
    def handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        # Empty check
        if username == '' or password == '':
            dark_message(self,'Error','Please enter the information correctly',QMessageBox.Warning)
            return
        
        conn = connection()
        if conn is None:
            dark_message(self,'Error','Database connection error',QMessageBox.Critical)
            return
        
        try:
            cur = conn.cursor()
            # Check user exists
            cur.execute("SELECT password FROM users WHERE user_name = %s",(username,))
            result = cur.fetchone()
            
            if not result:
                dark_message(self,'Error','This username is not already registered',QMessageBox.Warning)
                return
            
            db_password = result[0]
            
            # Password match
            if password != db_password:
                dark_message(self,'Error','The password is incorrect',QMessageBox.Warning)
                return
            
            # SUCCESS 🎉
            add_activity(username,'Login')
            
            from UI.dashboard import Dashboard
            self.dashboard = Dashboard(username,password)
            self.dashboard.show()
            self.close()
            
        except Error as e:
            dark_message(self,'Error','Database Error',QMessageBox.Critical)
        finally:
            conn.close()
    
    # To change the page from login to register
    def open_register(self):
        from UI.register_window import SignUpWindow
        self.register_window = SignUpWindow()
        self.register_window.show()
        self.close()
    # =============================================================================================
    
# This function creates a dark-themed QMessageBox for consistent styling across the app
def dark_message(parent , title , text , icon = QMessageBox.information):
    msg = QMessageBox(parent)
    msg.setWindowTitle(title)
    msg.setText(text)
    msg.setIcon(icon)
    msg.setStyleSheet("""
        QWidget {
            background-color: #1e1e2f;
            color: #ffffff;
            font-size: 14px;
        }
        QPushButton {
            background-color: #5a5cff;
            color: white;
            padding: 5px 10px;
            border-radius: 5px;
        }
        QPushButton:hover {
            background-color: #7a7cff;
        }
    """)
    msg.exec()
        
# Execution block for standalone testing

if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())