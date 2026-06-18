roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]

def write_log(level, message):
    try:
        with open("roster_app.log", "a", encoding="utf-8") as f:
            f.write(f"[{level}] - {message}")
    except IOError:
        print("[Lỗi hệ thống]: Không thể ghi file log.")

def calculate_actual_pay(player_dict):
    status = player_dict.get("status", "Unknown") 
    salary = player_dict.get("salary", 0.0)
    if status == "Active":
        return salary
    elif status == "Benched":
        return salary * 0.5
    else:
        return 0.0

def display_roster(roster_list):
    write_log("INFO", "Coach viewed the team roster.")
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống.")
        return
    print("--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print("ID       | Tên tuyển thủ        | Vị trí          | Lương        | Trạng thái")
    print("-" * 80)
    for player in roster_list:
        try:
            p_id = player["player_id"]
            role = player["role"]
            salary = player["salary"]
            status = player.get("status", "Unknown")
            name_display = player["name"]
            if status == "Benched":
                name_display = f"{player['name']} [DỰ BỊ]"
            print(f"{p_id:<8} | {name_display:<20} | {role:<15} | {salary:<12,.1f} | {status}")
        except KeyError:
            print("[Lỗi dữ liệu]: Thành viên đội hình bị thiếu thông tin cấu trúc!")

def sign_player(roster_list):
    print("--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper() 
    if player_id == "":
        print("Mã tuyển thủ không được để trống.")
        return
    for player in roster_list:
        if player["player_id"] == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            write_log("WARNING", f"Failed to sign player - Duplicate player ID {player_id}")
            return
    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: "))
            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            write_log("WARNING", "Failed to sign player - Invalid salary input")
    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")
    write_log("INFO", f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list):
    print("--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    target_player = None
    for player in roster_list:
        if player["player_id"] == player_id:
            target_player = player
            break
    if target_player is None:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        write_log("WARNING", f"Failed to update player - Player ID {player_id} not found")
        return
    print(f"Tuyển thủ: {target_player['name']} | Vị trí: {target_player['role']}")
    print(f"Lương hiện tại: {target_player['salary']} | Trạng thái hiện tại: {target_player['status']}")
    print("Bạn muốn cập nhật:1. Cập nhật lương2. Cập nhật trạng thái thi đấu")
    
    sub_choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    match sub_choice:
        case "1":
            while True:
                try:
                    new_salary = float(input("Nhập mức lương mới: "))
                    if new_salary <= 0:
                        print("Lương phải là số dương. Vui lòng nhập lại.")
                        continue
                    break
                except ValueError:
                    print("Lương phải là số hợp lệ. Vui lòng nhập lại.")
            
            old_salary = target_player["salary"]
            target_player["salary"] = new_salary
            print(f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
            write_log("INFO", f"Updated player {player_id} salary from {old_salary} to {new_salary}")
            
        case "2":
            print("Chọn trạng thái mới:1. Active2. Benched")
            status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
            if status_choice == "1":
                target_player["status"] = "Active"
            elif status_choice == "2":
                target_player["status"] = "Benched"
            else:
                print("Lựa chọn sai, giữ nguyên trạng thái cũ.")
                return
            print(f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
            write_log("INFO", f"Updated player {player_id} status to {target_player['status']}")
        case _:
            print("Lựa chọn không hợp lệ.")

def generate_payroll_report(roster_list):
    print("--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return
    print("ID       | Tên tuyển thủ    | Trạng thái | Lương gốc    | Lương thực nhận")
    print("-" * 80)
    
    total_payroll = 0.0
    for player in roster_list:
        try:
            if "salary" not in player:
                raise KeyError("salary")
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            print(f"{player['player_id']:<8} | {player['name']:<16} | {player['status']:<10} | {player['salary']:<12,.1f} | {actual_pay:<12,.1f}")
        except KeyError as e:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            write_log("ERROR", f"Missing key while generating payroll report: {e}")
            total_payroll = 0.0
            break
    print("-" * 80)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
    write_log("INFO", f"Generated monthly payroll report. Total: {total_payroll}")

is_running = True
while is_running:
    print("===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
    print("1. Xem đội hình thi đấu hiện tại")
    print("2. Chiêu mộ tuyển thủ mới")
    print("3. Cập nhật lương & Trạng thái thi đấu")
    print("4. Báo cáo quỹ lương hàng tháng")
    print("5. Thoát hệ thống")
    print("==================================================")
    
    choice = input("Chọn chức năng (1-5): ").strip()
    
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
            print("Đang đóng hệ thống quản lý")
            write_log("INFO", "System shutdown successfully.")
            is_running = False
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 5")