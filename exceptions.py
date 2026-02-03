class ContactError(Exception):
    pass

class InvalidContactInfoError(ContactError):
    pass

class ContactNotFoundError(ContactError):
    pass

class ContactAlreadyExistsError(ContactError):
    pass