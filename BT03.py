import logging

# CẤU HÌNH LOGGING
logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    handlers=[
        logging.FileHandler("tournament_app.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


# DỮ LIỆU MẪU
matches = [
    {
        "match_id": "M01",
        "team_a":   "T1",
        "team_b":   "GenG",
        "score_a":  2,
        "score_b":  1,
        "status":   "Completed"
    },
    {
        "match_id": "M02",
        "team_a":   "JDG",
        "team_b":   "BLG",
        "score_a":  0,
        "score_b":  0,
        "status":   "Pending"
    }
]

# CHỨC NĂNG 1: Hiển thị lịch thi đấu & Kết quả
def display_matches(match_list):
    """
    Hiển thị toàn bộ lịch thi đấu và kết quả.

    Args:
        match_list (list): Danh sách các dict trận đấu.
    """
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10}| {'Đội A':<16}| {'Đội B':<16}| {'Tỷ số':<9}| {'Trạng thái'}")
    print("-" * 70)

    for match in match_list:
        try:
            score = f"{match['score_a']}-{match['score_b']}"
            print(
                f"{match['match_id']:<10}| "
                f"{match['team_a']:<16}| "
                f"{match['team_b']:<16}| "
                f"{score:<9}| "
                f"{match['status']}"
            )
        except KeyError as e:
            logger.error(f"Dữ liệu trận đấu bị thiếu key: {e}")

    logger.info("User viewed the match list.")

# CHỨC NĂNG 2: Thêm trận đấu mới
def add_match(match_list):
    """
    Thêm một trận đấu mới vào danh sách.

    Args:
        match_list (list): Danh sách các dict trận đấu.
    """
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logger.warning("User tried to add a match with empty match ID.")
        return

    # Kiểm tra trùng mã
    existing_ids = [m["match_id"] for m in match_list]
    if match_id in existing_ids:
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        logger.warning(f"Match ID {match_id} already exists.")
        return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logger.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a":   team_a,
        "team_b":   team_b,
        "score_a":  0,
        "score_b":  0,
        "status":   "Pending"
    }

    match_list.append(new_match)
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logger.info(f"Match {match_id} added successfully")

# CHỨC NĂNG 3: Cập nhật tỷ số trận đấu
def input_score(team_name):
    """
    Nhập điểm số hợp lệ (số nguyên >= 0) cho một đội.

    Args:
        team_name (str): Tên đội để hiển thị trong prompt.

    Returns:
        int: Điểm số hợp lệ.
    """
    while True:
        raw = input(f"Nhập điểm {team_name}: ").strip()
        try:
            score = int(raw)
            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logger.error(f"Negative score input detected: {score}")
                continue
            return score
        except ValueError as e:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logger.error(f"Invalid score input. Error: {e}")


def update_score(match_list):
    """
    Cập nhật tỷ số và trạng thái cho một trận đấu.

    Args:
        match_list (list): Danh sách các dict trận đấu.
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()

    # Tìm trận đấu
    target_match = None
    for match in match_list:
        if match["match_id"] == match_id:
            target_match = match
            break

    if target_match is None:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logger.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")

    score_a = input_score("Đội A")
    score_b = input_score("Đội B")

    # Xử lý trường hợp tỷ số 0-0
    new_status = "Completed"
    if score_a == 0 and score_b == 0:
        confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        if confirm != "y":
            new_status = target_match["status"]   # Giữ nguyên trạng thái cũ

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"]  = new_status

    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logger.info(f"Match {match_id} score updated successfully")

# CHỨC NĂNG 4: Báo cáo thống kê
def determine_winner(match):
    """
    Xác định đội thắng của một trận đấu.

    Args:
        match (dict): Dictionary chứa thông tin trận đấu.

    Returns:
        str: Tên đội thắng, "Draw" nếu hòa, "Not Started" nếu chưa đấu.
    """
    if match["status"] == "Pending":
        return "Not Started"

    try:
        score_a = match["score_a"]
        score_b = match["score_b"]
    except KeyError as e:
        logger.error(f"Thiếu key điểm số trong dữ liệu trận đấu: {e}")
        return "Lỗi dữ liệu"

    if score_a > score_b:
        return match["team_a"]
    elif score_b > score_a:
        return match["team_b"]
    else:
        return "Draw"


def generate_report(match_list):
    """
    Tạo báo cáo thống kê các trận đấu đã hoàn thành.

    Args:
        match_list (list): Danh sách các dict trận đấu.
    """
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed_matches = [m for m in match_list if m["status"] == "Completed"]

    if not completed_matches:
        print("Chưa có trận đấu nào hoàn thành.")
        print("Tổng số trận đã hoàn thành: 0")
        logger.info("User generated tournament report.")
        return

    for match in completed_matches:
        winner = determine_winner(match)
        print(
            f"{match['match_id']}: {match['team_a']} "
            f"{match['score_a']}-{match['score_b']} "
            f"{match['team_b']} | Kết quả: {winner}"
        )

    print(f"\nTổng số trận đã hoàn thành: {len(completed_matches)}")
    logger.info("User generated tournament report.")


def main():
    """Vòng lặp chính của chương trình."""
    logger.info("Hệ thống Rikkei Esports khởi động.")

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("=" * 50)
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
                print("Cảm ơn đã sử dụng hệ thống. Tạm biệt!")
                logger.info("Hệ thống đóng. User đã thoát chương trình.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")
                logger.warning("Invalid menu choice selected.")


# KHỞI CHẠY
if __name__ == "__main__":
    main()