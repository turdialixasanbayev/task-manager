# Task Manager API

Task Manager API — foydalanuvchilarga o‘z vazifalarini (task) yaratish, boshqarish, kuzatish va tartiblash imkonini beruvchi RESTful backend API.

Loyiha **FastAPI**, **SQLAlchemy 2.0** va **SQLite** yordamida ishlab chiqilgan. Autentifikatsiya JWT Bearer Token asosida amalga oshiriladi.

## Xususiyatlar

- Foydalanuvchini ro‘yxatdan o‘tkazish va tizimga kirish.
- JWT orqali autentifikatsiya va avtorizatsiya.
- Parollarni xavfsiz hash ko‘rinishida saqlash.
- Foydalanuvchi profilini ko‘rish va yangilash.
- Task yaratish, ko‘rish, yangilash va o‘chirish (CRUD).
- Task holatini boshqarish.
- Status bo‘yicha filtrlash.
- Pagination (`limit`, `offset`).
- Foydalanuvchilar ma’lumotlarini bir-biridan izolyatsiya qilish.
- Alembic yordamida ma’lumotlar bazasini migratsiya qilish.
- Asinxron database operatsiyalari.

## Texnologiyalar

| Texnologiya | Vazifasi |
|---|---|
| Python | Asosiy dasturlash tili |
| FastAPI | REST API framework |
| SQLAlchemy 2.0 | ORM |
| SQLite | Ma’lumotlar bazasi |
| aiosqlite | Asinxron SQLite driver |
| Pydantic v2 | Ma’lumotlarni validatsiya qilish |
| PyJWT | JWT tokenlar |
| pwdlib | Parollarni hash qilish |
| Alembic | Database migrations |
| Uvicorn | ASGI server |

## Loyihani o‘rnatish

### 1. Repository'ni klonlash

```bash
git clone https://github.com/turdialixasanbayev/task-manager.git
cd task-manager
```

### 2. Virtual muhit yaratish

```bash
python3 -m venv venv
```

Virtual muhitni faollashtirish:

```bash
source venv/bin/activate
```

### 3. Kutubxonalarni o‘rnatish

```bash
pip install --upgrade pip && pip install -r requirements.txt
```

### 4. Environment variables

Loyiha ildizida `.env` fayl yarating:

```env
APP_NAME=your_app_name
APP_DESCRIPTION=your_app_description
APP_VERSION=1.0.0
APP_DEBUG=True
APP_SUMMARY=your_app_summary

API_VERSION=v1

DATABASE_URL=sqlite+aiosqlite:///your_db_full_path

JWT_SECRET_KEY=your_jwt_secret_key
JWT_ALGORITHM=your_jwt_algorithm

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Muhim:** `JWT_SECRET_KEY` uchun kuchli va maxfiy kalit ishlating. `.env` faylini Git repository'ga yuklamang.

### 5. Database migratsiyasi

Ma’lumotlar bazasini yaratish va migratsiyalarni qo‘llash:

```bash
alembic upgrade head
```

### 6. Loyihani ishga tushirish

Development rejimida:

```bash
fastapi dev
```

API odatda quyidagi manzilda ishga tushadi:

```text
http://127.0.0.1:8000
```

## API hujjatlari

FastAPI tomonidan avtomatik yaratiladigan Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

## API Endpoints

Barcha endpointlar quyidagi asosiy prefix orqali ishlaydi:

```text
/api/v1
```

### Authentication

| Method | Endpoint | Tavsif |
|---|---|---|
| POST | `/auth/register` | Ro‘yxatdan o‘tish |
| POST | `/auth/login` | Tizimga kirish |

### Users

| Method | Endpoint | Tavsif |
|---|---|---|
| GET | `/users/me` | Joriy foydalanuvchi ma’lumotlari |
| PATCH | `/users/me/profile` | Profilni yangilash |

### Tasks

| Method | Endpoint | Tavsif |
|---|---|---|
| POST | `/tasks` | Yangi task yaratish |
| GET | `/tasks` | Tasklar ro‘yxatini olish |
| GET | `/tasks/{task_id}` | Bitta taskni olish |
| PATCH | `/tasks/{task_id}` | Taskni yangilash |
| DELETE | `/tasks/{task_id}` | Taskni o‘chirish |

## Autentifikatsiya

Himoyalangan endpointlardan foydalanish uchun HTTP so‘roviga Bearer Token yuborish kerak.

```http
Authorization: Bearer <access_token>
```

Login muvaffaqiyatli bajarilganda API access token qaytaradi:

```json
{
  "access_token": "your-access-token",
  "token_type": "bearer"
}
```

Token amal qilish muddati `ACCESS_TOKEN_EXPIRE_MINUTES` orqali belgilanadi.

## Task holatlari

Har bir task quyidagi holatlardan biriga ega:

| Status | Tavsif |
|---|---|
| `todo` | Bajarilishi kerak |
| `in_progress` | Jarayonda |
| `done` | Bajarilgan |

Yangi task avtomatik ravishda `todo` holatida yaratiladi.

## Pagination va filtering

Tasklar ro‘yxatini olishda quyidagi query parametrlaridan foydalanish mumkin:

| Parametr | Standart qiymat | Cheklov |
|---|---:|---|
| `status` | `null` | `todo`, `in_progress`, `done` |
| `limit` | `20` | 1–100 |
| `offset` | `0` | 0 yoki undan katta |

Misol:

```http
GET /api/v1/tasks?status=todo&limit=10&offset=0
```

Javob formati:

```json
{
  "items": [],
  "total": 0,
  "limit": 10,
  "offset": 0
}
```

Tasklar yaratilgan vaqt bo‘yicha yangisidan eskisiga qarab tartiblanadi.

## Xavfsizlik va biznes qoidalari

- Har bir foydalanuvchi faqat o‘z tasklarini ko‘ra oladi va boshqaradi.
- Boshqa foydalanuvchiga tegishli taskga murojaat qilinganda `404 Not Found` qaytariladi.
- Task egasi (`owner_id`) mijoz tomonidan belgilanmaydi, autentifikatsiya qilingan foydalanuvchidan olinadi.
- Parollar ochiq matn ko‘rinishida saqlanmaydi.
- Task sarlavhasi 1–200 ta belgidan iborat bo‘lishi kerak.
- Task tavsifi maksimal 2000 ta belgidan iborat bo‘lishi mumkin.
- Profil ma’lumotlari uchun tegishli validatsiya qoidalari qo‘llanadi.
- Sana va vaqt qiymatlari ISO 8601 formatida, UTC asosida qaytariladi.

## Versiyalar

Python - 3.14 + (shart)

- typing.TYPE_CHECKING ishlatilgan shuning uchun Python 3.14 + versiyada bo'lishi shart

## HTTP Status Codes

| Status | Tavsif |
|---|---|
| `200 OK` | So‘rov muvaffaqiyatli |
| `201 Created` | Resurs yaratildi |
| `204 No Content` | Resurs muvaffaqiyatli o‘chirildi |
| `401 Unauthorized` | Autentifikatsiya talab qilinadi |
| `404 Not Found` | Resurs topilmadi |
| `409 Conflict` | Ma’lumotlar to‘qnashuvi |
| `422 Unprocessable Entity` | Validatsiya xatosi |

Xatoliklar FastAPI standart formatida qaytariladi:

```json
{
  "detail": "Error message"
}
```

## Litsenziya

Litsenziya loyiha egasi tomonidan alohida belgilanadi.
