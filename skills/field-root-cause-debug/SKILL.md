---
name: field-root-cause-debug
description: >-
  Use this skill when troubleshooting or diagnosing factory-floor industrial automation faults
  involving Siemens PLCs, PROFINET networks, Cognex/SICK cameras or sensors, or Videojet
  printers using strict 3-layer bottom-up root-cause analysis (Physical/EMC -> Network/Protocol -> Logic/Timing).
---

# Chẩn đoán Sự cố Hiện trường (3 Lớp Từ Dưới lên)

80% sự cố tại nhà máy nằm ở lớp Vật lý, Nguồn/EMC hoặc Cấu hình mạng; chỉ 20% nằm ở code PLC. **Không bao giờ lao vào sửa code PLC đầu tiên.** Bắt buộc đi tuần tự qua 3 lớp dưới đây và yêu cầu **backup chương trình/job** trước khi thay đổi.

## Lớp 1: Vật lý, Nguồn & Nhiễu EMC
Kiểm tra trước khi mở máy tính kết nối mạng:
- **Nguồn 24VDC:** Đo áp thực tế dưới tải tại đầu thiết bị (sụt áp gây reset camera/sensor chập chờn).
- **Trạng thái LED thiết bị:** LED nguồn (`PWR`), trạng thái (`RDY`/`RUN`/`ERR`), cổng mạng (`LINK`/`ACT`).
- **Đấu nối & Cảm biến:** Siết giắc M12/RJ45 công nghiệp, kiểm tra dây tín hiệu Trigger/Encoder có bị đứt ngầm, ngược PNP/NPN hay hở chân `0V` chung (reference ground) không.
- **EMC & Tiếp địa:** Cáp Ethernet/Encoder/Trigger có chạy song song sát cáp động lực biến tần/servo không? Đầu chống nhiễu (shield) đã nối đất đúng 1 đầu hoặc theo chuẩn thiết kế chưa?

## Lớp 2: Mạng & Giao thức
Xác nhận thông suốt từ PC/PLC đến thiết bị:
- **IP & Subnet:** Ping kiểm tra trùng IP, sai Subnet Mask hoặc Gateway.
- **PROFINET (Siemens / Cognex / SICK / Videojet):** Dùng **PRONETA** hoặc **TIA Portal Online & Diagnostics** kiểm tra đúng **PROFINET Device Name**, **GSDML version**, trạng thái `Cyclic Data Exchange` và thời gian cập nhật `RPI`.
- **TCP/IP Raw Socket:** Kiểm tra đúng Port, Firewall/Switch chặn cổng, test độc lập bằng **Hercules / Packet Sender** (tách riêng lỗi máy in/camera khỏi lỗi code PLC).
- **Dữ liệu thô (Wireshark / Watch Table Hex):** Kiểm tra định dạng byte, delimiter `<CR>/<LF>`, Byte-Swap (Big-Endian vs Little-Endian), và 2 byte header của `STRING` Siemens.

## Lớp 3: Logic, Timing & Cơ khí
Chỉ kết luận sửa code khi Lớp 1 và Lớp 2 đã sạch hoàn toàn:
- Đọc **Diagnostic Buffer** của CPU Siemens trước khi reset lỗi (xem sự kiện đầu tiên gây chuỗi lỗi — *first-out fault*).
- Dùng **TIA Portal Trace** (hoặc biểu đồ thời gian tốc độ cao) để bắt các lỗi chập chờn theo mili-giây:
  - Dội xung cảm biến (bounce).
  - Race condition giữa `Trigger` và `Trigger Ready`.
  - Độ trễ xử lý ảnh vượt chu kỳ sản phẩm (`Missed Trigger`).
  - Lệch/trượt xung Encoder làm sai vị trí đá Reject.
- Đánh giá **hiện tượng chỉ xảy ra ở tốc độ cao hay ngay cả tốc độ thấp** để khoanh vùng lỗi timing/exposure.

## Bảng khoanh vùng nhanh 4 sự cố kinh điển
| Triệu chứng | Nghi ngờ số 1 | Bước kiểm tra đầu tiên |
| :--- | :--- | :--- |
| PLC báo mất trạm PROFINET chập chờn | Cáp/giắc M12 lỏng hoặc nhiễu EMC từ biến tần | Kiểm tra `Diagnostic Buffer` + thống kê lỗi CRC trên switch/cổng PN |
| Camera trả toàn `NG` hoặc `No Read` khi tăng tốc | `Motion Blur` (phơi sáng dài) hoặc `Missed Trigger` | Giảm `Exposure µs`, kiểm tra tỷ lệ `Missed Trigger` & ánh sáng strobe |
| Videojet không đổi bản tin qua TCP | Dính 2 byte header `STRING` Siemens hoặc sai delimiter | Gửi lệnh mẫu bằng Hercules; soi Watch Table dạng `Hex` |
| Xy-lanh Reject đá lệch/nhầm sản phẩm | Trượt cơ khí Encoder, lệch giá trị xung/mm, hoặc kẹt E-Stop không Flush FIFO | So sánh số xung thực tế giữa Sensor → Camera → Reject (`[VERIFY ON HARDWARE]`) |

## Định dạng báo cáo chẩn đoán
1. **Triệu chứng & Phạm vi ảnh hưởng** (có nguy cơ lọt hàng lỗi hay dừng máy không).
2. **Giả thuyết xếp hạng theo xác suất** (Lớp 1 → Lớp 2 → Lớp 3).
3. **Các bước đo/kiểm chứng nhanh** để loại trừ từng giả thuyết (không sửa mò nhiều thứ cùng lúc).
4. **Hành động khắc phục tạm thời (An toàn) vs Khắc phục triệt để (Root Cause)**.
