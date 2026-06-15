import sys
import requests
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.playfair import Ui_MainWindow


class PlayFairApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.api_url = "http://127.0.0.1:5000/api/playfair"

        self.ui.btn_matrix.clicked.connect(self.create_matrix)
        self.ui.btn_encrypt.clicked.connect(self.encrypt_text)
        self.ui.btn_decrypt.clicked.connect(self.decrypt_text)

    def create_matrix(self):
        key = self.ui.txt_matrix.text()

        if key.strip() == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Key")
            return

        try:
            response = requests.post(
                f"{self.api_url}/creatematrix",
                json={"key": key}
            )

            data = response.json()
            matrix = data["playfair_matrix"]

            matrix_text = ""
            for row in matrix:
                matrix_text += " ".join(row) + "\n"

            self.ui.txt_matrix.setText(matrix_text)

            QMessageBox.information(self, "Thông báo", "Tạo ma trận thành công")

        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Không gọi được API: {e}")

    def encrypt_text(self):
        plain_text = self.ui.txt_plain_text.toPlainText()
        key = self.ui.txt_matrix.text()

        if plain_text.strip() == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Plain Text")
            return

        if key.strip() == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Key")
            return

        try:
            response = requests.post(
                f"{self.api_url}/encrypt",
                json={
                    "plain_text": plain_text,
                    "key": key
                }
            )

            data = response.json()
            encrypted_text = data["encrypted_text"]

            self.ui.txt_cipher_text.setText(encrypted_text)
            self.create_matrix()

            QMessageBox.information(self, "Thông báo", "Mã hóa thành công")

        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Không gọi được API: {e}")

    def decrypt_text(self):
        cipher_text = self.ui.txt_cipher_text.toPlainText()
        key = self.ui.txt_matrix.text()

        if cipher_text.strip() == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Cipher Text")
            return

        if key.strip() == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Key")
            return

        try:
            response = requests.post(
                f"{self.api_url}/decrypt",
                json={
                    "cipher_text": cipher_text,
                    "key": key
                }
            )

            data = response.json()
            decrypted_text = data["decrypted_text"]

            self.ui.txt_plain_text.setText(decrypted_text)
            self.create_matrix()

            QMessageBox.information(self, "Thông báo", "Giải mã thành công")

        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Không gọi được API: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PlayFairApp()
    window.show()
    sys.exit(app.exec_())