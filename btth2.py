total_revenue = 0
high_revenue_days = 0
num_days = 7

for day in range(1, num_days + 1):
    # Nhập doanh thu từng ngày (ép kiểu số nguyên)
    daily_revenue = int(input(f"Nhập doanh thu Ngày {day}: "))
    
    # Chức năng 2: Cộng dồn vào tổng doanh thu cả tuần
    total_revenue += daily_revenue
    
    # Chức năng 3: Kiểm tra điều kiện đạt mục tiêu (>= 5,000,000 VND)
    if daily_revenue >= 5000000:
        high_revenue_days += 1

# Tính doanh thu trung bình mỗi ngày trong tuần
average_revenue = int(total_revenue / num_days)

# In kết quả báo cáo ra màn hình Console theo đúng mẫu giao diện
print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total_revenue} VND")
print(f"Doanh thu trung bình mỗi ngày: {average_revenue} VND")
print(f"Số ngày đạt thu mục tiêu (>= 5,000,000 VND): {high_revenue_days} ngày")