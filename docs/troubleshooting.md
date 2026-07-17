# คู่มือแก้ปัญหา

## 1) ไม่เห็นเมนู `Data Link Diagnostics`

สาเหตุที่พบบ่อย:

- ผู้ใช้ไม่มีสิทธิ์ `Administration / Settings`
- โมดูลยังไม่ถูกติดตั้ง
- Apps List ยังไม่อัปเดตหลังวางโค้ด

วิธีตรวจ:

1. ลองเข้าด้วยผู้ใช้ admin
2. ตรวจว่าติดตั้งโมดูล `autoinfo_data_link_diagnostics` แล้ว
3. อัปเดต Apps List แล้ว refresh หน้า

## 2) เมนูอยู่ผิดตำแหน่ง

สาเหตุที่พบบ่อย:

- มี custom module อื่นแก้โครงสร้างเมนู `Custom`
- XML ยังไม่ถูกอัปเดตในฐานข้อมูล

วิธีตรวจ:

1. ตรวจไฟล์ `views/data_link_diagnostics_menu.xml`
2. ตรวจว่า parent เป็น `base.menu_custom`
3. ลอง upgrade โมดูลอีกครั้ง

## 3) กดเมนูแล้ว error

สาเหตุที่พบบ่อย:

- action หรือ menu ลงทะเบียนไม่ครบ
- XML โหลดไม่สมบูรณ์ตอนติดตั้งหรืออัปเกรด

วิธีตรวจ:

1. ดู log ของ Odoo ตอน install/upgrade
2. ตรวจว่า record id ของ action และ menu ตรงกับ test
3. รันเทสต์ `tests/test_menu.py`

## 4) เทสต์ไม่ผ่าน

จุดที่ควรเช็ก:

- โมดูลถูกติดตั้งบนฐานทดสอบจริง
- XML ถูกโหลดครบจาก `data` ใน manifest
- ไม่มีโมดูลอื่น override หรือเปลี่ยนเมนูเดียวกันจนทำให้เงื่อนไขเทสต์เปลี่ยน
