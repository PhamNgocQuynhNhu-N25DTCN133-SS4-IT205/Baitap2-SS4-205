total_money = 0
target_day = 0

for revenue in range (1,8):
    enter_revenue = int(input(f'Nhập doanh thu Ngày {revenue}:'))
    total_money = total_money + enter_revenue
    if enter_revenue >= 5000000:
        target_day = target_day + 1

average = total_money // 7

print('--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---')
print(f'Tổng doanh thu cả tuần: {total_money} VND')
print(f'Doanh thu trung bình mỗi ngày: {average} VND')
print(f'Số ngày đạt doanh thu mục tiêu (>= 5000000 VND): {target_day} ngày')

