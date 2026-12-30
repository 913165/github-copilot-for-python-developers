class User:
    def __init__(self, name):
        self.name = name

    @staticmethod
    def is_valid(text):
        return 3 <= len(text) <= 10 and text.isalpha()

    @classmethod
    def from_email(cls, email):
        return cls(email.split("@")[0])


print(User.is_valid("Jack"))
print(User.is_valid("Jo"))
print(User.is_valid("Emma99"))
print(User.from_email("olivia@mail.com").name)
