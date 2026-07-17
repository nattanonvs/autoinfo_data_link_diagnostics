# autoinfo_data_link_diagnostics (Odoo 15)

## โมดูลนี้คืออะไร

โมดูลนี้เพิ่มเมนู `Data Link Diagnostics`
สำหรับให้ผู้ดูแลระบบเปิดดูข้อมูลวินิจฉัยเบื้องต้นได้จากเมนู Custom

## โมดูลนี้ทำอะไรได้

- สร้าง action สำหรับเปิดข้อมูล `ir.model.data`
- เพิ่มเมนู `Data Link Diagnostics`
- วางเมนูไว้ใต้ `Custom`
- จำกัดสิทธิ์เฉพาะผู้ใช้กลุ่ม `Administration / Settings`

## เหมาะกับกรณีไหน

- ต้องการมีจุดเข้าเมนูกลางสำหรับตรวจข้อมูลเชิงเทคนิค
- ต้องการให้เฉพาะแอดมินเข้าใช้งานได้

## สิ่งที่ต้องมี

- Odoo 15
- โมดูล `base`

## ติดตั้งแบบสั้น

1. วางโมดูลไว้ใน addons path
2. อัปเดตรายการ Apps
3. ติดตั้งโมดูล `autoinfo_data_link_diagnostics`

## การใช้งานแบบสั้น

1. เข้าระบบด้วยผู้ใช้แอดมิน
2. เปิดเมนู `Custom`
3. กด `Data Link Diagnostics`
4. ระบบจะเปิดรายการข้อมูลจาก `ir.model.data`

## เอกสารเพิ่มเติม

- `docs/user_guide.md`
- `docs/technical_guide.md`
- `docs/troubleshooting.md`

## Change Log (สรุป)

- 2026-07-03
  - เพิ่ม README และเอกสารภาษาไทยแบบง่าย
  - ปรับเวอร์ชันเพื่อสะท้อนการอัปเดตเอกสาร

## Ownership

- ผู้ดูแลโมดูล: The Auto-Info Co., Ltd.

## Credits

Development Team: The Auto-Info Co., Ltd. : Dev Team / Mr. Nattanon Vinyangkoon – Project conception, implementation, and thorough review of all deliverables.

AI Coding Assistant: TRAE SOLO / MICROSOFT 365 COPILOT - Utilized to support code generation and productivity improvements under human oversight.

## License

LGPL-3
