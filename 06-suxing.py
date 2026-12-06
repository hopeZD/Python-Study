class Student:

    teacher_name = '水镜先生'
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return '姓名: %s, 年龄: %d' % (self.name, self.age)


if __name__ == '__main__':
    s1 = Student('曹操', 38)
    s2 = Student('曹操', 38)

    s1.name = '许褚'
    s1.age = 40

    print(f's1: {s1}')
    print(f's2: {s2}')
    print('_'*40)

    print(s1.teacher_name)
    print(s2.teacher_name)
    print(Student.teacher_name)
    print('_'*40)

    Student.teacher_name = '夯哥'
    print(s1.teacher_name)
    print(s2.teacher_name)
    print(Student.teacher_name)