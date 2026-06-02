playlist = []

def main():
    while True:
        print("\n===== QUẢN LÝ DANH SÁCH PHÁT NHẠC =====")
        print("1. Thêm bài hát vào danh sách phát")
        print("2. Xem danh sách phát")
        print("3. Xóa bài hát khỏi danh sách")
        print("4. Sắp xếp và Trích xuất danh sách")
        print("5. Thoát chương trình")
        print("=======================================")
        
        choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
        
        match choice:
            case "1":
                song_name = input("Nhập tên bài hát: ").strip()
                if not song_name:
                    print("Loi: Tên bài hát không được để trống.")
                    continue
                
                print("\n--- CHỌN CÁCH THÊM ---")
                print("1. Thêm vào cuối danh sách")
                print("2. Chèn vào một vị trí cụ thể")
                sub_choice = input("Lựa chọn của bạn: ").strip()
                
                match sub_choice:
                    case "1":
                        playlist.append(song_name)
                        print(f"Thành công: Đã thêm bài hát '{song_name}' vào cuối danh sách.")
                        print(f"Số lượng bài hát hiện tại: {len(playlist)}")
                    case "2":
                        pos_input = input(f"Nhập số thứ tự muốn chèn (1 đến {len(playlist) + 1}): ").strip()
                        
                        # Kiểm tra đầu vào có phải là số nguyên dương hay không
                        if pos_input.isdigit():
                            position = int(pos_input)
                            if 1 <= position <= len(playlist) + 1:
                                playlist.insert(position - 1, song_name)
                                print(f"Thành công: Đã chèn bài hát '{song_name}' vào vị trí {position}.")
                                print(f"Số lượng bài hát hiện tại: {len(playlist)}")
                            else:
                                print("Loi: Vị trí không nằm trong phạm vi hợp lệ.")
                        else:
                            print("Loi: Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                    case _:
                        print("Loi: Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                        
            case "2" | "3" | "4":
                if len(playlist) == 0:
                    print("Danh sách phát hiện đang trống!")
                    continue
                
                match choice:
                    case "2":
                        print("\n=== DANH SÁCH PHÁT HIỆN TẠI ===")
                        for index, song in enumerate(playlist, start=1):
                            print(f"{index}. {song}")
                        print("===============================")
                        
                    case "3":
                        print("\n--- CHỌN CÁCH XÓA ---")
                        print("1. Xóa theo tên bài hát")
                        print("2. Xóa theo số thứ tự (vị trí)")
                        sub_choice = input("Lựa chọn của bạn: ").strip()
                        
                        match sub_choice:
                            case "1":
                                target_song = input("Nhập tên bài hát muốn xóa: ").strip()
                                if target_song in playlist:
                                    playlist.remove(target_song)
                                    print(f"Đã xóa bài hát '{target_song}' khỏi danh sách.")
                                else:
                                    print("Không tìm thấy bài hát trong danh sách phát.")
                            case "2":
                                pos_input = input(f"Nhập số thứ tự bài muốn xóa (1 đến {len(playlist)}): ").strip()
                                
                                # Kiểm tra đầu vào có phải là số nguyên dương hay không
                                if pos_input.isdigit():
                                    position = int(pos_input)
                                    if 1 <= position <= len(playlist):
                                        removed_song = playlist.pop(position - 1)
                                        print(f"Đã xóa bài hát '{removed_song}' khỏi danh sách.")
                                    else:
                                        print("Loi: Vị trí không nằm trong phạm vi hợp lệ.")
                                else:
                                    print("Loi: Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                            case _:
                                print("Loi: Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                                
                    case "4":
                        print("\n--- SẮP XẾP & TRÍCH XUẤT ---")
                        print("1. Sắp xếp danh sách theo bảng chữ cái (A-Z)")
                        print("2. Nghe thử 3 bài hát đầu tiên")
                        sub_choice = input("Lựa chọn của bạn: ").strip()
                        
                        match sub_choice:
                            case "1":
                                playlist.sort()
                                print("Đã sắp xếp danh sách phát theo thứ tự bảng chữ cái (A-Z).")
                            case "2":
                                print("\n--- 3 BÀI HÁT NGHE THỬ ---")
                                sample_songs = playlist[:3]
                                for index, song in enumerate(sample_songs, start=1):
                                    print(f"{index}. {song}")
                            case _:
                                print("Loi: Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                                
            case "5":
                print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
                break
                
            case _:
                print("Loi: Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

if __name__ == "__main__":
    main()