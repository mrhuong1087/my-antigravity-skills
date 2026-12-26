---
name: vision-cognex-sick
description: >-
  Use this skill when integrating Cognex (In-Sight, DataMan) or SICK (Inspector, InspectorP,
  Lector, industrial sensors) vision and Auto-ID systems with Siemens PLCs, including
  triggering, optics/lighting, OCR/OCV or barcode verification, PROFINET/TCP handshake,
  and encoder-based FIFO reject queues.
---

# Tích hợp Vision & Auto-ID (Cognex & SICK)

Áp dụng quy trình 5 bước sau khi thiết kế, lập trình hoặc rà soát trạm camera/đầu đọc mã vạch. Xem chi tiết sơ đồ bit Handshake và các tình huống biên FIFO tại [Handshake & FIFO Reject Reference](./references/handshake-and-fifo-reject.md).

## Bước 1: Chốt dòng thiết bị, bài toán & giao thức (Không đoán mò)
Xác định rõ trước khi map địa chỉ hoặc sinh code:
- **Thiết bị:** Cognex (**In-Sight**, **DataMan**) hay SICK (**Inspector/InspectorP**, **Lector**, cảm biến quang/laser).
- **Bài toán kiểm tra:** OCR/OCV Date-Code, đọc Barcode 1D/2D, kiểm tra hiện diện/đo kích thước, hay đếm sản phẩm.
- **Giao thức:** PROFINET IO (ưu tiên tốc độ ổn định & deterministic), EtherNet/IP, hay TCP/IP Raw Socket (Native Mode / CoLa).
- **Tài liệu bắt buộc:** Nếu chưa có **GSDML version / I/O Byte Mapping / Output String Format** thực tế từ job camera, phải dừng lại hỏi kỹ sư — tuyệt đối không tự bịa byte offset.

## Bước 2: Quang học & Cơ chế Trigger
- **Chọn Trigger:**
  - Dùng **Sensor phần cứng** trực tiếp vào input camera (độ trễ micro-giây) khi tốc độ cao; PLC chỉ giám sát trạng thái hoặc dùng Encoder trigger khi tốc độ băng tải thay đổi.
  - Cấu hình **Debounce / Trigger Delay** để chống dội tín hiệu từ bề mặt bóng, màng co hoặc sản phẩm rung lắc.
- **Chống nhòe ảnh (Motion Blur):** Luôn kiểm tra mối liên hệ giữa tốc độ băng tải (`mm/s`), thời gian phơi sáng (`Exposure µs`) và độ phân giải (`mm/pixel`). Gắn nhãn `[VERIFY ON HARDWARE]` cho thông số khoảng cách, góc đèn và thời gian phơi sáng.
- **Chiếu sáng:** Ưu tiên đèn LED ngoài chuyên dụng (Strobe đồng bộ với Trigger) và kính lọc phân cực/màu để giảm ảnh hưởng ánh sáng nhà xưởng và chói trên bao bì bóng.

## Bước 3: Handshake bắt buộc & Xử lý Missed Trigger
Chuỗi bắt tay chuẩn giữa PLC và Camera qua PROFINET:
`Trigger Enable` → kiểm tra `Trigger Ready = 1` → phát `Trigger` → chờ `Trigger Ack` → hạ `Trigger` → chờ `Results Available / Inspection Complete` → đọc kết quả → phát `Results Ack` (Clear).
- **Cơ chế Fail-Safe khi `Missed Trigger`:** Nếu sản phẩm kích cảm biến mà `Trigger Ready = 0` hoặc quá `Timeout` chưa nhận kết quả mới → **tăng bộ đếm lỗi `Missed Trigger` và tự động gắn cờ `REJECT`** cho sản phẩm đó (thà loại bỏ nhầm còn hơn lọt sản phẩm không được kiểm tra).
- Luôn giám sát cờ **Offline / Online / General Fault** và **Byte Order** của vùng User Data khi chuyển sang Siemens S7.

## Bước 4: Tracking & Reject bằng FIFO / Shift Register
- **Không dùng `TON` timer cố định** để đá sản phẩm nếu băng tải có tăng/giảm tốc hoặc dừng đột ngột; ưu tiên dùng **xung Encoder (HSC — High-Speed Counter)** để định vị sản phẩm theo khoảng cách thực.
- Mọi khoảng cách cơ khí (Sensor → Camera → Xy-lanh/Air-blow Reject), độ phân giải Encoder (xung/mm) và thời gian mở van Reject phải gắn nhãn `[VERIFY ON HARDWARE]`.
- Thiết kế xử lý đầy đủ kịch bản biên: băng tải dừng/chạy lại, nhấn **E-Stop**, sản phẩm kẹt (jam) ở đầu đá, và cảm biến xác nhận Reject (Reject Verification Sensor) để phát hiện xy-lanh hỏng hoặc hết khí nén.

## Bước 5: Định dạng đầu ra bắt buộc
1. **Timing & Distance Diagram:** Sơ đồ khoảng cách và trình tự tín hiệu Sensor → Camera → Reject.
2. **I/O & Data Mapping Table:** Control/Status bits, User Data offset, độ dài chuỗi, Endianness (`[VERIFY ON HARDWARE]`).
3. **Code SCL:** Khối Handshake + khối FIFO Reject tách biệt rõ ràng, có `Timeout` và `Fail-Safe`.
4. **Commissioning Checklist:** Các bước verify Trigger, phơi sáng, giả lập `Missed Trigger`, giả lập 100% NG và test dừng băng tải giữa chừng.
