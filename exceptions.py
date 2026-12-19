class ValidPasswordError(Exception):
    def __init__(self, message):
        super().__init__(message)
        self.message = message

class MisMatchedPassword(Exception):
    def __init__(self, message):
        super().__init__(message)
        self.message = message