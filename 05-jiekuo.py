class AC:
    def cool_wind(self):
        pass

    def hot_wind(self):
        pass

    def swing_l_r(self):
        pass

class XiaoMi (AC):
    def cool_wind(self):
        print(f'小米核心制冷技术')
    def hot_wind(self):
        print(f'小米核心制热技术')
    def swing_l_r(self):
        print(f'小米静音左右摆风技术')

class Gree (AC):
    def cool_wind(self):
        print(f'Gree 核心制冷技术')
    def hot_wind(self):
        print(f'Gree 核心制热技术')
    def swing_l_r(self):
        print(f'Gree 静音左右摆风技术')

if __name__ == '__main__':
   xiao_mi = XiaoMi()
   xiao_mi.cool_wind()
   xiao_mi.hot_wind()
   xiao_mi.swing_l_r()

   gree = Gree()
   gree.cool_wind()
   gree.hot_wind()
   gree.swing_l_r()
