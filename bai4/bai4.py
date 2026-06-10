import logging

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    handlers=[
        logging.FileHandler("roster_app.log"),
        logging.StreamHandler()
    ]
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"},
]

def find_player(roster, player_id):
    player_id = player_id.strip().upper()
    for player in roster:
        if player.get("player_id", "").upper() == player_id:
            return player
    return None


def calculate_actual_pay(player):
    try:
        salary = player["salary"]
        if player.get("status") == "Benched":
            return salary * 0.5
        return salary
    except KeyError:
        logging.error("Missing key while calculating salary")
        return 0


def display_roster(roster_list):
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")

    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("ID | Tên | Vị trí | Lương | Trạng thái")
    print("-" * 60)

    for player in roster_list:
        try:
            name = player.get("name", "Unknown")
            if player.get("status") == "Benched":
                name += " [DỰ BỊ]"

            print(f"{player.get('player_id')} | {name} | {player.get('role')} | {player.get('salary')} | {player.get('status','Unknown')}")

        except KeyError:
            print("Lỗi: Thiếu dữ liệu tuyển thủ")

    logging.info("Coach viewed the team roster.")


def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ ---")

    pid = input("Nhập ID: ").strip().upper()

    if find_player(roster_list, pid):
        print("ID đã tồn tại")
        logging.warning(f"Duplicate player ID {pid}")
        return

    name = input("Nhập tên: ").strip()
    role = input("Nhập role: ").strip()

    while True:
        try:
            salary = float(input("Nhập lương: "))
            if salary <= 0:
                raise ValueError
            break
        except ValueError:
            print("Lương không hợp lệ")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": pid,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }

    roster_list.append(new_player)
    logging.info(f"Signed new player {name} with salary {salary}")


def update_player_status(roster_list):
    pid = input("Nhập ID: ").strip().upper()

    player = find_player(roster_list, pid)

    if not player:
        print("Không tìm thấy")
        logging.warning(f"Failed update - Player ID {pid} not found")
        return

    print(player)

    choice = input("1. Lương 2. Trạng thái: ")

    if choice == "1":
        try:
            new_salary = float(input("Nhập lương mới: "))
            if new_salary <= 0:
                raise ValueError
            player["salary"] = new_salary
        except ValueError:
            print("Sai lương")
            return

    elif choice == "2":
        player["status"] = "Benched" if player["status"] == "Active" else "Active"

    logging.info(f"Updated player {pid}")


def generate_payroll_report(roster_list):
    print("\n--- PAYROLL ---")
    total = 0
    for player in roster_list:
        try:
            pay = calculate_actual_pay(player)
            total += pay
            print(player["player_id"], player["name"], pay)
        except KeyError:
            logging.error("Missing key while generating payroll report")

    print("Total:", total)
    logging.info(f"Generated monthly payroll report. Total: {total}")

def main():
    while True:
        choice = input("""===== RIKKEI ESPORTS ROSTER =====
1. Xem đội hình
2. Chiêu mộ player
3. Cập nhật player
4. Báo cáo lương
5. Thoát

Nhập vào lựa chọn của bạn: """)

        match choice:
            case "1":
                display_roster(roster)

            case "2":
                sign_player(roster)

            case "3":
                update_player_status(roster)

            case "4":
                generate_payroll_report(roster)

            case "5":
                print("Thoát hệ thống...")
                break

            case _:
                print("Lựa chọn không hợp lệ, thử lại.")

if __name__ == "__main__":
    main()
