HOC_PHI = 10000 
lop = [ 
{"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []}, 
{"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []}, 
{"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []}, 
] 
def dang_ky(ma_lop, ma_sv):
    for item in lop:
        if item["ma"] == ma_lop:
            if ma_sv in item["ds_sv"]:
                return False

            if len(item["ds_sv"]) >= item["si_so"]:
                return False

            item["ds_sv"].append(ma_sv)
            return True

    return False 
def xem_lop():
    tong_hoc_phi = 0

    for item in lop:
        so_sv = len(item["ds_sv"])
        hoc_phi_lop = so_sv * HOC_PHI

        print("Mã lớp:", item["ma"])
        print("Tên lớp:", item["ten"])
        print("Số sinh viên:", str(so_sv) + "/" + str(item["si_so"]))

        tong_hoc_phi += hoc_phi_lop

    print("Tổng học phí đã thu:", tong_hoc_phi)

    return tong_hoc_phi

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    lop_cu_obj = None
    lop_moi_obj = None

    for item in lop:
        if item["ma"] == lop_cu:
            lop_cu_obj = item

        if item["ma"] == lop_moi:
            lop_moi_obj = item

    if lop_cu_obj is None or lop_moi_obj is None:
        return False

    if ma_sv not in lop_cu_obj["ds_sv"]:
        return False

    if ma_sv in lop_moi_obj["ds_sv"]:
        return False

    if len(lop_moi_obj["ds_sv"]) >= lop_moi_obj["si_so"]:
        return False

    lop_cu_obj["ds_sv"].remove(ma_sv)
    lop_moi_obj["ds_sv"].append(ma_sv)

    return True
if __name__ == "__main__":
    print("===== KIỂM THỬ ĐĂNG KÝ LỚP =====")

    print("Đăng ký SV01 vào L01:", dang_ky("L01", "SV01"))
    print("Đăng ký SV02 vào L01:", dang_ky("L01", "SV02"))
    print("Đăng ký trùng SV01:", dang_ky("L01", "SV01"))
    print("Đăng ký khi lớp đầy:", dang_ky("L01", "SV03"))

    print("\n===== KIỂM THỬ CHUYỂN LỚP =====")

    print("Chuyển SV01 từ L01 sang L02:",
          chuyen_lop("SV01", "L01", "L02"))

    print("Chuyển sinh viên không tồn tại:",
          chuyen_lop("SV99", "L01", "L02"))

    print("\n===== KIỂM TRA DANH SÁCH LỚP =====")
    xem_lop()