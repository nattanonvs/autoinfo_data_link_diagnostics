# คู่มือช่าง

## ขอบเขต

- Odoo 15
- โมดูลนี้ไม่มี Python logic เพิ่มเติม
- โครงสร้างหลักอยู่ที่ XML และ test

## โมดูลนี้ทำอะไรในเชิงเทคนิค

โมดูลนี้ประกอบด้วย:

- `ir.actions.act_window` ชื่อ `action_autoinfo_data_link_diagnostics`
- เมนู `menu_autoinfo_data_link_diagnostics`
- action เปิด model `ir.model.data`
- จำกัดกลุ่มสิทธิ์เป็น `base.group_system`

## ไฟล์สำคัญ

- `__manifest__.py`
- `views/data_link_diagnostics_menu.xml`
- `tests/test_menu.py`

## พฤติกรรมที่คาดหวัง

- เมนูต้องอยู่ใต้ `base.menu_custom`
- เมนูต้องผูกกับ action ที่ประกาศไว้
- เฉพาะ admin หรือผู้ใช้กลุ่ม system เท่านั้นที่เห็นเมนู

## การทดสอบขั้นต่ำ

เทสต์ของโมดูลตรวจว่า:

- action ถูกลงทะเบียนสำเร็จ
- menu ถูกลงทะเบียนสำเร็จ
- parent menu ถูกต้อง
- menu ชี้ไปที่ action ที่ถูกต้อง
- menu จำกัดสิทธิ์ไว้ที่ `base.group_system`
