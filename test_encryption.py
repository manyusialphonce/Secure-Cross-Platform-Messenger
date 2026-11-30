import unittest
from main import encrypt_message, decrypt_message


class EncryptionTests(unittest.TestCase):
    def test_round_trip(self):
        original = "Hello from Windows to Linux! 123"
        packet = encrypt_message(original, "StrongSharedPassword123")
        self.assertNotEqual(packet["ciphertext"], original)
        self.assertEqual(decrypt_message(packet, "StrongSharedPassword123"), original)

    def test_wrong_password_rejected(self):
        packet = encrypt_message("Confidential message", "StrongSharedPassword123")
        with self.assertRaises(ValueError):
            decrypt_message(packet, "AnotherWrongPassword456")

    def test_modified_ciphertext_rejected(self):
        packet = encrypt_message("Integrity test", "StrongSharedPassword123")
        packet["ciphertext"] = packet["ciphertext"][:-4] + "AAAA"
        with self.assertRaises(ValueError):
            decrypt_message(packet, "StrongSharedPassword123")

    def test_empty_message_rejected(self):
        with self.assertRaises(ValueError):
            encrypt_message("", "StrongSharedPassword123")


if __name__ == "__main__":
    unittest.main()
