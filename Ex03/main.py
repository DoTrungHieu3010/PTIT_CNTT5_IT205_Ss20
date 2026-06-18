matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

def write_custom_log(level, message):
    try:
        with open("tournament_app.log", "a", encoding="utf-8") as f:
            f.write(f"[{level}] - {message}")
    except IOError:
        print("[Hệ Thống Log]: Không thể ghi log vào file do lỗi ổ đĩa hoặc phân quyền")

def determine_winner(match):
    if match["status"] != "Completed":
        return "Not Started"
    if match["score_a"] > match["score_b"]:
        return match["team_a"]
    elif match["score_b"] > match["score_a"]:
        return match["team_b"]
    else:
        return "Draw"

def display_matches(match_list):
    write_custom_log("INFO", "User viewed the match list.")
    if len(match_list) == 0:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return
    print("--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print("Mã trận    | Đội A           | Đội B           | Tỷ số   | Trạng thái")
    print("-" * 70)
    for match in match_list:
        try:
            m_id = match["match_id"]
            t_a = match["team_a"]
            t_b = match["team_b"]
            s_a = match["score_a"]
            s_b = match["score_b"]
            status = match["status"]
            print(f"{m_id:<10} | {t_a:<15} | {t_b:<15} | {s_a}-{s_b:<5} | {status}")
        except KeyError:
            print("[Lỗi dữ liệu]: Trận đấu bị thiếu trường thông tin (KeyError)!")

def add_match(match_list):
    print("--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()
    if match_id == "":
        print("Mã trận đấu không được để trống.")
        write_custom_log("WARNING", "User tried to add a match with empty match ID.")
        return
    for match in match_list:
        if match["match_id"] == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            write_custom_log("WARNING", f"Match ID {match_id} already exists.")
            return
    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()
    if team_a == "" or team_b == "":
        print("Tên đội không được để trống.")
        write_custom_log("WARNING", "User tried to add a match with empty team name.")
        return
    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    write_custom_log("INFO", f"Match {match_id} added successfully")

def update_score(match_list):
    print("--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    target_match = None
    for match in match_list:
        if match["match_id"] == match_id:
            target_match = match
            break
    if target_match is None:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        write_custom_log("WARNING", f"User tried to update non-existing match {match_id}")
        return
    print(f"Trận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    
    while True:
        try:
            score_a = int(input("Nhập điểm Đội A: "))
            if score_a < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                write_custom_log("ERROR", f"Negative score input detected: {score_a}")
                continue
            break
        except ValueError:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            write_custom_log("ERROR", "Invalid score input for Đội A")

    while True:
        try:
            score_b = int(input("Nhập điểm Đội B: "))
            if score_b < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                write_custom_log("ERROR", f"Negative score input detected: {score_b}")
                continue
            break
        except ValueError:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            write_custom_log("ERROR", "Invalid score input for Đội B")
    if score_a == 0 and score_b == 0:
        confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        if confirm == 'y':
            target_match["status"] = "Completed"
        else:
            target_match["status"] = "Pending"
    else:
        target_match["status"] = "Completed"

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    print(f"Thành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    write_custom_log("INFO", f"Match {match_id} score updated successfully")

def generate_report(match_list):
    print("--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    completed_count = 0
    
    for match in match_list:
        if match["status"] == "Completed":
            winner = determine_winner(match)
            if winner == "Draw":
                res_str = "Kết quả: Hòa (Draw)"
            else:
                res_str = f"Kết quả: {winner}"
            print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | {res_str}")
            completed_count += 1
    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")
    print(f"Tổng số trận đã hoàn thành: {completed_count}")
    write_custom_log("INFO", "User generated tournament report.")

is_running = True
while is_running:
    print("===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
    print("1. Hiển thị lịch thi đấu & Kết quả")
    print("2. Thêm trận đấu mới")
    print("3. Cập nhật tỷ số trận đấu")
    print("4. Báo cáo thống kê")
    print("5. Thoát chương trình")
    print("==================================================")
    
    choice = input("Chọn chức năng (1-5): ").strip()
    
    match choice:
        case "1":
            display_matches(matches)
        case "2":
            add_match(matches)
        case "3":
            update_score(matches)
        case "4":
            generate_report(matches)
        case "5":
            print("Đang đóng hệ thống giải đấu. Tạm biệt!")
            write_custom_log("INFO", "System shutdown successfully")
            is_running = False
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 5")
            write_custom_log("WARNING", "Invalid menu choice selected")