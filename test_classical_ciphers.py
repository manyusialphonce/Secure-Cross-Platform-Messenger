import unittest
from classical_ciphers import caesar_encrypt, caesar_decrypt


class CaesarCipherTests(unittest.TestCase):
    def test_encrypt_decrypt_round_trip(self):
        message = "Meet at 10:30, Lab A!"
        encrypted = caesar_encrypt(message, 3)
        self.assertEqual(encrypted, "Phhw dw 10:30, Ode D!")
        self.assertEqual(caesar_decrypt(encrypted, 3), message)

    def test_negative_and_large_shifts(self):
        self.assertEqual(caesar_encrypt("ABC", 29), "DEF")
        self.assertEqual(caesar_decrypt("DEF", 29), "ABC")

    def test_non_string_rejected(self):
        with self.assertRaises(TypeError):
            caesar_encrypt(123, 3)


if __name__ == "__main__":
    unittest.main()
