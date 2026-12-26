-- ============================================
-- Rooms
-- ============================================

INSERT INTO rooms
(room_id, room_name_fa, room_type, area_sqm)
VALUES
('master-bedroom','اتاق خواب مستر','bedroom',16),
('bedroom-2','اتاق خواب ۲','bedroom',12),
('living-room','نشیمن / پذیرایی','living',28),
('kitchen','آشپزخانه','kitchen',12),
('bathroom-1','سرویس ۱','bathroom',5),
('bathroom-2','سرویس ۲','bathroom',4),
('hallway','راهرو','hallway',10),
('balcony','بالکن','balcony',8);

-- ============================================
-- Sensors
-- ============================================

INSERT INTO sensors
(room_id, sensor_type, mqtt_topic, unit)
VALUES

-- Master Bedroom
('master-bedroom','temperature','smart-bms/master-bedroom/temperature','°C'),
('master-bedroom','humidity','smart-bms/master-bedroom/humidity','%'),
('master-bedroom','occupancy','smart-bms/master-bedroom/occupancy','bool'),
('master-bedroom','co2','smart-bms/master-bedroom/co2','ppm'),

-- Bedroom 2
('bedroom-2','temperature','smart-bms/bedroom-2/temperature','°C'),
('bedroom-2','humidity','smart-bms/bedroom-2/humidity','%'),
('bedroom-2','occupancy','smart-bms/bedroom-2/occupancy','bool'),

-- Living Room
('living-room','temperature','smart-bms/living-room/temperature','°C'),
('living-room','humidity','smart-bms/living-room/humidity','%'),
('living-room','occupancy','smart-bms/living-room/occupancy','bool'),
('living-room','co2','smart-bms/living-room/co2','ppm'),
('living-room','energy','smart-bms/living-room/energy','kWh'),

-- Kitchen
('kitchen','temperature','smart-bms/kitchen/temperature','°C'),
('kitchen','humidity','smart-bms/kitchen/humidity','%'),
('kitchen','energy','smart-bms/kitchen/energy','kWh'),

-- Bathroom 1
('bathroom-1','temperature','smart-bms/bathroom-1/temperature','°C'),
('bathroom-1','humidity','smart-bms/bathroom-1/humidity','%'),
('bathroom-1','occupancy','smart-bms/bathroom-1/occupancy','bool'),

-- Bathroom 2
('bathroom-2','temperature','smart-bms/bathroom-2/temperature','°C'),
('bathroom-2','humidity','smart-bms/bathroom-2/humidity','%'),
('bathroom-2','occupancy','smart-bms/bathroom-2/occupancy','bool'),

-- Hallway
('hallway','occupancy','smart-bms/hallway/occupancy','bool'),
('hallway','temperature','smart-bms/hallway/temperature','°C'),

-- Balcony
('balcony','temperature','smart-bms/balcony/temperature','°C'),
('balcony','humidity','smart-bms/balcony/humidity','%');