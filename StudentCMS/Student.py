
class Student:
    def __init__(self,name,gender, age, phone, desc):
        """
        :param name: 学生姓名
        :param gender: 学生性别
        :param age: 年龄
        :param phone: 手机号
        :param desc: 详细描述
        """
        self.name = name
        self.gender = gender
        self.age = age
        self.phone = phone
        self.desc = desc

    def __str__(self):
        return f'name:{self.name}, gender:{self.gender}, age:{self.age}, phone:{self.phone} , desc:{self.desc}'

if __name__ == '__main__':
    s = Student(name='乔峰', gender='男', age=38, phone='18013971120', desc='丐帮帮主')
    print(s)