# Phòng Tranh Biện Nhiều AI

Ứng dụng Python 3.10+ và Streamlit. Ba vai tranh luận lần lượt, một Trọng Tài tổng kết. Đây là các vai mô phỏng, không phải hội đồng chuyên gia; câu trả lời do model tạo chưa được kiểm chứng.

## Chạy trên Windows

Giải nén ZIP, mở PowerShell trong thư mục có app.py rồi chạy:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

Nếu đã kích hoạt môi trường Python, dùng `streamlit run app.py --server.address 127.0.0.1`. Mở địa chỉ mà Streamlit hiển thị, thường là `http://localhost:8501`.

### OpenRouter

- Giữ Base URL `https://openrouter.ai/api/v1`. Nhập khóa trong ô **API Key** dạng password, hoặc đặt biến môi trường `OPENROUTER_API_KEY` **trước** khi mở Streamlit. Không thêm khóa vào mã nguồn hoặc gửi trong chat.
- Cả bốn vai mặc định dùng **[openrouter/free](https://openrouter.ai/openrouter/free)**. Có thể đổi từng vai sang ID model có đuôi **:free**. Bản này chặn ID khác khi dùng OpenRouter và không tự chuyển sang model trả phí. Vẫn cần API Key; nếu gặp giới hạn lượt (429), chờ rồi thử lại. Model thực tế được hiển thị dưới từng lượt; router có thể chọn model khác nhau.
- OpenRouter nhận chủ đề và toàn bộ lịch sử để tạo lượt trả lời. Không dùng dữ liệu công ty hay thông tin nhạy cảm khi chưa được phép.

### Ollama local

- Cài và mở Ollama **trên cùng máy chạy Streamlit**. Ví dụ tải model bằng `ollama pull qwen2.5:7b` nếu máy đủ tài nguyên.
- Đổi Base URL thành `http://localhost:11434/v1` và chọn tên model đúng với `ollama list` cho từng vai.
- Không cần khóa OpenRouter. Ứng dụng dùng giá trị giữ chỗ `ollama` cho SDK và không gửi khóa OpenRouter tới Ollama.
- Ứng dụng chỉ chấp nhận địa chỉ OpenRouter chính thức và loopback của Ollama ở cổng mặc định 11434. Hai kết nối không tự theo chuyển hướng hoặc proxy khai báo bằng biến môi trường. Giữ ứng dụng ở localhost, không mở cổng công khai với API Key mặc định của máy chủ.

## Dùng phòng

1. Nhập chủ đề ở thanh bên. Chủ đề được khóa khi bắt đầu lưu trao đổi để biên bản không lẫn chủ đề. Đổi chủ đề bằng **Làm mới phòng chat**.
2. Bấm **Chạy Vòng N** để ba vai lần lượt phát biểu, mỗi lượt không quá 150 từ. Nếu API gián đoạn, bấm tiếp tục để chạy từ vai đang dừng.
3. Nhập ý kiến không kèm @ để ba AI ưu tiên trả lời ở vòng tiếp theo. Nếu muốn một người trả lời ngay, ví dụ `@Người Phản Biện` hoặc `@Trọng Tài`. Nếu nhắc nhiều người, chỉ người được nhắc hợp lệ đầu tiên trả lời.
4. **Trọng Tài tổng kết** và **Tải biên bản (.md)** không thay đổi số vòng. Lịch sử chỉ được lưu trong phiên Streamlit, không lưu vào cơ sở dữ liệu. Tải biên bản trước khi làm mới hoặc đóng phiên.

## Kiểm thử

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

14 kiểm thử tự động chạy bằng API giả lập, gồm 9 kiểm thử qua giao diện Streamlit AppTest. Không cần và không sử dụng khóa thật. Chưa gọi live OpenRouter hay Ollama.
