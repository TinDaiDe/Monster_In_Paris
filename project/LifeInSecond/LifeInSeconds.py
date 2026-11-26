from datetime import datetime, date
from typing import Dict, Any

def calculate_life_stats(birth_date: date) -> Dict[str, Any]:
    """
    Tính toán toàn bộ các thống kê cuộc đời dựa trên ngày sinh.
    Chuẩn hóa toàn bộ thời gian thành giây.
    """
    now = datetime.now()
    birth_datetime = datetime.combine(birth_date, datetime.min.time())
    
    diff = now - birth_datetime
    total_seconds = int(diff.total_seconds())
    
    if total_seconds < 0:
        raise ValueError("Ngày sinh không thể nằm ở tương lai!")

    # TODO 1: Thay các none bằng các phép tính toán.
    total_minutes = total_seconds / 60
    total_hours = total_minutes / 60
    total_days = total_hours / 24
    total_years = total_days // 365
    # 1. Nhịp tim: trung bình ~72 - 80 nhịp/phút (~1.25 nhịp/giây)
    heartbeats = int(total_seconds * 1.25)
    
    # 2. Chớp mắt: trung bình ~17 lần/phút (~0.283 lần/giây, không tính lúc ngủ)
    # Giả định ngủ 8 tiếng (chớp mắt trong 16 tiếng thức mỗi ngày = 2/3 thời gian)
    waking_seconds = total_hours*2/3 *3600
    blinks = float(waking_seconds*0.283) #biến phụ thuộc - biến độc lập -> AI, xác suất thông kê,...
    
    # 3. Hít thở: trung bình ~14 lần/phút
    breaths = total_minutes*14
    
    # 4. Thời gian ngủ: trung bình 1/3 cuộc đời (~8 tiếng/ngày)
    sleep_days = total_hours/(3*24) #(total_days - waking_seconds) * 3600 / 24. total_days/3
    
    # 5. Số bữa cơm: trung bình 3 bữa/ngày
    meals = total_days * 3
    
    # 6. Lượng nước uống: trung bình ~2 lít/ngày
    water_liters = total_days * 2
    
    # 7. Số bước chân: trung bình ~5,000 bước/ngày
    steps = total_days*5000
    
    # 8. Số giấc mơ: trung bình 4 giấc mơ mỗi đêm
    dreams = total_days*4

    return {
        "birth_date": birth_date.strftime("%Y-%m-%d"),
        "total_seconds": total_seconds,
        "total_days": total_days,
        "total_years": round(total_years, 2),
        "stats": [
            {
                "id": "heartbeats",
                "label": "Nhịp tim đã đập",
                "value": heartbeats,
                "unit": "nhịp",
                "desc": "Trung bình 75 nhịp mỗi phút"
            },
            {
                "id": "blinks",
                "label": "Bạn đã chớp mắt",
                "value": blinks,
                "unit": "lần",
                "desc": "Khoảng 17 lần mỗi phút khi thức"
            },
            {
                "id": "breaths",
                "label": "Số lần hít thở",
                "value": breaths,
                "unit": "lần",
                "desc": "Trung bình 14 nhịp thở/phút"
            },
            {
                "id": "sleep_days",
                "label": "Thời gian đã dành để ngủ",
                "value": sleep_days,
                "unit": "ngày",
                "desc": "Chiếm gần 1/3 cuộc đời của bạn"
            },
            {
                "id": "meals",
                "label": "Bữa cơm đã ăn",
                "value": meals,
                "unit": "bữa",
                "desc": "Ước tính 3 bữa ngon miệng mỗi ngày"
            },
            {
                "id": "water",
                "label": "Nước đã uống",
                "value": water_liters,
                "unit": "lít",
                "desc": "Đủ để làm đầy vài bể bơi mini"
            },
            {
                "id": "steps",
                "label": "Bước chân đã đi",
                "value": steps,
                "unit": "bước",
                "desc": "Tương đương hàng ngàn cây số"
            },
            {
                "id": "dreams",
                "label": "Giấc mơ đã trải qua",
                "value": dreams,
                "unit": "giấc mơ",
                "desc": "Dù phần lớn ta đều quên sạch khi thức dậy"
            }
        ]
    }