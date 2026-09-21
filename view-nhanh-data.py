import sqlite3
import os

# Tạo đường dẫn đến file .db
db_path = os.path.join('khachhang.db')  # 'ten_file.db' là tên file thật của bạn

# Kết nối đến file database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Lấy danh sách các bảng
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

# Hiển thị cấu trúc bảng
for table_name in tables:
    print(f"\nCấu trúc bảng: {table_name[0]}")
    cursor.execute(f"PRAGMA table_info({table_name[0]});")
    columns = cursor.fetchall()
    for col in columns:
        print(f"  - Tên: {col[1]}, Kiểu dữ liệu: {col[2]}")





