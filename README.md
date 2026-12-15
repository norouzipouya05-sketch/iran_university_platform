# Iran University Platform — MVP

سامانه معرفی دانشگاه‌های ایران به دانشجویان بین‌المللی (فاز اول: عراق)

## اجزای پروژه
- `backend/`: Django + DRF + PostgreSQL-ready API + Django Admin
- `frontend/`: React + TypeScript + Vite + Tailwind-ready responsive UI
- `telegram_bot/`: ربات تلگرام مبتنی بر python-telegram-bot
- `docker-compose.yml`: اجرای PostgreSQL و سرویس‌های پروژه

## پیش‌نیاز
- Python 3.11+
- Node.js 20+
- PostgreSQL 15+ (یا Docker)
- توکن ربات تلگرام برای اجرای ربات
- کلید ارائه‌دهنده مدل زبانی برای فعال‌سازی AI

## اجرای بک‌اند
```bash
cd backend
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# در صورت استفاده از PostgreSQL ابتدا مقادیر DB_* را در .env تنظیم کنید.
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
پنل مدیریت: `http://127.0.0.1:8000/admin/`
API: `http://127.0.0.1:8000/api/`

## اجرای فرانت‌اند
```bash
cd frontend
npm install
npm run dev
```
فرانت‌اند در `http://localhost:5173` اجرا می‌شود.

## اجرای ربات
```bash
cd telegram_bot
pip install -r requirements.txt
# متغیرهای BOT_TOKEN و API_BASE_URL را تنظیم کنید.
python bot.py
```

## نکات مهم
- داده‌های دانشگاه‌ها و پذیرش‌ها نمونه هستند و باید با اطلاعات تأییدشده کارفرما جایگزین شوند.
- معادل‌های رشته‌ها باید از فهرست تأییدشده کارفرما وارد شوند؛ سیستم در این MVP جدول مستقل برای آن دارد.
- نرخ ارز، پروازها و مسیرها در این نسخه از پنل مدیریت قابل ثبت‌اند؛ اتصال به سرویس‌های زنده نیازمند انتخاب تأمین‌کننده داده و کلید API است.
- قابلیت AI به‌صورت نقطه اتصال آماده شده است؛ برای پاسخ معتبر باید داده‌های تأییدشده و کلید مدل زبانی پیکربندی شوند.
- دریافت و مشاهده مدارک در پنل ادمین با مدل درخواست و فایل پیاده‌سازی شده است. در محیط عملیاتی باید محدودیت حجم، نوع فایل، اسکن بدافزار، سیاست نگهداری و کنترل دسترسی تکمیل شود.
