# บอท LINE ตอบคำถามอัตโนมัติ

## 1. ตั้งค่าใน LINE
1. สร้าง LINE Official Account แล้วเปิดใช้ Messaging API ที่ manager.line.biz (การตั้งค่า > Messaging API)
2. ที่ developers.line.biz คัดลอก Channel secret และออก Channel access token
3. ใน Official Account Manager ปิด "ข้อความตอบกลับอัตโนมัติ" และเปิด Webhook

## 2. นำขึ้นเซิร์ฟเวอร์ (เช่น Render)
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Environment variables: `LINE_CHANNEL_SECRET`, `LINE_CHANNEL_ACCESS_TOKEN`

## 3. เชื่อม Webhook
ใส่ `https://ชื่อแอปของคุณ/callback` ในช่อง Webhook URL แล้วกด Verify

## แก้คำถาม-คำตอบ
แก้ใน faq.json (หัวข้อที่อยู่บนกว่าจะถูกเลือกก่อน) แล้วรีสตาร์ตหรือ deploy ใหม่
(ปุ่มเมนูมีได้ไม่เกิน 13 ปุ่ม ปุ่มละไม่เกิน 20 ตัวอักษร)

ห้ามใส่ token หรือ secret ลงในโค้ดหรืออัปขึ้น GitHub
