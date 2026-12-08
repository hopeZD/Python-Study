from Student import Student

class StudentCMS(object):
    def __init__(self):
        self.stu_list = []

    def show_view(self):
        print('*'*50)
        print('学生管理系统V2.0')
        print('\t1.添加学员')
        print('\t2.修改学员')
        print('\t3.删除学员')
        print('\t4.查询某个学员')
        print('\t5.显示所有学员')
        print('\t6.保存信息')
        print('\t0.退出系统')
        print('*' * 50)

    def add_student(self):
        name = input('请输入学生姓名：')
        gender = input('请输入学生性别：')
        age = int(input('请输入学生年龄：'))
        phone = input('请输入手机号码：')
        desc = input('请输入描述信息: ')

        stu = Student(name, gender, age, phone, desc)
        self.stu_list.append(stu)
        print('添加{name}学生信息成功\n'.format(name=name))

    def del_student(self):
        pass

    def update_student(self):
        pass

    def search_one_student(self):
        pass

    def search_all_student(self):
        if len(self.stu_list) == 0:
            print('暂无学生信息， 请添加后查询！')
        else:
            for stu in self.stu_list:
                print(stu)
            print()

    def save_student(self):
        pass

    def start(self):

        while True:
            self.show_view()
            input_num = input('请输入您要操作的编号：')
            if input_num == '1':
                print('添加学生信息\n')
                self.add_student()
            elif input_num == '2':
                print('删除学生信息\n')
                self.del_student()
            elif input_num == '3':
                print('修改学生信息\n')
                self.update_student()
            elif input_num == '4':
                print('查询单个学生信息\n')
                self.search_one_student()
            elif input_num == '5':
                print('查询全部学生信息\n')
                self.search_all_student()
            elif input_num == '6':
                print('保存学生信息\n')
                self.save_student()
            elif input_num == '0':
                result = input('您确定要退出吗？(Y/N)')
                if result.lower() == 'y':
                    print('谢谢您的使用，期待下次再会！')
                    break
            else:
                print('录入有误，请从新录入！')
