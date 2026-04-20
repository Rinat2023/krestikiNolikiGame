from datetime import datetime
import random
import string
import re


class User:

    def __init__(self, user_id, name, surname, birthday, email=None, password=None):
        self.user_id = user_id
        self.name = name
        self.surname = surname
        self.email = email
        self.password = password
        self.birthday = birthday

    def get_details(self):
        age = self.get_age()
        return (f"User ID: {self.user_id}\n"
                f"Name: {self.name} {self.surname}\n"
                f"Email: {self.email or 'Not set'}\n"
                f"Birthday: {self.birthday.strftime('%Y-%m-%d')}\n"
                f"Age: {age} years")

    def get_age(self):
        today = datetime.now()
        age = today.year - self.birthday.year
        if (today.month, today.day) < (self.birthday.month, self.birthday.day):
            age -= 1
        return age


class UserService:

    users = {}

    @classmethod
    def add_user(cls, user):
        if user.user_id in cls.users:
            raise ValueError(f"User with ID {user.user_id} already exists")
        cls.users[user.user_id] = user
        return True

    @classmethod
    def find_user(cls, user_id):
        return cls.users.get(user_id)

    @classmethod
    def delete_user(cls, user_id):
        if user_id in cls.users:
            del cls.users[user_id]
            return True
        return False

    @classmethod
    def update_user(cls, user_id, user_update):
        if user_id not in cls.users:
            return False

        user = cls.users[user_id]
        if user_update.name:
            user.name = user_update.name
        if user_update.surname:
            user.surname = user_update.surname
        if user_update.email:
            user.email = user_update.email
        if user_update.password:
            user.password = user_update.password
        if user_update.birthday:
            user.birthday = user_update.birthday
        return True

    @classmethod
    def get_number(cls):
        return len(cls.users)

    @classmethod
    def clear_all(cls):
        cls.users.clear()


class UserUtil:

    @staticmethod
    def generate_user_id():
        year_digits = str(datetime.now().year)[-2:]
        random_digits = ''.join([str(random.randint(0, 9)) for _ in range(7)])
        return int(year_digits + random_digits)

    @staticmethod
    def generate_password():
        length = random.randint(8, 12)

        password = [
            random.choice(string.ascii_uppercase),
            random.choice(string.ascii_lowercase),
            random.choice(string.digits),
            random.choice(string.punctuation)
        ]

        all_chars = string.ascii_letters + string.digits + string.punctuation
        password += [random.choice(all_chars) for _ in range(length - 4)]

        random.shuffle(password)
        return ''.join(password)

    @staticmethod
    def is_strong_password(password):
        if len(password) < 8:
            return False

        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in string.punctuation for c in password)

        return has_upper and has_lower and has_digit and has_special

    @staticmethod
    def generate_email(name, surname, domain):
        return f"{name.lower()}.{surname.lower()}@{domain}"

    @staticmethod
    def validate_email(email):
        pattern = r'^[a-zA-Z0-9]+(\.[a-zA-Z0-9]+)*@[a-zA-Z0-9]+(\.[a-zA-Z0-9]+)*\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))


if __name__ == "__main__":
    print("=== User Management System ===\n")

    # Генерация данных
    user_id = UserUtil.generate_user_id()
    password = UserUtil.generate_password()
    email = UserUtil.generate_email("riko", "kun", "gmail.com")

    print(f"Generated ID: {user_id}")
    print(f"Generated Password: {password}")
    print(f"Generated Email: {email}\n")

    # Создание пользователя
    user = User(
        user_id=user_id,
        name="Riko",
        surname="Kun",
        birthday=datetime(1999, 1, 11),
        email=email,
        password=password
    )

    # Добавление в систему
    UserService.add_user(user)
    print(f"Total users: {UserService.get_number()}\n")

    # Вывод информации
    print(user.get_details())