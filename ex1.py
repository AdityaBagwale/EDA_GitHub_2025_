class MATH_FUN:
    
    def ADD(self,a,b):
        return(a+b)

    def MUL(self,a,b):
        return(a*b)
    def SUB(self,a,b):
        return(a-b)

obj=MATH_FUN()
add=obj.ADD(30,40)
mul=obj.MUL(30,40)
sub=obj.SUB(40,30)
print('add:',add)
print('mul:',mul)
print('Sub:',sub)
