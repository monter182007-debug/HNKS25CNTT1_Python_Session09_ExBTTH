# Du lieu tho
branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False]


# In menu
while True:
    print("===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")

    choice = input("Nhap vao lua chon cua ban(1-4): ")
    if choice == "1":
       print("--- BAO CAO DOANH THU TONG HOP ---")
       print(f"{'Ten co so':<25}| {'Doanh thu':<18}| {'Trang thai'}")
       print("-"*60)
       total = 0
       for i in range(len(branch_names)):
           status="Dat" if target_achieved[i] else "Khong dat"
           print(f"{branch_names[i]:<25}| {daily_revenues[i]:<18}| {status}")
        
       print("-"*60)
       total = sum(daily_revenues)
       print(f"TONG DOANH THU TOAN VUNG: {total}")

    elif choice == "2":
        # Tim gia tri cao nhat nho nhat
        max_rev = max(daily_revenues)
        min_rev = min(daily_revenues)
        # Tim index max min 
        max_index = daily_revenues.index(max_index)
        min_index = daily_revenues.index(min_rev)
        print("--- THONG KE CO SO NOI BAT ---")
        print(f"Co so co doanh thu cao nhat: {branch_names[max_index]} ({max_rev}) VND")
        print(f"Co so co doanh thu thap nhat: {branch_names[max_index]} ({max_rev}) VND")
    elif choice == "3":
        failed_branches = []
        for i in range(len(branch_names)):
            if target_achieved[i] == False:
                failed_branches.append(branch_names[i])
        print("--- DANH SACH CO SO CAN HO TRO TRA CUU DUOC ---")
        print(failed_branches)
    elif choice == "4":
        print("He thong ghi nhan du lieu hoan tat .Tam biet!")
        break
    else:
        print("Vui long nhap lua chon tu(1-4)")
















































