
data = [
    ("Levi", 120, 2500),      
    ("SofM", 150),            
    ("Optimus", 100, "N/A")   
]

def process(ds):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for p in ds:
        try:
            t = p[0]
            m = p[1]
            r = p[2]  
            
            b = (m * 10) + (int(r) * 0.5)
            print("Tuyển thủ", t, "nhận được", b, "RP")
            
        except IndexError:
            print(f"[{p[0]}]: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
        except ValueError:
            print(f"[{t}]: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

# Chạy hệ thống
process(data)