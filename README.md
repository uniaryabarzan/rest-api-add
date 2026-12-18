# Phase 1: Addition API (Architecture Lab)

این مخزن، گام اول آموزش معماری نرم‌افزار است: جداسازی منطق محاسبه (`domain`) از لایه ارتباطی HTTP (`api`).

## ساختار پروژه
- `src/domain/calculator.py`: تابع خالص جمع دو عدد
- `src/api/schemas.py`: مدل‌های ورودی و خروجی (قرارداد API)
- `src/api/main.py`: نقطه ورود FastAPI (`POST /add`)

## راه‌اندازی محیط مجازی و نصب وابستگی‌ها
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt

## نحوه اجرا
uvicorn src.api.main:app --reload --port 8000

## مستندات نقاط پایانی (API Endpoints)
- `GET /health`: بررسی سلامت سرویس (نمونه درخواست و پاسخ)
- `POST /add`: جمع دو عدد (نمونه ورودی JSON و خروجی)