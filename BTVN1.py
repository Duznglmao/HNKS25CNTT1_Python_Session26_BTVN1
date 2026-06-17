"""
Lỗi AttributeError vì trong lớp Warrior, lập trình viên đã quên gọi hàm khởi tạo của lớp cha.
Do đó các thuộc tính name, hp và attack_power không được tạo ra.
Cú pháp còn thiếu: super().__init__(name, hp, attack_power)

Nếu không dùng super() thì ta có thể gọi trực tiếp: Character.__init__(self, name, hp, attack_power)

Nếu sửa lỗi trên thì chương trình sẽ lỗi ở: if w1 > w2:
Cụ thể gây ra lỗi TypeError vì Python không biết cách so sánh hai đối tượng Warrior bằng dấu >.

Cần khai báo:  __gt__()
Ví dụ: def __gt__(self, other)
"""


class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()


w1 = Warrior("Arthur", 1000, 150, 50)
w2 = Warrior("Lancelot", 900, 180, 10)

print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")
