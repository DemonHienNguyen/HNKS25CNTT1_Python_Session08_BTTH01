""" 
    Input: 
        + Nhập lựa chọn của menu - Choose 
        + Chức năng 1:
            - Nhập Tài khoản của người đăng Video 
            - Nhập tiêu đề của video
            - nhập mô ta video
            - Danh sách Hashtag, cạch nhau bởi dấu phẩy
        + Chức năng 3:
            - Cho người dùng nhập hashtag
        + Chức năng 4: 
            - Cho người dùng nhập từ khóa cần tìm
    Output:
        + Chức năng 1:
            hiện thong tin cần được định dạng lại
        + Chức năng 2:
            Hiển thị tên tài khoản ban đầu 
            Hiển thị tài khoản sau khi được chuẩn hóa
        + Chức năng 3:
            Hiển thị thông báo
                + Hợp lệ và không hợp lệ vì lý do gì ?
        + Chức năng 4:
            Hiển thị những từ khóa xuất hiện trong bài
    Đề xuất giải pháp:
        + Ta sẽ sử dụng vòng lặp while được sử dụng trong menu
        + Sử dụng match - case cho từng trường hợp của lựa chọn đó
        + NẾU NHẬP SAI DỮ LIỆU HOẶC NHẬP KHÁC MENU 
        => Thông báo không có chức năng đó và cho người dùng nhập lại
        + Còn lại các chức năng ta sử dụng String Method cũng như sử dụng 
        If Elif Else để xét trường hợp
    Thiết kế thuật toán:
        + Ta sẽ để người dùng nhập lựa chọn menu cần phải nhập
        + NẾU LỰA CHỌN MENU KHÔNG PHẢI LÀ SỐ HAY KHÁC CHỨC NĂNG
        = > THÔNG BÁO LỰA CHỌN KHÔNG HỢP LỆ VÀ YÊU CẦU NHẬP LẠ
        + Chức năng 1:
            cho người dùng nhập các giá trị như :
            - Nhập Tài khoản của người đăng Video
            + NẾU TÊN TÀI KHOẢN RỖNG HAOWCJ CHỈ CHỨA KHOẢNG TRẮNG:
            => THÔNG BÁO TÊN TÀI KHOẢN KHÔNG ĐƯỢC ĐỂ TRỐNG 
                + CHO NGƯỜI DÙNG NHẬP LẠI
            - Nhập tiêu đề của video
            + NẾU TIÊU DỀ VIDEO CỦA NGƯỜI DÙNG RỖNG HOẶC CHỨA KHOẢNG TRẮNG
            => THỐNG VÁO TIÊU ĐỀ KHÔNG ĐƯỢC TRỐNG
                + CHO NGƯỜI DÙNG NHẬP LẠI
            - nhập mô ta video
            + NẾU MO TẢ VIDEO RỖNG HOẶC CHỨA KHOẢNG TRẮNG:
            => THÔNG BÁO NGƯỜI DÙNG: MÔ TẢ VIDEO KHÔNG ĐƯỢC ĐỂ RỖNG 
            - Danh sách Hashtag, cạch nhau bởi dấu phẩy

        + Sau khi nhập xong sẽ hiển thị như sau:
            - Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối
            - Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ
            - Mô tả sau khi loại bỏ khoảng trắng đầu và cuối
            - Độ dài mô tả video
            - Số lượng từ trong mô tả video
            - Danh sách hashtag sau khi chuẩn hóa khoảng trắng
            - Số lượng hashtag
            - Mô tả video được chuyển toàn bộ sang chữ thường
            - Mô tả video được chuyển toàn bộ sang chữ hoa
        + Chức năng 2: Chuẩn hoắ tên tài khoản tik tok
            + sẽ hiển thị tên tài khoản trước khi định dạng và sau khi định dạng lại
        + Chức năng 3: Kiểm tra
            + cho người dùng nhập một hashtag
            có kiểm tra các trường như sau:
                    Hashtag không được rỗng

                    Hashtag phải bắt đầu bằng ký tự #

                    Hashtag không được chứa khoảng trắng

                    Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #

                    Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #
                    
            nếu hashtag hợp lệ ta hiển thị thông báo
            Hastag hợp lệ
            => Thêm hashtag vào danh sách hashtag của video đó
            + Nếu không hợp lệ ta sẽ hiển thị lý do sao không hợp lệ !
            + chức năng 4: 
                Kiểm tra từ khóa đó có tồn tại trong mô tả hay không
                    + Có thì thay thế bằng từ khóa mới => Hiển thị mô tả sau khi đã được thay thế
                    => Hiển thị số lần khóa cần tìm xuát hiện trong mô tả
                    + Không thì thông pháp phù hợp cho người dùng
            + Chức năng 5:
                + Thông báo cho người dùng và kết thúc chương trình
"""
import time 
width = 48
has_input = False 
while True:
    try:
        choose = int(input(
        f"+================================================+\n"
        f"|{"HỆ THỐNG QUẢN LÝ NỘI DUNG".center(width, " ")}|\n"
        f"+================================================+\n"
        f"|{"1. Nhập và phân tích thông tin video".ljust(width, " ")}|\n"
        f"|{"2. Chuẩn hóa tên tài khoản".ljust(width, " ")}|\n"
        f"|{"3. Kiểm tra tính hợp lệ của hashtag".ljust(width, " ")}|\n"
        f"|{"4. Tìm kiếm và thay thế từ khóa trong mô tả".ljust(width, " ")}|\n"
        f"|{"5. Thoát chương trình".ljust(width, " ")}|\n"
        f"+================================================+\n"
        f"{"> Mời bạn chọn chức năng: ".ljust(25, " ")}"    
        ))
    except:
        print("Dữ liệu không hợp lệ vui lòng nhập lại !")
        continue
    
    match choose:
        case 1:
            print()
            print("Nhập dữ liệu")
            while True:
                name_acccount = input("Vui lòng nhập tên tài khoản người đăng video: ")
                if(not name_acccount.strip()):
                    print("Lỗi ! Tên tài khoản người dùng không được để trống")
                    continue 
                
                break
            
            while True:
                video_title = input("Vui lòng nhập tiêu đề video: ")
                
                if(not video_title.strip()):
                    print("Tiêu đề video không được để trống !")
                    continue 
                break 
            
            while True:
                video_description = input("Vui lòng nhập mô tả của video: ")
                if(not video_description.strip()):
                    print("Mô tả video không được rỗng")
                    continue 
                break
            format_hash_tag = ""
            hash_tag_list = input("Vui lòng nhập danh sách hashtag, cách nhau bởi dấu phẩy (VD: #Demon): ")
            number_tag_list = hash_tag_list.split(",")
            for i in number_tag_list:
                format_hash_tag += f"{i.strip()}, " 
            number_of_letter = 0
            for i in video_description:
                if(i.isalpha()):
                    number_of_letter  += 1
            print()
            print(
                f"+================================================+\n"
                f"{"HỆ THỐNG ĐỊNH DẠNG".center(width, " ")} \n"
                f"+================================================+\n"
                f"{"Tên tài khoản sau khi loại bỏ khoảng trắng: ".ljust(width, " ")}{name_acccount.strip()} \n"
                f"{"Tiêu đề sau khi loại bỏ khoảng trắng, viết hoa chữ cái đầu mỗi từ: ".ljust(width, " ")} {video_title.strip().title()} \n"
                f"{"Mô tả sau khi loại bỏ khoảng trắng đầu và cuối: ".ljust(width, " ")} {video_description.strip()} \n"
                f"{"Độ dài mô tả video: ".ljust(width, " ")} {len(video_description)} \n"
                f"{"Số lượng từ trong mô tả video: ".ljust(width, " ")} {number_of_letter} \n"
                f"{"Danh sách hashtag: ".ljust(width, " ")} {format_hash_tag} \n"
                f"{"Số lượng hashtag: ".ljust(width, " ")} {len(hash_tag_list.split(","))} \n"
                f"{"Mô tẩ video được chuyển toàn bộ sang chữ thường: ".ljust(width, " ")} {video_description.strip().lower()} \n"
                f"{"Mô tẩ video được chuyển toàn bộ sang chữ in hoa: ".ljust(width, " ")} {video_description.strip().upper()} \n"
                
            )
            has_input = True
            print()
        case 2:
            if(not has_input):
                print("Bạn chưa nhập tên tài khoản")
            else:
                print()
                print(
                    f"Tên tài khoản ban đầu: {name_acccount} \n"
                    f"Tên tài khoản sau khi được chuẩn hóa: @{name_acccount.lower()} \n"
                    )
                print()
                
        case 3:
            if(not has_input):
                print("Bạn chưa nhập ở chức năng 1")
            else:
                print()
                print("=== THÊM MỘT HASHTAG ===")
                hash_input = input("Vui lòng nhập một hashtag (VD: #Demon): ")
                if(not hash_input.strip()):
                    print("Hastag không được rỗng")
                elif(not hash_input.startswith("#")):
                    print("Hashtag bắt đầu bằng ký tự #")
                elif(hash_input.isspace()):
                    print("Hashtag không được có khoảng trắng !")
                elif(len(hash_input) < 2):
                    print("Hashtag iets nhất cá 2 ký tự")
                elif(not hash_input[1:].replace("_", "").isalnum()):
                    print("Hashtag không hợp lệ")
                else:
                    print("Hashtag hợp lệ")
                    hash_tag_list += f", {hash_input}"
                print()
            print(hash_tag_list)
        case 4:
            if(not has_input):
                print("Bạn chưa nhập ở chức năng  1")
            else:
                print()
                print("=== HỆ THỐNG TÌM THEO TỪ KHÓA ===")
                key_word = input("Vui lòng nhập từ khóa cân tìm: ")
                if(video_description.count(key_word) == 0):
                    print(f"Không có từ khóa {key_word} ở trong mô tả video")
                else:
                    print()
                    print(f"Nội dung cũ: {video_description}")
                    print()
                    new_key_input = input("Vui lòng nhập từ khóa mới: ")
                    print(f"Số lần {key_word} xuất hiện trong mô tả video là: {video_description.count(key_word)}")
                    video_description = video_description.replace(key_word, new_key_input)
                    print(f"Đã thay thế {key_word} => {new_key_input}")
                    
                    print()
                    print(f"Nội dung mới: {video_description}")
                    print()
                print()
            
        case 5:
            message_end = "Cảm ơn vì đã sử dụng chương trình"
            for letter in message_end:
                print(letter, end = "", flush=True)
                time.sleep(0.06)
            break
        case _:
            print("Lựa chọn bạn không hợp lệ :> !")
            
    
    