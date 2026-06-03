students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]



def find_student_by_id(student_list, student_id):
    """Tìm kiếm học viên theo ID. Trả về dictionary học viên nếu thấy, ngược lại trả về None."""
    for student in student_list:
        if student["student_id"] == student_id:
            return student
    return None

def validate_score(score_input):
    """Kiểm tra điểm số hợp lệ (phải là số và nằm trong khoảng từ 0 đến 10)."""
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return True
        return False
    except ValueError:
        return False

def get_rank(average_score):
    """Nhận vào điểm trung bình và trả về chuỗi xếp loại."""
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
        
    for i, student in enumerate(student_list, start=1):
        print(f"{i}. Mã: {student['student_id']} | Tên: {student['name']:<15} | Toán: {student['math_score']} | Anh: {student['english_score']}")


def add_student(student_list):
    while True:
        student_id = input("Nhập mã học viên mới: ").strip().upper()
        if not student_id:
            print(" Mã học viên không được để trống!")
            continue
            
        
        if find_student_by_id(student_list, student_id) is not None:
            print(" Mã học viên đã tồn tại, vui lòng nhập mã khác!")
            continue
        break

    while True:
        new_name = input("Nhập tên học viên mới: ").strip().title()
       
        if not new_name:
            print(" Tên học viên không được để trống hoặc chỉ toàn khoảng trắng!")
            continue
        break

    
    while True:
        math_new = input("Nhập điểm Toán: ").strip()
        if not validate_score(math_new):
            print(" Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")
            continue
        break

   
    while True:
        english_new = input("Nhập điểm Tiếng Anh: ").strip()
        if not validate_score(english_new):
            print(" Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")
            continue
        break

    # Thêm học viên mới vào list
    student_list.append({
        "student_id": student_id,
        "name": new_name,
        "math_score": float(math_new),
        "english_score": float(english_new)
    })
    print(" Thêm học viên thành công!")

def update_score(student_list):
    student_id = input("Nhập mã học viên cần cập nhật điểm: ").strip().upper()
    student = find_student_by_id(student_list, student_id)
    
    if student is None:
        print(f" Không tìm thấy học viên mang mã [{student_id}]!")
        return

    print(f"🔄 Đang cập nhật điểm cho học viên: {student['name']}")
    
   
    while True:
        new_math = input("Nhập điểm Toán mới: ").strip()
        if not validate_score(new_math):
            print(" Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")
            continue
        break

    while True:
        new_english = input("Nhập điểm Tiếng Anh mới: ").strip()
        if not validate_score(new_english):
            print(" Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")
            continue
        break

   
    student["math_score"] = float(new_math)
    student["english_score"] = float(new_english)
    print("💪 Đã cập nhật điểm thành công!")


def evaluate_students(student_list):
    if not student_list:
        print("Danh sách học viên trống, không thể đánh giá!")
        return
        
    print("\n--- KẾT QUẢ ĐÁNH GIÁ HỌC LỰC ---")
    for student in student_list:
        # Tính điểm trung bình
        avg_score = (student["math_score"] + student["english_score"]) / 2
        # Lấy xếp loại từ hàm trợ giúp
        rank = get_rank(avg_score)
        print(f"Mã: {student['student_id']} | Tên: {student['name']:<15} | ĐTB: {avg_score:.2f} | Xếp loại: {rank}")



def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
        print("1. Hiển thị danh sách học viên")
        print("2. Thêm học viên mới")
        print("3. Cập nhật điểm thi theo mã học viên")
        print("4. Đánh giá học lực của toàn bộ học viên")
        print("5. Thoát chương trình")
        
        choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
        
        if choice == "1":
            display_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            update_score(students)
        elif choice == "4":
            evaluate_students(students)
        elif choice == "5":
            print("\n Cảm ơn bạn đã sử dụng hệ thống! Hẹn gặp lại.")
            break
        else:
            # Bẫy 3: Nhập sai lựa chọn menu
            print(" Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 5!")

if __name__ == "__main__":
    main()  