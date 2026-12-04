class Prentice:
    def __init__(self):
        self.kongfu = '[黑马煎饼果子配方]'
        self.__money = 20000

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')

    def get_money(self):
        return self.__money


class TuSun:
    pass


if __name__ == '__main__':
    p = Prentice()
    print(p.kongfu)
    p.make_cake()

    print('_'*40)

    #print(p.__money)
    print(p.get_money())