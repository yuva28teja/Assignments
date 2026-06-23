from mypackage import ClassOne, ClassTwo

# main.py

# Import method 1
import mypackage.class_one

# Import method 2
from mypackage.class_two import ClassTwo

# Import using package
from mypackage import ClassOne

# Alias import
import mypackage.class_one as c1


print("----- Creating Object of ClassOne -----")
obj1 = ClassOne()
obj1.display()
print("Name =", obj1.get_name())


print("\n----- Creating Object of ClassTwo -----")
obj2 = ClassTwo()
obj2.show()

print("\n----- Using Relative Import -----")
obj2.use_class_one()


print("\n----- Alias Import -----")
alias_obj = c1.ClassOne()
alias_obj.display()