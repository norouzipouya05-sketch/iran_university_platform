# راه دانشگاه | Iran University Path

سامانه معرفی دانشگاه‌های ایران برای متقاضیان بین‌المللی. این بسته یک نسخه توسعه‌یافته MVP است؛ برای بهره‌برداری تجاری، داده‌های واقعی، تست امنیت و تنظیمات استقرار باید با کارفرما نهایی شوند.

## امکانات موجود در این نسخه
- سایت واکنش‌گرا با رابط فارسی، عربی و انگلیسی
- دریافت فهرست دانشگاه‌ها از API و جست‌وجو/فیلتر بر اساس شهر، رشته و پذیرش باز
- جزئیات دانشگاه، تصاویر، شرایط پذیرش، شهریه، خوابگاه و مسیرهای ثبت‌شده
- پنل Django Admin برای مدیریت اطلاعات دانشگاه، آپلود لوگو و تصویر کاور و مدیریت درخواست‌ها
- ثبت درخواست مشاوره همراه با فایل‌های پیوست
- دستیار مبتنی بر بازیابی اطلاعات ثبت‌شده در دیتابیس (بدون ادعای مدل زبانی مولد)
- ربات تلگرام اولیه در پوشه telegram_bot
- اجرای هم‌زمان بک‌اند و فرانت‌اند در ویندوز با `start.ps1`

## پیش‌نیازها
- Python 3.11 یا جدیدتر
- Node.js نسخه LTS (ترجیحاً 20 یا جدیدتر)
- ویندوز 10/11 برای اسکریپت `start.ps1`
- برای اجرای محلی، SQLite به‌صورت پیش‌فرض استفاده می‌شود؛ PostgreSQL برای استقرار پیشنهاد می‌شود.

## اجرای سریع در Windows
1. پوشه پروژه را در VS Code باز کنید.
2. Node.js و Python را نصب کنید.
3. روی فایل `start.ps1` راست‌کلیک و Run with PowerShell کنید، یا در ترمینال ریشه پروژه اجرا کنید:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\start.ps1
```

دو پنجره PowerShell باز می‌شود: یکی برای Django و دیگری برای Vite.
- سایت: http://localhost:5173
- پنل ادمین: http://127.0.0.1:8000/admin/
- API: http://127.0.0.1:8000/api/

برای ساخت حساب مدیر، در پنجره بک‌اند یا یک ترمینال جدا:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
python manage.py createsuperuser
```

## افزودن محتوا
1. اسکریپت اجرا، کشورهای پایه، چند شهر و مقاطع تحصیلی عمومی را با دستور `bootstrap_reference_data` ایجاد می‌کند. رشته‌ها و معادل‌های تأییدشده را در Admin ثبت کنید.
2. وارد Universities شوید و نام‌ها، شهر، توضیحات، وب‌سایت، لوگو و تصویر کاور را ثبت کنید.
3. در همان فرم دانشگاه می‌توانید ردیف‌های پذیرش، خوابگاه و مسیر را نیز اضافه کنید.
4. اطلاعات دانشگاهی فقط پس از فعال بودن `is_active` در سایت نمایش داده می‌شود.
5. فایل‌های آپلودی در محیط توسعه در `backend/media/` ذخیره می‌شوند.

## اجرای دستی
Backend:
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations catalog
python manage.py migrate
python manage.py bootstrap_reference_data
python manage.py createsuperuser
python manage.py runserver
```
Frontend در ترمینال جدا:
```powershell
cd frontend
npm install
npm run dev
```

## متغیرهای محیطی
- `backend/.env.example` را به `backend/.env` کپی و مقادیر را تنظیم کنید.
- `frontend/.env.example` را به `frontend/.env` کپی کنید.
- هرگز `.env`، رمزها، توکن ربات یا کلید AI را در GitHub عمومی قرار ندهید.

## نکات قبل از تحویل تجاری
- داده‌های دانشگاه، شهریه، پذیرش، فاصله مرزی و پرواز باید از کارفرما/منبع معتبر دریافت و تأیید شوند؛ داده ساختگی در پروژه seed نشده است.
- دستیار فعلی جست‌وجوی محدود در دیتابیس است، نه LLM/RAG کامل. اتصال مدل زبانی نیازمند انتخاب ارائه‌دهنده، کلید API، سیاست حفظ داده و ارزیابی پاسخ است.
- نرخ ارز و پروازها در این نسخه داده‌های دستی پنل هستند؛ اتصال زنده نیازمند API معتبر و مجوز استفاده است.
- ربات تلگرام نمونه اولیه است و برای انتشار باید توکن و تست مکالمه/خطا/امنیت دریافت کند.
- فایل مدارک در حالت توسعه دریافت می‌شود؛ برای محیط واقعی باید سقف حجم، نوع فایل، اسکن بدافزار، دسترسی خصوصی، سیاست نگهداری و حذف امن اعمال شود.
- برای استقرار باید PostgreSQL، HTTPS، ذخیره‌سازی رسانه پایدار، پشتیبان‌گیری، logging، محدودیت درخواست، تنظیمات مجاز CORS/hosts و حساب‌های مالکیت کارفرما آماده شوند.
- پیش از تحویل نهایی، تست پذیرش کارفرما و تست امنیتی مستقل انجام شود.

## اجرای کامل پروژه با Docker در Windows

### پیش‌نیاز
- Docker Desktop را نصب کنید و باز نگه دارید.
- در PowerShell دستور `docker compose version` باید نسخه Compose را نمایش دهد.

### اجرا
از پوشه اصلی پروژه (همان پوشه‌ای که `docker-compose.yml` در آن است) اجرا کنید:

```powershell
docker compose up --build
```

برای اجرای پس‌زمینه:

```powershell
docker compose up --build -d
```

این Compose سه سرویس را اجرا می‌کند: PostgreSQL، Django و React/Vite. سرویس Django پس از آماده‌شدن دیتابیس، migrationها و داده‌های پایه را اعمال می‌کند. فایل‌های آپلودی و دیتابیس در volumeهای Docker نگهداری می‌شوند.

### آدرس‌ها
- سایت: http://localhost:5173
- پنل ادمین: http://localhost:8000/admin/
- API: http://localhost:8000/api/

### ساخت حساب مدیر
در یک PowerShell جدید و در پوشه اصلی پروژه:

```powershell
docker compose exec backend python manage.py createsuperuser
```

### مشاهده وضعیت و گزارش‌ها

```powershell
docker compose ps
docker compose logs -f backend
docker compose logs -f frontend
```

### توقف و اجرای مجدد

```powershell
docker compose down
docker compose up -d
```

`docker compose down` کانتینرها را متوقف و حذف می‌کند اما volumeهای دیتابیس و تصاویر را نگه می‌دارد. دستور `docker compose down -v` volumeها و در نتیجه اطلاعات ذخیره‌شده را نیز حذف می‌کند؛ مگر اینکه عمداً قصد پاک‌کردن کامل داده‌ها را دارید، آن را اجرا نکنید.

> این Compose برای توسعه و نمایش MVP است. پیش از استقرار عمومی باید رمزها و SECRET_KEY عوض شوند، DEBUG خاموش شود، دامنه و HTTPS و سیاست‌های امنیتی و پشتیبان‌گیری تنظیم شوند. پسورد فعلی دیتابیس فقط برای اجرای محلی است.
