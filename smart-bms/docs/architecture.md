# معماری سیستم (فاز ۱)

## جریان داده

```
[شبیه‌ساز سنسور (Python)]
        │  MQTT publish
        ▼
[Mosquitto Broker]
        │  MQTT subscribe
        ▼
[سرویس Ingestion] ──► [TimescaleDB]
        │                    │
        ▼                    │
   [FastAPI] ◄────────────────┘
    │        │
    ▼        ▼
[لایه ML]  [داشبورد + دیجیتال توین]
```

## قرارداد MQTT Topics

```
bms/{room_id}/{sensor_type}
```

مثال‌ها:
- `bms/master-bedroom/temperature`
- `bms/kitchen/energy`
- `bms/living-room/co2`

## Room IDها (بر اساس project-brief.md)
`master-bedroom`, `bedroom-2`, `living-room`, `kitchen`, `bathroom-1`, `bathroom-2`, `hallway`, `balcony`

## Schema پایگاه داده
جزئیات کامل در `db/schema.sql`. خلاصه:

- **rooms** — متادیتای زون‌ها (نام، نوع، متراژ)
- **sensors** — رجیستری سنسورها، هرکدوم متصل به یک MQTT topic
- **readings** — داده سری‌زمانی (TimescaleDB hypertable، sensor_id + time + value)
- **alerts** — رویدادهای ناهنجاری (خروجی فاز ۴ ML)

## تصمیمات معماری
- **TimescaleDB** به‌جای InfluxDB: چون SQL استاندارده و برای query های join با متادیتای rooms/sensors راحت‌تره.
- **هر سنسور یک topic جدا:** دقیقاً شبیه BMS واقعی، و باعث می‌شه ingestion ساده‌تر و قابل مقیاس‌پذیرتر باشه.
- **FastAPI بین DB و لایه‌های بالایی:** هم ML و هم داشبورد از یک API واحد می‌خونن، نه مستقیم از دیتابیس.
