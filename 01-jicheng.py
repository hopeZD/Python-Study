
class Master:
    def __init__(self):
        self.kongfu = ['古法煎饼配方']

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼')


class School:
    def __init__(self):
        self.kongfu = ['印度抛饼法']

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼')


class Prentice(School, Master):
    def __init__(self):
        self.kongfu = ['独创法']

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼')

    def make_master_cake(self):
        print(f'运用{self.kongfu}制作煎饼')

if __name__ == '__main__':
    p = Prentice()
    p.kongfu
    p.make_cake()

