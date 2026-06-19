from abc import ABC, abstractmethod
import sys


class Champion(ABC):

    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        self.champion_id = champion_id.strip().upper()
        self.name = " ".join(name.strip().split()).title()
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self) -> float:
        pass

    def get_combat_power(self) -> float:
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __radd__(self, other):
        if isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        return NotImplemented


class Warrior(Champion):

    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, shield_bonus: int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus if shield_bonus >= 0 else 0

    def calculate_skill_damage(self) -> float:
        return float(self.base_atk * 2 + self.shield_bonus)


class Mage(Champion):

    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, ability_power: float):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power if ability_power > 0 else 1.0

    def calculate_skill_damage(self) -> float:
        return float(self.base_atk * self.ability_power)


def find_champion(champion_id: str, pool: list) -> Champion:
    clean_id = champion_id.strip().upper()
    for champ in pool:
        if champ.champion_id == clean_id:
            return champ
    return None


def display_champion_pool(pool: list) -> None:
    print("--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(f"{'Mã':<7} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<16} | Chiến lực")
    print("-" * 85)
    for champ in pool:
        class_name = champ.__class__.__name__
        if class_name == "Warrior":
            spec_info = f"Armor: {champ.shield_bonus}"
        else:
            spec_info = f"AP: {champ.ability_power}"
            
        print(f"{champ.champion_id:<7} | {champ.name:<18} | {class_name:<8} | "
              f"{champ.base_hp:<5} | {champ.base_atk:<5} | {spec_info:<16} | {champ.get_combat_power():.0f}")
    print("-" * 85)


def handle_add_champion(pool: list) -> None:
    print("--- TẠO TƯỚNG MỚI ---")
    print("1. Hệ Warrior")
    print("2. Hệ Mage")
    type_choice = input("Chọn hệ tướng (1-2): ").strip()
    
    if type_choice not in ["1", "2"]:
        print("Lựa chọn hệ tướng không hợp lệ!")
        return

    champion_id = input("Nhập mã tướng: ").strip().upper()
    if find_champion(champion_id, pool):
        print(f"Lỗi: Mã tướng '{champion_id}' đã tồn tại trong bể tướng!")
        return

    name = input("Nhập tên tướng: ")
    
    try:
        base_hp = int(input("Nhập HP: "))
        base_atk = int(input("Nhập ATK: "))
    except ValueError:
        print("Lỗi: HP và ATK phải là các số nguyên!")
        return

    if type_choice == "1":
        try:
            shield_bonus = int(input("Nhập Armor: "))
        except ValueError:
            print("Lỗi: Armor phải là một số nguyên!")
            return
        new_champ = Warrior(champion_id, name, base_hp, base_atk, shield_bonus)
        pool.append(new_champ)
        print("Thêm tướng Warrior thành công!")
        print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {new_champ.get_combat_power():.0f}")
        
    elif type_choice == "2":
        try:
            ability_power = float(input("Nhập hệ số phép thuật (AP): "))
        except ValueError:
            print("Lỗi: AP phải là một số thập phân!")
            return
        new_champ = Mage(champion_id, name, base_hp, base_atk, ability_power)
        pool.append(new_champ)
        print("Thêm tướng Mage thành công!")
        print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {new_champ.get_combat_power():.0f}")


def handle_compare_champions(pool: list) -> None:
    print("--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    champ1 = find_champion(id1, pool)
    
    id2 = input("Nhập mã tướng thứ hai: ").strip().upper()
    champ2 = find_champion(id2, pool)

    if not champ1:
        print(f"Mã tướng {id1} không hợp lệ!")
    if not champ2:
        print(f"Mã tướng {id2} không hợp lệ!")
    if not champ1 or not champ2:
        return

    print("Thông tin so sánh:")
    print(f"{champ1.champion_id} - {champ1.name} | Hệ: {champ1.__class__.__name__} | Chiến lực: {champ1.get_combat_power():.0f}")
    print(f"{champ2.champion_id} - {champ2.name} | Hệ: {champ2.__class__.__name__} | Chiến lực: {champ2.get_combat_power():.0f}")
    
    print("Kết quả:")
    if champ1 > champ2:
        print(f"{champ1.champion_id} - {champ1.name} mạnh hơn {champ2.champion_id} - {champ2.name}.")
    elif champ2 > champ1:
        print(f"{champ2.champion_id} - {champ2.name} mạnh hơn {champ1.champion_id} - {champ1.name}.")
    else:
        print(f"Hai quân cờ {champ1.champion_id} và {champ2.champion_id} có chiến lực cân bằng nhau.")


def handle_team_power(pool: list) -> None:
    print("--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
    raw_input = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
    id_list = [item.strip().upper() for item in raw_input.split(",") if item.strip()]
    
    if not id_list:
        print("Danh sách đội hình trống!")
        return

    print("Danh sách đội hình:")
    valid_champions = []
    count = 1
    
    for champ_id in id_list:
        champ = find_champion(champ_id, pool)
        if champ:
            print(f"{count}. {champ.champion_id} - {champ.name} | Chiến lực: {champ.get_combat_power():.0f}")
            valid_champions.append(champ)
            count += 1
        else:
            print(f"Mã tướng [{champ_id}] không hợp lệ, bỏ qua!")

    if not valid_champions:
        print("Không có quân cờ hợp lệ nào trong đội hình để tính toán.")
        return

    total_power = sum(valid_champions)
    print(f"Tổng chiến lực đội hình: {total_power:.0f}")


def display_menu() -> None:
    print("===== VIETCOMBANK DIGIBANK SIMULATOR =====")
    print("1. Hiển thị bể tướng hiện có")
    print("2. Thêm quân cờ mới")
    print("3. So sánh 2 quân cờ")
    print("4. Tính tổng chiến lực Đội Hình Ra Sân")
    print("5. Thoát chương trình")
    print("==========================================")


champion_pool = [
    Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0)
]

while True:
    display_menu()
    choice = input("Chọn chức năng (1-5): ").strip()
    
    if choice == "1":
        display_champion_pool(champion_pool)
    elif choice == "2":
        handle_add_champion(champion_pool)
    elif choice == "3":
        handle_compare_champions(champion_pool)
    elif choice == "4":
        handle_team_power(champion_pool)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
        sys.exit(0)
    else:
        print("Chức năng không hợp lệ, vui lòng nhập lại số từ 1 đến 5.")