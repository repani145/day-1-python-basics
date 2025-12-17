class InvalidNameError(Exception):
    pass
class InvalidAgeError(Exception):
    pass

def validate_name(name):
    # if not len(name):
    #     raise InvalidNameError("name can't be empty")
    if not name.isalpha():
        raise InvalidNameError("name should contain only alphabates")
    return True

def validate_age(age):
    if age<0:
        raise InvalidAgeError("age shold be more than 0")
    

def validate_marks(marks):
    if marks<0 or marks>100:
        raise ValueError("marks should be in between 0 to 100")


        
            