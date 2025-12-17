from PySide6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout , QMessageBox
from db import connection , Error
from activity import add_activity


class SignUpWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("User Register")
        self.setFixedSize(350, 300)

        # Input fields
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password) # Hide password

        # Singup button
        self.register_button = QPushButton("Sing up")
        self.register_button.clicked.connect(self.handle_singup)
        
        self.login_button = QPushButton("Login Page")
        self.login_button.clicked.connect(self.open_login)

        # Vertical layout
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Register Page"))
        layout.addWidget(self.username_input)
        layout.addWidget(self.password_input)
        layout.addWidget(self.register_button)
        layout.addWidget(self.login_button)

        self.setLayout(layout)
        
        # Stylesheet for singup window
        self.setStyleSheet("""
           /* Overall window background */
            SignUpWindow{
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
    # Handler function for the singup button
    def handle_singup(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        # Checking for empty fields
        if username == '' or password == '':
            dark_message(self,'Error','Please enter the information correctly',QMessageBox.Warning)
            return
        # Checking if the password is less than four digits
        if len(password) < 4:
            dark_message(self,'Error','Your password must be more than four characters',QMessageBox.Warning)
            return
        # Connecting to the database
        conn = connection()
        if conn is None:
            dark_message(self,'Error',f'Database connection error',QMessageBox.Critical)
            return
        try:
            cur = conn.cursor()
            # Checking the uniqueness of the username
            cur.execute("SELECT * FROM users WHERE user_name = %s",(username,))
            result = cur.fetchone()
            if result:
                dark_message(self,'Error','This username is already registered',QMessageBox.Warning)
                return
            # Save new user
            cur.execute("INSERT INTO users (user_name,password) VALUES (%s,%s)",(username,password))
            conn.commit()
            
            add_activity(username,'Register')
            
            dark_message(self,'Success',f'User {username} registered successfully!',QMessageBox.Information)
        except Error as e:
            dark_message(self,'Error','Database Error',QMessageBox.Critical)
        finally:
            conn.close()
            
    # To change the page from register to login
    def open_login(self):
        from UI.login_window import LoginWindow
        self.login_window = LoginWindow()
        self.login_window.show()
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
    window = SignUpWindow()
    window.show()
    sys.exit(app.exec())