GIA_TRANG = 1200
TRANG_TOI_DA = 20
giay_con = 30
hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi

def gui_lenh_in(ma_sv, so_trang):
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False
    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True

def xem_hang_doi():
    tong = 0
    for i, lenh in enumerate(hang_doi, start=1):
        print(f'{i}. {lenh["ma_sv"]} - {lenh["so_trang"]} trang')
        tong += lenh["so_trang"]
    return tong

def in_tiep():
    global giay_con
    if not hang_doi:
        return -1
    lenh = hang_doi[0]
    if lenh["so_trang"] > giay_con:
        return -1
    hang_doi.pop(0)
    giay_con -= lenh["so_trang"]
    return lenh["so_trang"] * GIA_TRANG

if __name__ == "__main__":
    print("Hàng đợi in phòng máy")