# Thủ tục Chứng thực Bản sao Điện tử từ Bản chính và Công chứng Giao dịch Hợp đồng

> **Nhóm chuyên môn:** Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính | **Kho độc lập:** `vbc-official/vn-chung-thuc-sao-y-dien-tu` | **Giấy phép:** MIT

Hướng dẫn quy trình chứng thực bản sao điện tử từ bản chính trên Cổng Dịch vụ công, sao y bản chính nội bộ chuẩn NĐ 30/2020 và chuẩn bị hồ sơ công chứng hợp đồng tại tổ chức hành nghề công chứng.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thủ tục Chứng thực Bản sao Điện tử từ Bản chính và Công chứng Giao dịch Hợp đồng** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 2 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 2 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 2 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Cần bản sao điện tử có chữ ký số của UBND xã/phường hoặc Phòng Tư pháp để nộp nhiều hồ sơ trực tuyến.
- Cần công chứng hợp đồng chuyển nhượng, ủy quyền, thế chấp tài sản.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `vn-chung-thuc-sao-y-dien-tu` để thực hiện: Thủ tục Chứng thực Bản sao Điện tử từ Bản chính và Công chứng Giao dịch Hợp đồng."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thủ tục Chứng thực Bản sao Điện tử từ Bản chính và Công chứng Giao dịch Hợp đồng."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thủ tục Chứng thực Bản sao Điện tử từ Bản chính và Công chứng Giao dịch Hợp đồng."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị định 23/2015/NĐ-CP và Nghị định 45/2020/NĐ-CP về chứng thực bản sao điện tử.
- Luật Công chứng và Nghị định 30/2020/NĐ-CP về sao y bản chính văn bản hành chính.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại giấy tờ gốc** | ĐKKD, CCCD, văn bằng, giấy chứng nhận quyền sở hữu hoặc dự thảo hợp đồng. |
| **Mục đích sử dụng** | Nộp hồ sơ trực tuyến DVC hay giao dịch dân sự/kinh tế. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Loại giấy tờ gốc": "<ĐKKD, CCCD, văn bằng, giấy chứng nhận quyền sở h>",
  "Mục đích sử dụng": "<Nộp hồ sơ trực tuyến DVC hay giao dịch dân sự/ki>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra tính hợp lệ của bản chính
  - Xác minh bản chính còn nguyên vẹn, không tẩy xóa, đủ dấu và chữ ký hợp lệ.
  - Phân biệt trường hợp chứng thực điện tử tại UBND/Phòng Tư pháp với sao y nội bộ theo NĐ 30/2020.

### Bước 2: Thực hiện chứng thực điện tử hoặc công chứng
  - Đặt lịch hẹn trên Cổng DVC hoặc mang bản chính đến bộ phận Một cửa để scan và ký số bản sao điện tử.
  - Đối với hợp đồng công chứng: chuẩn bị đủ giấy tờ nhân thân, giấy tờ tài sản và dự thảo hợp đồng A4.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Bản sao điện tử được chứng thực từ bản chính có giá trị sử dụng thay cho bản chính trong mọi giao dịch điện tử.
- Sao y nội bộ theo NĐ 30/2020: ghi 'SAO Y', tên cơ quan, số/ký hiệu sao và đóng dấu ở trang cuối hoặc góc phải trang đầu.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chỉnh sửa tên hoặc nén lại file PDF sau khi đã chứng thực điện tử làm hỏng chữ ký số.
- [!] Mang bản photo đi yêu cầu chứng thực bản sao điện tử.

### Checklist đầu ra bắt buộc
- [ ] Kiểm tra đủ điều kiện bản chính và chọn đúng hình thức chứng thực
- [ ] Lưu giữ file PDF chứng thực điện tử nguyên vẹn hash chữ ký số

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/vn-chung-thuc-sao-y-dien-tu.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\vn-chung-thuc-sao-y-dien-tu` (Windows) hoặc `~/.gemini/config/plugins/vn-chung-thuc-sao-y-dien-tu` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/vn-chung-thuc-sao-y-dien-tu/` vào `.agents/skills/vn-chung-thuc-sao-y-dien-tu` hoặc `.claude/skills/vn-chung-thuc-sao-y-dien-tu`.

### Cấu trúc tệp trong Repository
```text
vn-chung-thuc-sao-y-dien-tu/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/vn-chung-thuc-sao-y-dien-tu/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
