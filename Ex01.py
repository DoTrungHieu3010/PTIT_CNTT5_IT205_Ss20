# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

def tinh_toan(kills, deaths, assists):
    return (int(kills) + int(assists)) / int(deaths)

# Hàm xử lý dồn cục, không có cơ chế bẫy lỗi
def process_tournament_leaderboard(player_stats_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in player_stats_list:
        name, kills, deaths, assists = player  # Unpack biến rõ nghĩa
        
        try:
            kda = tinh_toan(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.1f}")
        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo!")
            continue
        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            continue

# Chạy hệ thống
process_tournament_leaderboard(data)