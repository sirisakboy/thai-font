<h1 align="center">🇹🇭 🪷 คลังฟอนต์ไทย · Thai Font Collection</h1>

<p align="center">รวมฟอนต์ TTF สำหรับภาษาไทยและงานหลากหลายอักษร พร้อมสารบัญค้นหาและสคริปต์ติดตั้ง<br>Thai-focused TTF archive with a searchable catalog and simple installers.</p>

<p align="center"><a href="README.en.md">อ่านเอกสารภาษาอังกฤษ</a> · <a href="LICENSES.md">ใบอนุญาต / Licensing</a></p>

<p align="center">
  <img alt="3,015 TTF files" src="https://img.shields.io/badge/TTF-3%2C015-8B3A3A?style=for-the-badge">
  <img alt="2,959 fonts passed the structural parse" src="https://img.shields.io/badge/structurally%20checked-2%2C959-236B55?style=for-the-badge">
  <img alt="Per-font licensing" src="https://img.shields.io/badge/font%20rights-per--font%20review-C18B2C?style=for-the-badge">
</p>

> **โปรดอ่านก่อนใช้งาน:** ฟอนต์ในชุดนี้มีเจ้าของและเงื่อนไขการใช้งานต่างกัน ไม่ได้เป็น CC0 ทั้งชุด และไม่ใช่ทุกไฟล์จะรองรับอักษรไทยแบบ Unicode กรุณาตรวจสอบสิทธิ์และทดสอบฟอนต์ที่เลือกก่อนนำไปใช้หรือเผยแพร่

## สารบัญ

- [เกี่ยวกับชุดฟอนต์](#เกี่ยวกับชุดฟอนต์)
- [เริ่มต้นใช้งาน](#เริ่มต้นใช้งาน)
- [ติดตั้ง](#ติดตั้ง)
- [ค้นหาและใช้ฟอนต์ในโปรเจกต์](#ค้นหาและใช้ฟอนต์ในโปรเจกต์)
- [โครงสร้างไฟล์](#โครงสร้างไฟล์)
- [สิทธิ์การใช้งาน](#สิทธิ์การใช้งาน)
- [ร่วมพัฒนา](#ร่วมพัฒนา)
- [สนับสนุนโครงการ](#สนับสนุนโครงการ)

## เกี่ยวกับชุดฟอนต์

คลังนี้มีไฟล์ฟอนต์ **3,015 ไฟล์ `.ttf`** (ขนาดรวมประมาณ 244 MB) ชื่อไฟล์ดั้งเดิมถูกเก็บไว้เพื่อให้ค้นหาและอ้างอิงได้ มีทั้งฟอนต์ไทย ละติน ตกแต่ง และฟอนต์จากชุดอักขระอื่น ๆ จึงควรตรวจดูตัวอย่างและความครอบคลุมของอักขระก่อนเลือกใช้

- **2,959 ไฟล์** อยู่ใน `fonts/` และผ่านการอ่านทุกตารางด้วย FontTools โดยไม่มีข้อผิดพลาดจาก parser
- **56 ไฟล์** อยู่ใน `needs-review/` เนื่องจาก parser รายงานข้อผิดพลาด ไฟล์เหล่านี้ยังเก็บไว้ แต่สคริปต์จะไม่ติดตั้งให้อัตโนมัติ
- พบการแมปอักษรไทยใน Unicode cmap จำนวน **634 ไฟล์** — ตัวเลขนี้ไม่รวมฟอนต์เก่าที่ใช้ encoding แบบ legacy และไม่ใช่การรับรองคุณภาพการแสดงผล

อ่านผลตรวจและข้อจำกัดได้ที่ [`docs/FONT_AUDIT.md`](docs/FONT_AUDIT.md) และค้นหารายชื่อ ชื่อ family, style, metadata, hash และสถานะได้ใน [`catalog/fonts.csv`](catalog/fonts.csv)

## เริ่มต้นใช้งาน

```bash
git clone https://github.com/sirisakboy/thai-font.git
cd thai-font
```

**ชุดนี้มีขนาดใหญ่** สคริปต์ Linux คัดลอกทุกไฟล์ใน `fonts/`; สคริปต์ Windows ข้ามชื่อไฟล์ซ้ำที่เนื้อหาเหมือนกัน 57 รายการ และไฟล์ชื่อเดียวกันที่มีอยู่แล้ว ทั้งสองระบบไม่ได้เลือกเฉพาะฟอนต์ไทยหรือกรองตามใบอนุญาต ก่อนติดตั้งหรือใช้ในโปรเจกต์ ให้ตรวจสอบ [`LICENSES.md`](LICENSES.md) และเลือกเฉพาะไฟล์ที่มีสิทธิ์ใช้งานตรงกับงานของคุณ การติดตั้งฟอนต์หลายพันไฟล์อาจทำให้เมนูเลือกฟอนต์ในบางแอปช้าหรือรกขึ้น

## ติดตั้ง

### Linux — ผู้ใช้ปัจจุบัน

```bash
chmod +x install-linux.sh
./install-linux.sh
```

สคริปต์คัดลอกฟอนต์ใน `fonts/` (รวมโฟลเดอร์ย่อย) ไปยัง `$XDG_DATA_HOME/fonts/thai-font` เมื่อกำหนดค่า `XDG_DATA_HOME` ไว้ หรือ `~/.local/share/fonts/thai-font` ตามค่าเริ่มต้น แล้วรีเฟรชแคชด้วย `fc-cache` หากติดตั้งแล้วแต่แอปยังไม่เห็นฟอนต์ ให้ปิดแล้วเปิดแอปใหม่ ตรวจสอบได้ด้วย:

```bash
fc-match "Sarabun"
```

ต้องการติดตั้งเฉพาะฟอนต์ที่เลือก ให้ใช้ path จาก `catalog/fonts.csv` และใส่เครื่องหมายคำพูดครอบชื่อไฟล์ หากชื่อมี `!` ใน Bash แบบ interactive ให้ escape เป็น `\!` (สคริปต์ติดตั้งจัดการชื่อพิเศษให้อัตโนมัติ):

```bash
FONT_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/fonts/thai-font"
mkdir -p "$FONT_DIR"
cp -- "fonts/Your Font.ttf" "$FONT_DIR/"
fc-cache -f "$FONT_DIR"
```

ถอนการติดตั้งโดยลบเฉพาะโฟลเดอร์ที่สคริปต์สร้าง แล้วรีเฟรชแคช:

```bash
rm -rf -- "${XDG_DATA_HOME:-$HOME/.local/share}/fonts/thai-font"
fc-cache -f
```

### Windows — ผู้ใช้ปัจจุบัน

ดับเบิลคลิก `install-windows.bat` หรือเรียกจาก Command Prompt สคริปต์คัดลอกฟอนต์ที่ผ่านการตรวจเบื้องต้นไปยัง `%LOCALAPPDATA%\Microsoft\Windows\Fonts` โดยไม่เขียนทับไฟล์ชื่อเดียวกันที่มีอยู่แล้ว และข้ามสำเนาชื่อพิมพ์เล็ก/ใหญ่ที่มีเนื้อหาเหมือนกัน หาก Windows หรือแอปยังไม่แสดงฟอนต์ ให้เปิด **Settings → Personalization → Fonts** หรือติดตั้งไฟล์ที่เลือกจากโฟลเดอร์ Fonts แล้วเปิดแอปใหม่

### macOS

เปิด **Font Book** แล้วเพิ่มเฉพาะไฟล์ `.ttf` ที่เลือกและตรวจสอบใบอนุญาตแล้ว ไม่ควรติดตั้งทั้งคลังโดยไม่จำเป็น

> สคริปต์ Linux และ Windows ไม่ตรวจสอบใบอนุญาต ไม่ทดสอบหน้าตาฟอนต์ และไม่ติดตั้งไฟล์ใน `needs-review/`

## ค้นหาและใช้ฟอนต์ในโปรเจกต์

ค้นหาจาก family หรือชื่อไฟล์ใน [`catalog/fonts.csv`](catalog/fonts.csv) ได้ทันที คอลัมน์ `has_unicode_thai` แสดงเฉพาะว่าพบ mapping ใน Unicode cmap หรือไม่ — ฟอนต์ไทยรุ่นเก่าบางตัวอาจใช้ encoding อื่น อ่านเพิ่มเติมใน [รายงานตรวจฟอนต์](docs/FONT_AUDIT.md) และ [แนวทางป้องกันสระ/วรรณยุกต์ถูกตัด](docs/THAI_TEXT_RENDERING.md)

ตัวอย่าง CSS เมื่อนำ **ฟอนต์ที่มีสิทธิ์ฝังเว็บ** ไปไว้ใน assets ของโปรเจกต์แล้ว:

```css
@font-face {
  font-family: "ThaiProject";
  src: url("./assets/fonts/YourLicensedFont.ttf") format("truetype");
  font-style: normal;
  font-weight: 400;
  font-display: swap;
}

body {
  font-family: "ThaiProject", "Noto Sans Thai", sans-serif;
}
```

ตัวอย่าง Flutter:

```yaml
flutter:
  fonts:
    - family: ThaiProject
      fonts:
        - asset: assets/fonts/YourLicensedFont.ttf
```

ทั้งสองตัวอย่างเป็นเพียงรูปแบบการตั้งค่า — ตรวจสิทธิ์การฝัง/เผยแพร่ ชื่อไฟล์จริง การรองรับอักษร และการแสดงผลบนอุปกรณ์เป้าหมายก่อนใช้งาน

## โครงสร้างไฟล์

```text
thai-font/
├── fonts/                         # 2,959 ไฟล์ที่ผ่านการตรวจโครงสร้าง
│   └── compat-case-variants/       # ชื่อพิมพ์เล็ก/ใหญ่ที่แยกไว้ให้ checkout ข้ามระบบได้
├── needs-review/                   # 56 ไฟล์ที่ต้องตรวจเพิ่ม; ไม่ติดตั้งอัตโนมัติ
├── catalog/fonts.csv               # สารบัญที่สร้างจาก metadata ของฟอนต์
├── docs/FONT_AUDIT.md              # วิธีตรวจและผลตรวจ
├── docs/THAI_TEXT_RENDERING.md      # แนวทางไม่ให้สระและวรรณยุกต์ถูกตัด
├── scripts/build_font_catalog.py   # สร้าง CSV ใหม่
├── install-linux.sh
├── install-windows.bat
├── SPONSORS.md                     # แม่แบบร่าง; ยังไม่มีช่องทางรับเงินจริง
├── LICENSES.md
├── CONTRIBUTING.md
├── README.md
└── README.en.md
```

## สิทธิ์การใช้งาน

ไฟล์ฟอนต์ไม่มีใบอนุญาตกลางชุดเดียวกัน ข้อความใน metadata อาจไม่ครบหรือไม่ได้ยืนยันจากเจ้าของสิทธิ์ — ช่องว่างไม่ได้แปลว่าเป็นสาธารณสมบัติ อ่าน [`LICENSES.md`](LICENSES.md) ก่อนติดตั้ง ฝังในแอปหรือเว็บไซต์ แจกจ่าย หรือใช้เชิงพาณิชย์

## ร่วมพัฒนา

ยินดีรับการปรับปรุงสารบัญ เอกสาร และการตรวจสอบแหล่งที่มา ก่อนเพิ่มฟอนต์ กรุณายืนยันสิทธิ์ในการเผยแพร่และใส่ข้อมูลแหล่งที่มา อ่านแนวทางที่ [`CONTRIBUTING.md`](CONTRIBUTING.md)

## สนับสนุนโครงการ

ดู [`SPONSORS.md`](SPONSORS.md) สำหรับแม่แบบข้อมูลผู้สนับสนุนและแนวทางการขอบคุณ ขณะนี้ยังเป็นฉบับร่างและยังไม่มีช่องทางหรือรายละเอียดการรับเงินจริง
