# Ứng dụng Dijkstra - Tìm Đường Đi Ngắn Nhất

## Giới thiệu
Ứng dụng web tương tác tìm đường đi ngắn nhất trong đồ thị có trọng số sử dụng thuật toán Dijkstra.

## Tính năng
- ✅ Nhập đồ thị dưới dạng danh sách cạnh
- ✅ Tìm đường đi ngắn nhất giữa hai đỉnh
- ✅ Visualization đồ thị với highlighting
- ✅ Hiển thị từng bước thực thi thuật toán
- ✅ Code highlighting cho pseudocode
- ✅ Giao diện responsive màu đen đỏ

## Cài đặt

### 1. Tạo thư mục dự án
mkdir dijkstra_project
cd dijkstra_project
mkdir templates

### 2. Copy các file vào đúng vị trí
- `app.py` vào thư mục gốc
- `index.html` vào thư mục `templates/`
- `requirements.txt` vào thư mục gốc

### 3. Cài đặt dependencies

pip install -r requirements.txt


### 4. Chạy ứng dụng

python app.py


Truy cập: http://127.0.0.1:5000

## Sử dụng

1. **Nhập dữ liệu**: Nhập danh sách cạnh theo format `A B 4`
2. **Chọn điểm**: Nhập điểm bắt đầu và kết thúc
3. **Tìm đường**: Click "Tìm đường" để xem kết quả
4. **Vẽ đồ thị**: Click "Vẽ đồ thị" để chỉ xem visualization
5. **Xóa**: Click "Xóa dữ liệu" để reset

## Công nghệ
- Backend: Flask (Python)
- Frontend: Bootstrap 5, HTML5, CSS3
- Visualization: NetworkX, Matplotlib

## Tác giả
Bài tập lớn môn Cấu trúc dữ liệu và Giải thuật
