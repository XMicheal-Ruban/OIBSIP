
import random
import string

class PasswordGenerator:
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    def generate_password(self, length=12, use_uppercase=True, use_lowercase=True, 
                         use_digits=True, use_special=True):
        """
        Generate a secure random password
        """
        if length < 4:
            raise ValueError("Password length should be at least 4 characters")

        # Build character set based on requirements
        chars = ""
        required_chars = []

        if use_lowercase:
            chars += self.lowercase
            required_chars.append(random.choice(self.lowercase))

        if use_uppercase:
            chars += self.uppercase
            required_chars.append(random.choice(self.uppercase))

        if use_digits:
            chars += self.digits
            required_chars.append(random.choice(self.digits))

        if use_special:
            chars += self.special_chars
            required_chars.append(random.choice(self.special_chars))

        if not chars:
            raise ValueError("At least one character type must be selected")

        # Generate remaining characters
        remaining_length = length - len(required_chars)
        password_list = required_chars + [random.choice(chars) for _ in range(remaining_length)]

        # Shuffle the password
        random.shuffle(password_list)

        return ''.join(password_list)

    def generate_multiple_passwords(self, count=5, length=12):
        """Generate multiple passwords"""
        passwords = []
        for i in range(count):
            passwords.append(self.generate_password(length))
        return passwords

def main():
    generator = PasswordGenerator()

    print("=== Random Password Generator ===")
    print()

    while True:
        try:
            length = int(input("Enter password length (default 12): ") or "12")
            count = int(input("How many passwords to generate (default 5): ") or "5")

            print("\nCustomization options:")
            use_uppercase = input("Include uppercase letters? (y/n, default y): ").lower() != 'n'
            use_lowercase = input("Include lowercase letters? (y/n, default y): ").lower() != 'n'
            use_digits = input("Include digits? (y/n, default y): ").lower() != 'n'
            use_special = input("Include special characters? (y/n, default y): ").lower() != 'n'

            print("\n" + "="*50)
            print("Generated Passwords:")
            print("="*50)

            for i in range(count):
                password = generator.generate_password(
                    length, use_uppercase, use_lowercase, use_digits, use_special
                )
                print(f"{i+1:2d}. {password}")

            print("\nPassword strength tips:")
            print("- Use at least 12 characters")
            print("- Mix uppercase, lowercase, numbers, and symbols")
            print("- Avoid common words and patterns")
            print("- Use different passwords for different accounts")

            again = input("\nGenerate more passwords? (y/n): ").lower()
            if again != 'y':
                break

        except ValueError as e:
            print(f"Error: {e}")
            continue
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()
