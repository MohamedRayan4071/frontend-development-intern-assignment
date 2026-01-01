class UserNotFoundException(Exception):
    def __init__(self, name):
        self.name = name

class CannotCreateUserException(Exception):
    def __init__(self, name):
        self.name = name