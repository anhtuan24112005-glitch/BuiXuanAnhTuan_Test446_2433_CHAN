import sys
import requests
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.rsa import Ui_MainWindow


class RsaApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.btn_verify.clicked.connect(self.call_api_verify)

    def call_api_gen_keys(self):
        url = "http://127.0.0.1:5000/api/rsa/generate_keys"

        try:
            response = requests.get(url)

            if response.status_code == 200:
                data = response.json()
                QMessageBox.information(self, "Thông báo", data["message"])
            else:
                QMessageBox.warning(self, "Lỗi", "Không thể tạo khóa")

        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Không gọi được API: {e}")

    def call_api_encrypt(self):
        url = "http://127.0.0.1:5000/api/rsa/encrypt"

        plain_text = self.ui.txt_plain_text.toPlainText()

        if plain_text.strip() == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Plain Text")
            return

        payload = {
            "message": plain_text,
            "key_type": "public"
        }

        try:
            response = requests.post(url, json=payload)

            if response.status_code == 200:
                data = response.json()
                self.ui.txt_cipher_text.setText(data["encrypted_message"])
                QMessageBox.information(self, "Thông báo", "Mã hóa thành công")
            else:
                QMessageBox.warning(self, "Lỗi", "Mã hóa thất bại")

        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Không gọi được API: {e}")

    def call_api_decrypt(self):
        url = "http://127.0.0.1:5000/api/rsa/decrypt"

        cipher_text = self.ui.txt_cipher_text.toPlainText()

        if cipher_text.strip() == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Cipher Text")
            return

        payload = {
            "ciphertext": cipher_text,
            "key_type": "private"
        }

        try:
            response = requests.post(url, json=payload)

            if response.status_code == 200:
                data = response.json()

                decrypted_message = data["decrypted_message"]

                if decrypted_message is False or decrypted_message is None:
                    QMessageBox.warning(
                        self,
                        "Lỗi",
                        "Giải mã thất bại. Có thể sai khóa hoặc sai dữ liệu mã hóa."
                    )
                    return

                self.ui.txt_plain_text.setText(str(decrypted_message))
                QMessageBox.information(self, "Thông báo", "Giải mã thành công")
            else:
                QMessageBox.warning(self, "Lỗi", "Giải mã thất bại")

        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Không gọi được API: {e}")

    def call_api_sign(self):
        url = "http://127.0.0.1:5000/api/rsa/sign"

        message = self.ui.txt_info.toPlainText()

        if message.strip() == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Information")
            return

        payload = {
            "message": message
        }

        try:
            response = requests.post(url, json=payload)

            if response.status_code == 200:
                data = response.json()
                self.ui.txt_sign.setText(data["signature"])
                QMessageBox.information(self, "Thông báo", "Ký thành công")
            else:
                QMessageBox.warning(self, "Lỗi", "Ký thất bại")

        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Không gọi được API: {e}")

    def call_api_verify(self):
        url = "http://127.0.0.1:5000/api/rsa/verify"

        message = self.ui.txt_info.toPlainText()
        signature = self.ui.txt_sign.toPlainText()

        if message.strip() == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Information")
            return

        if signature.strip() == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Signature")
            return

        payload = {
            "message": message,
            "signature": signature
        }

        try:
            response = requests.post(url, json=payload)

            if response.status_code == 200:
                data = response.json()

                if data["is_verified"]:
                    QMessageBox.information(self, "Thông báo", "Xác thực thành công")
                else:
                    QMessageBox.warning(self, "Thông báo", "Xác thực thất bại")
            else:
                QMessageBox.warning(self, "Lỗi", "Xác thực thất bại")

        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Không gọi được API: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RsaApp()
    window.show()
    sys.exit(app.exec_())