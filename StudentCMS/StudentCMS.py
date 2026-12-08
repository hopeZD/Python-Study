import Student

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


if __name__ == '__main__':
    cms = StudentCMS()
    cms.show_view()