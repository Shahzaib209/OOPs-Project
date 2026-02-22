class student:
    def __init__ (self,name,age):
        self.name=name
        self.age=age
    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}"
    def __add__(self,other):
        return self.age+other.age
    def __sub__(self,other):
        return self.age-other.age
    def __mul__(self,other):
        return self.age*other.age
    def __truediv__(self,other):
        return self.age/other.age
    def __floordiv__(self,other):
        return self.age//other.age
    def __mod__(self,other):
        return self.age%other.age
    def __pow__(self,other):
        return self.age**other.age
    def __and__(self,other):
        return self.age&other.age
    def __or__(self,other):
        return self.age|other.age
    def __xor__(self,other):
        return self.age^other.age
    def __lshift__(self,other):
        return self.age<<other.age
    def __rshift__(self,other):
        return self.age>>other.age
    def __ge__(self,other):
        return self.age>=other.age
    def __le__(self,other):
        return self.age<=other.age
    def __gt__(self,other):
        return self.age>other.age
    def __lt__(self,other):
        return self.age<other.age
    def __eq__(self,other):
        return self.age==other.age
    def __ne__(self,other):
        return self.age!=other.age
    def __iadd__(self,other):
        self.age+=other.age
        return self
    def __isub__(self,other):
        self.age-=other.age
        return self
    def __imul__(self,other):
        self.age*=other.age
        return self
    def __itruediv__(self,other):
        self.age/=other.age
        return self
    def __ifloordiv__(self,other):
        self.age//=other.age
        return self
    def __imod__(self,other):
        self.age%=other.age
        return self
    def __ipow__(self,other):
        self.age**=other.age
        return self
    def __iand__(self,other):
        self.age&=other.age
        return self
    def __ior__(self,other):
        self.age|=other.age
        return self
    def __ixor__(self,other):
        self.age^=other.age
        return self
    def __ilshift__(self,other):
        self.age<<=other.age
        return self
    def __irshift__(self,other):
        self.age>>=other.age
        return self
    def __ige__(self,other):
        self.age>=other.age
        return self
    def __ile__(self,other):
        self.age<=other.age
        return self
    def __igt__(self,other):
        self.age>other.age
        return self
    def __ilt__(self,other):
        self.age<other.age
        return self
    def __ieq__(self,other):
        self.age==other.age
        return self
    def __ine__(self,other):
        self.age!=other.age
        return self
    def __neg__(self):
        return -self.age
    def __pos__(self):
        return self.age
    def __abs__(self):
        return abs(self.age)
    def __invert__(self):
        return ~self.age
    def __round__(self):
        return round(self.age)
    def __floor__(self):
        return floor(self.age)
    def __ceil__(self):
        return ceil(self.age)
    def __int__(self):
        return int(self.age)
    def __float__(self):
        return float(self.age)
    def __complex__(self):
        return complex(self.age)
    def __oct__(self):
        return oct(self.age)
    def __hex__(self):
        return hex(self.age)
    def __index__(self):
        return self.age
    def __len__(self):
        return len(self.name)
    def __getitem__(self,key):
        return self.name[key]
    def __setitem__(self,key,value):
        self.name[key]=value
    def __delitem__(self,key):
        del self.name[key]
    def __contains__(self,key):
        return key in self.name
    def __iter__(self):
        return iter(self.name)
    def __reversed__(self):
        return reversed(self.name)
    def __next__(self):
        return next(self.name)
    def __call__(self):
        return self.name
    def __getattr__(self,name):
        return self.name
    def __setattr__(self,name,value):
        self.name=value
    def __delattr__(self,name):
        del self.name
    def __dir__(self):
        return dir(self.name)
    def __format__(self,format_spec):
        return format(self.name,format_spec)
    def __sizeof__(self):
        return sizeof(self.name)
    def __subclasshook__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
    def __instancecheck__(self,instance):
        return isinstance(self.name,instance)
    def __subclasscheck__(self,cls):
        return issubclass(self.name,cls)
# here we print all the things 
print(student("John",20))
# here we make a object 
obj=student("John",20)
# here we print all the things 
print(obj)