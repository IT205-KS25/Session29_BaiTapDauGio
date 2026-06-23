from __future__ import annotations
from abc import ABC, abstractmethod

class BaseCharacter(ABC):
    def __init__(self, base_hp = 0):
        self.__base_hp = base_hp
        self.attack_enemy = 0
    @property
    def base_hp(self):
        return self.__base_hp
    
    @abstractmethod
    def attack_enemy(self):
        pass
        
    def __add__(self, other):
        if isinstance(other, BaseCharacter):
            return self.base_hp + other.base_hp
        raise TypeError("Nhân vật không xác định!")
    

class MagicalStance():
    def __init__(self):
        self.attack_enemy = 0
     
    def attack_enemy(self):
        self.attack_enemy = 150.0
    

class Warrior(BaseCharacter):
    def __init__(self, strength, base_hp=0):
        super().__init__(base_hp)

        self.strength = strength

    def attack_enemy(self):
        self.attack_enemy = self.strength * 2.5
    

class Spellblade(Warrior, MagicalStance):
    def __init__(self, strength, base_hp=0):
        super().__init__(strength, base_hp)

    def attack_enemy(self):
        self.attack_enemy = Warrior.attack_enemy + MagicalStance.attack_enemy
        
    

# def apply_battleground_effect(environment, character):
    

hero_hp = None
hero_strength = None


while True:
    print("===== RPG GAME CORE MENU =====")
    print(" 1. Khởi tạo Ma kiếm sĩ Spellblade & Xem cấu trúc MRO")
    print(" 2. Ra lệnh tấn công & Kích hoạt chiến trường (Duck Typing)")
    print(" 3. Thoát")

    user_choice = input("Chọn chức năng (1-2): ")

    match user_choice:
        case "1":
            hero_hp = float(input("Nhập vào chỉ số HP (Máu) cho Ma kiếm sĩ: "))
            hero_strength = float(input("Nhập vào chỉ số Strenght (Sức mạnh) cho Ma kiếm sĩ: "))

            current_hero = Spellblade(hero_strength, hero_hp)
            overloading_result = current_hero.__add__(current_hero)

            print("[Thành công]: Khởi tạo nhân vật Spellblate thành công!")
            print(f'[MRO Architecture]:', end = "")
            for cls in (type(current_hero).__mro__):
                print(f' --> {cls.__name__}', end="")
            print(f'\n[Overloading __add__]: Tổng HP tích lũy khi gộp đội hình: {overloading_result}')

        case "2":
            current_hero = Spellblade(hero_strength, hero_hp)
            print("--- THI THIẾT KẾ GIAO TRANH & DUCK TYPING ---")
            print(f"[Đa hình]: Spellblade vung kiếm ma thuật gây tổng sát thương: {current_hero.attack_enemy} DMG")
            print(f"[Duck Typing]:")

        case "3":
            print("Thoát Game!")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại!")
            continue

