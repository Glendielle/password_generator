# password_generator.py
import random
import string
import time

class PasswordGenerator:
    def __init__(self):
        self.history = []

    def generate_password(self, length=12):
        """
        Gera uma senha aleatória com letras maiúsculas, minúsculas, números e símbolos.
        """
        if length < 4:
            length = 4  # mínimo para garantir complexidade

        chars = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(chars) for _ in range(length))
        self.history.append(password)
        return password

    def generate_multiple(self, n, length=12):
        """
        Gera múltiplas senhas de uma vez.
        """
        passwords = []
        for _ in range(n):
            passwords.append(self.generate_password(length))
            time.sleep(0.1)  # pequena pausa para efeito
        return passwords

    def show_history(self):
        """
        Mostra todas as senhas geradas na sessão.
        """
        print("\033[1m📊 Password Generation History\033[0m")
        if not self.history:
            print("No passwords generated yet.")
        else:
            for idx, pwd in enumerate(self.history, 1):
                print(f"{idx}. {pwd}")
        print("="*50 + "\n")


# ===============================
# Execução principal
# ===============================
if __name__ == "__main__":
    generator = PasswordGenerator()

    print("\033[1m🔑 Secure Password Generator - OO Version\033[0m")
    print("="*50)

    # Gerar 5 senhas de exemplo
    passwords = generator.generate_multiple(5, length=12)
    for pwd in passwords:
        print(f"Generated password: {pwd}")

    # Mostrar histórico completo
    generator.show_history()
