class Animal:
    def speak(self):
        pass


class Dog(Animal):
    def speak(self):
        print('狗叫：汪汪汪')

class Cat(Animal):
    def speak(self):
        print('猫叫：喵喵喵')


def make_noise(an: Animal):
    an.speak()


d = Dog()
c = Cat()
make_noise(d)
make_noise(c)