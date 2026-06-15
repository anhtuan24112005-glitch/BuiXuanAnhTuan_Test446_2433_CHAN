class PlayFairCipher:
    def __init__(self):
        pass

    def create_playfair_matrix(self, key):
        key = key.replace("J", "I")
        key = key.upper()

        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

        # Loại bỏ ký tự trùng trong key
        matrix = []
        for letter in key:
            if letter in alphabet and letter not in matrix:
                matrix.append(letter)

        # Thêm các chữ cái còn lại vào ma trận
        for letter in alphabet:
            if letter not in matrix:
                matrix.append(letter)

        playfair_matrix = [matrix[i:i + 5] for i in range(0, 25, 5)]
        return playfair_matrix

    def find_letter_coords(self, matrix, letter):
        for row in range(len(matrix)):
            for col in range(len(matrix[row])):
                if matrix[row][col] == letter:
                    return row, col
        return None

    def playfair_encrypt(self, plain_text, matrix):
        # Chuyển J thành I, viết hoa, bỏ khoảng trắng/ký tự không phải chữ
        plain_text = plain_text.replace("J", "I")
        plain_text = plain_text.upper()
        plain_text = ''.join([c for c in plain_text if c.isalpha()])

        encrypted_text = ""

        # Nếu số lượng ký tự lẻ thì thêm X
        if len(plain_text) % 2 != 0:
            plain_text += "X"

        for i in range(0, len(plain_text), 2):
            pair = plain_text[i:i + 2]

            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])

            if row1 == row2:
                encrypted_text += matrix[row1][(col1 + 1) % 5]
                encrypted_text += matrix[row2][(col2 + 1) % 5]

            elif col1 == col2:
                encrypted_text += matrix[(row1 + 1) % 5][col1]
                encrypted_text += matrix[(row2 + 1) % 5][col2]

            else:
                encrypted_text += matrix[row1][col2]
                encrypted_text += matrix[row2][col1]

        return encrypted_text

    def playfair_decrypt(self, cipher_text, matrix):
        # Chuyển J thành I, viết hoa, bỏ khoảng trắng/ký tự không phải chữ
        cipher_text = cipher_text.replace("J", "I")
        cipher_text = cipher_text.upper()
        cipher_text = ''.join([c for c in cipher_text if c.isalpha()])

        decrypted_text = ""

        for i in range(0, len(cipher_text), 2):
            pair = cipher_text[i:i + 2]

            if len(pair) < 2:
                pair += "X"

            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])

            if row1 == row2:
                decrypted_text += matrix[row1][(col1 - 1) % 5]
                decrypted_text += matrix[row2][(col2 - 1) % 5]

            elif col1 == col2:
                decrypted_text += matrix[(row1 - 1) % 5][col1]
                decrypted_text += matrix[(row2 - 1) % 5][col2]

            else:
                decrypted_text += matrix[row1][col2]
                decrypted_text += matrix[row2][col1]

        # Xóa X cuối nếu X được thêm vào khi mã hóa
        if decrypted_text.endswith("X"):
            decrypted_text = decrypted_text[:-1]

        return decrypted_text