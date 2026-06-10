# PHẦN 1:
# Câu 1:
# Khi xử lý tuyển thủ ShowMaker:
# ("ShowMaker", "15", "0", "10")
# Giá trị deaths = 0, nên chương trình thực hiện:
# (15 + 10) / 0
# Python không cho phép chia cho 0 nên phát sinh lỗi:
# ZeroDivisionError: division by zero
# Vì không có try...except, chương trình bị dừng ngay lập tức.

# Câu 2:
# Dữ liệu của Chovy:
# ("Chovy", "12", "ba", "5")
# Khi thực hiện:
# int("ba")
# Python không thể chuyển chuỗi "ba" thành số nguyên nên phát sinh:
# ValueError
# Do dữ liệu API không đúng định dạng số.

# Câu 3: Đổi tên biến theo Clean Code
# Tên cũ	Tên mới
# ds	    player_stats
# x   	player
# n   	player_name
# k   	kills
# d   	deaths
# a   	assists

# Tên mới giúp code dễ đọc và dễ hiểu hơn.

# Câu 4:
# Tuân thủ nguyên tắc DRY (không lặp lại code).
# Dễ bảo trì khi thay đổi công thức.
# Dễ kiểm thử.
# Có thể tái sử dụng ở nhiều nơi trong chương trình.
# PHẦN 2:

player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]


def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths


def display_kda_ranking(players):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in players:
        player_name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)

            print(
                f"Tuyển thủ {player_name} có chỉ số KDA là: {kda}"
            )

        except ZeroDivisionError:
            print(
                f"{player_name}: KDA Hoàn hảo (Perfect Game)!"
            )
            continue

        except ValueError:
            print(
                f"{player_name}: Lỗi dữ liệu không hợp lệ!"
            )
            continue


display_kda_ranking(player_stats)