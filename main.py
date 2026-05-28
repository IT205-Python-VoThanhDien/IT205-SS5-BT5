while True:
    print("\n=============================================")
    print(" HỆ THỐNG QUẢN LÝ THỐNG KÊ HỌC VIÊN")
    print("=============================================")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Hiển thị hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    print("=============================================")
    
    choice = input("Nhập lựa chọn của bạn (1-3): ")
    
    if choice not in ['1', '2', '3']:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại!")
        continue
        
    if choice == '3':
        print("Thoát chương trình. Hẹn gặp lại!")
        break
        
    elif choice == '2':
        print("\n--- HƯỚNG DẪN SỬ DỤNG ---")
        print("- Chọn phím 1 để bắt đầu nhập dữ liệu hệ thống.")
        print("- Bạn cần nhập số chi nhánh, số lớp và số học viên theo từng lớp.")
        print("- Lưu ý: Số học viên không được phép nhập số âm.")
        print("- Hệ thống sẽ tự động tổng hợp báo cáo sau khi bạn nhập xong.")
        
    elif choice == '1':
        branch_count = int(input("\nNhập số lượng chi nhánh: "))
        
        max_students = -1         
        best_branch = 0           
        has_low_class = False     
        
        for branch in range(1, branch_count + 1):
            class_count = int(input(f"\nNhập số lớp học của Chi nhánh {branch}: "))
            branch_total = 0 
            
            for classroom in range(1, class_count + 1):
                
                while True:
                    student_count = int(input(f"  Nhập số học viên của Lớp {classroom}: "))
                    if student_count < 0:
                        print("  Lỗi: Số học viên không thể là số âm. Vui lòng nhập lại!")
                        continue
                    break 
    
                branch_total += student_count
                
                if student_count < 10:
                    low_student_classes += f"  - Chi nhánh {branch}, Lớp {classroom}: {student_count} học viên\n"
                    has_low_class = True
            
            print(f">>> Tổng số học viên của Chi nhánh {branch} là: {branch_total} học viên")
            
            if branch_total > max_students:
                max_students = branch_total
                best_branch = branch
                
        print("\n============= BÁO CÁO THỐNG KÊ =============")
        print(f"* Chi nhánh đông học viên nhất: Chi nhánh {best_branch} ({max_students} học viên)")
        
        print("\* Danh sách các lớp có sĩ số dưới 10 học viên:")
        if has_low_class:
            print(low_student_classes, end="")
        else:
            print("  Tuyệt vời! Không có lớp nào có sĩ số dưới 10 học viên.")