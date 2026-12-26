Requirements
        ↓
Project Brief
        ↓
Domain Modeling
        ↓
Architecture
        ↓
Database Design
        ↓
API Design
        ↓
Coding


# موجودیت شماره ۱ — Building

هر سیستم BMS از یک ساختمان شروع می‌شود.

### مشخصات

| Field      | Type     | توضیح       |
| ---------- | -------- | ----------- |
| id         | UUID     | شناسه       |
| name       | string   | نام ساختمان |
| type       | string   | Apartment   |
| floors     | int      | تعداد طبقات |
| total_area | float    | متراژ       |
| created_at | datetime | تاریخ ایجاد |

---

### ارتباط

```
Building

↓

contains

↓

Rooms
```

---

# موجودیت شماره ۲ — Room

یک ساختمان از چند زون تشکیل شده است.

در پروژه ما:

```
Master Bedroom

Bedroom 2

Living Room

Kitchen

Bathroom 1

Bathroom 2

Hallway

Balcony
```

---

Room دارای مشخصات:

| Field       | Type   |
| ----------- | ------ |
| id          | UUID   |
| building_id | UUID   |
| name        | string |
| type        | string |
| area        | float  |
| floor       | int    |

---

رابطه

```
Building

1

↓

∞

Room
```

---

# موجودیت شماره ۳ — Sensor

هر اتاق چند سنسور دارد.

مثلاً

```
Temperature

Humidity

Occupancy

Energy

CO2
```

---

مشخصات

| Field   | Type   |
| ------- | ------ |
| id      | UUID   |
| room_id | UUID   |
| type    | enum   |
| unit    | string |
| topic   | string |
| status  | bool   |

---

رابطه

```
Room

1

↓

∞

Sensor
```

---

# موجودیت شماره ۴ — Reading

مهم‌ترین موجودیت کل پروژه.

تمام داده‌ها اینجا ذخیره می‌شوند.

---

مشخصات

| Field     | Type     |
| --------- | -------- |
| id        | UUID     |
| sensor_id | UUID     |
| timestamp | datetime |
| value     | float    |

---

رابطه

```
Sensor

1

↓

∞

Reading
```

---

# موجودیت شماره ۵ — Alert

اگر ML یا Rule Engine مشکلی پیدا کند.

مثلاً

```
Temperature Too High

Energy Spike

Sensor Failure

High Humidity
```

---

جدول

| Field      | Type     |
| ---------- | -------- |
| id         | UUID     |
| sensor_id  | UUID     |
| severity   | enum     |
| message    | string   |
| created_at | datetime |

---

# موجودیت شماره ۶ — Prediction

پیش‌بینی‌های ML.

مثلاً

```
Energy Tomorrow

Temperature Next Hour

CO2 Forecast
```

---

مشخصات

| Field           | Type     |
| --------------- | -------- |
| id              | UUID     |
| sensor_id       | UUID     |
| predicted_time  | datetime |
| predicted_value | float    |
| model           | string   |


# ارتباط کامل سیستم

```
Building
    │
    │
    ▼
Room
    │
    │
    ▼
Sensor
    │
    │
    ▼
Reading
    │
    ├──────────────┐
    │              │
    ▼              ▼
Alert        Prediction
