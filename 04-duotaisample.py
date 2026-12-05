class HeroFighter:
    def power(self):
        return 60

class AdvHeroFighter(HeroFighter):
    def power(self):
        return 80


class EnemyFighter:
    def power(self):
        return 70


def object_play(hero, enemy):
    if hero.power() >= enemy.power():
        print('英雄机 战胜 敌机')
    else:
        print('英雄机 惜败 敌机')


if __name__ == "__main__":
    h1 = HeroFighter()
    e1 = EnemyFighter()

    if h1.power() >= e1.power():
        print('英雄1代 战胜 敌机1代')
    else:
        print('英雄1代 惜败 敌机1代')

    print('_'* 40)

    h2 = AdvHeroFighter()
    e1 = EnemyFighter()

    if h2.power() >= e1.power():
        print('英雄1代 战胜 敌机1代')
    else:
        print('英雄1代 惜败 敌机1代')

    print('_'* 40)

    h1 = HeroFighter()
    h2 = AdvHeroFighter()
    e1 = EnemyFighter()

    object_play(h1, e1)
    print('_'* 40)
    object_play(h2, e1)
    print('_'* 40)