"""
create some functions with return ststement
1.Add
2.Mul

st-1: first create a class
st-2: every function inside class write a word self
st-3: every variable now access with self.
"""
class MATH_FUN:
    
    def ADD(self,a,b):
        return(a+b)

    def MUL(self,a,b):
        return(a*b)

obj=MATH_FUN()
add=obj.ADD(30,40)
mul=obj.MUL(30,40)
print('add:',add)
print('mul:',mul)

