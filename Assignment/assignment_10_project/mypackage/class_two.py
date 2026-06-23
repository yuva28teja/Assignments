# mypackage/class_two.py

# Relative import
from .class_one import ClassOne

class ClassTwo:
    def __init__(self):
        self.value = 100
        print("Constructor of ClassTwo executed")

    def show(self):
        print("Value =", self.value)

    def use_class_one(self):
        obj = ClassOne()
        obj.display()