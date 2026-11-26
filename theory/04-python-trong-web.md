# 4. Hàm Python của mình gắn vào đâu?

Hãy lấy project **"Bạn cao bao nhiêu"** làm ví dụ.

## Phần của bạn: một hàm Python thuần

```python
# ban_cao_bao_nhieu.py
CHIEU_CAO = {"meo": 0.25, "voi": 3.0}

def so_sanh(chieu_cao_m, vat_the):
    return round(chieu_cao_m / CHIEU_CAO[vat_the], 1)
```

Hàm này **không có `input()` hay `print()`**. Nó nhận tham số và trả về kết quả.

## Phần "đường ống" (có thể nhờ AI viết): 5 dòng FastAPI

```python
# main.py
from fastapi import FastAPI
from ban_cao_bao_nhieu import so_sanh

app = FastAPI()

@app.get("/api/so-sanh")
def api_so_sanh(chieu_cao_m: float, vat_the: str):
    return {"ket_qua": so_sanh(chieu_cao_m, vat_the)}
```

Nghĩa là: khi có request `GET /api/so-sanh`, hãy gọi hàm `so_sanh` rồi trả kết quả dạng JSON.

## Phần giao diện (cũng có thể nhờ AI): HTML + CSS + JS

Là trang ở file `03-html-css-js.md`.

## Ghép lại

```
Người chơi gõ 1.5 và bấm nút
      │
      ▼  JavaScript gửi: GET /api/so-sanh?chieu_cao_m=1.5&vat_the=meo
      ▼
Server (FastAPI) gọi so_sanh(1.5, "meo")  ← HÀM CỦA BẠN
      │
      ▼  trả về: {"ket_qua": 6.0}
      ▼
JavaScript ghi "Bạn bằng 6.0 con mèo" lên trang
```

## Vì sao phải tách hàm ra khỏi `input()` và `print()`?

Vì trên server **không có ai ngồi gõ bàn phím** để trả lời `input()`. Server chỉ nhận dữ liệu qua request. Hàm nhận tham số và `return` kết quả thì chạy được ở cả hai nơi: terminal và web. Đây chính là lý do trong quy ước chung ta yêu cầu tách hàm tính toán.

## Tự chạy thử trên máy

1. Cài thư viện: `pip install fastapi uvicorn`
2. Chạy server: `uvicorn main:app --reload`
3. Mở trình duyệt, vào `http://127.0.0.1:8000/api/so-sanh?chieu_cao_m=1.5&vat_the=meo`
4. Bạn sẽ thấy `{"ket_qua":6.0}`.
5. FastAPI còn tự tạo trang thử API tại `http://127.0.0.1:8000/docs`.

## Tự kiểm tra

1. Vì sao hàm cho web không nên dùng `input()`?
2. Đoạn `@app.get("/api/so-sanh")` làm gì?
3. Nếu hàm `so_sanh` bị lỗi, mã status mà người chơi nhận được thường là mã nào?