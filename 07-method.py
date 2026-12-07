class Student:

    school = '程序员'

    @classmethod
    def chow1(cls):
        print(f'cls:{cls}')
        print(cls.school)
        print('我是类方法')

    @staticmethod
    def chow2():
        print(Student.school)
        print('我是静态方法')



if __name__ == '__main__':
    s1 = Student()
    s1.chow1()
    print('_'*40)
    s1.chow2()