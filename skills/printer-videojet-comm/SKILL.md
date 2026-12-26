---
name: printer-videojet-comm
description: >-
  Use this skill when integrating Videojet industrial printers (CIJ 1580/1880, TIJ 8520, Laser)
  with Siemens PLCs via TCP/IP Raw Socket (TSEND_C/TRCV_C), PROFINET, Zipher or Simple
  Communications ASCII protocols, including dynamic message/date/lot updates, response
  parsing, and print-status conveyor interlocks.
---

# Tích hợp Máy in Công nghiệp Videojet

Áp dụng quy trình 5 bước sau khi thiết kế, lập trình hoặc rà soát giao tiếp PLC ↔ Videojet (**CIJ 1580/1880**, **TIJ 8520**, **Laser**). Xem bảng kiểm tra framing, reconnect socket và ma trận interlock tại [Protocol & Error Checklist](./references/protocol-and-error-checklist.md).

## Bước 1: Chốt dòng máy & Giao thức thực tế (Zero-Guessing)
Trước khi viết bất kỳ chuỗi lệnh nào, phải xác nhận rõ với kỹ sư:
- **Dòng máy:** CIJ (1580 / 1880), TIJ (8520), hay Laser (khác biệt lớn về trạng thái đầu in, tiêu hao, và tập lệnh).
- **Giao thức cấu hình trên máy in:** **Zipher Protocol (Binary/Framed)**, **Text Communications (Simple ASCII)**, hay **PROFINET / EtherNet/IP**.
- **Port TCP, IP, Delimiter (`<CR>`, `<LF>`, `<STX>/<ETX>`), Checksum** (nếu dùng Zipher) và **tên biến trường động** (Date, Lot, Shift, Barcode) trong template bản tin.
- **Tuyệt đối không tự bịa mã lệnh** nếu chưa xác nhận đúng dòng máy và chế độ giao thức đang bật trên máy in.

## Bước 2: Thiết kế truyền thông Siemens (`TSEND_C` / `TRCV_C`)
- Tách riêng **Connection Management** (`TCON`/`TDISCON` hoặc `TSEND_C`/`TRCV_C` gọi liên tục mỗi chu kỳ quét) khỏi logic nghiệp vụ đổi bản tin.
- **Xử lý TCP Stream / Phân mảnh gói tin:** TCP là luồng byte (stream), không đảm bảo 1 lần `TRCV_C` trả về đúng 1 bản tin hoàn chỉnh. Phải dùng bộ đệm tích lũy và tách khung theo **delimiter kết thúc** (hoặc độ dài khung nếu giao thức có header length).
- **Tự động khôi phục kết nối:** Khi mất link hoặc thiết bị treo socket, phải có logic ngắt (`DISCONNECT` / `COM_RST`), chờ nghỉ (ví dụ 2–5s) rồi kết nối lại; không gửi lệnh liên tục khi socket chưa ở trạng thái `Connected`.

## Bước 3: State Machine Đổi bản tin & Xác thực (Verify Before Run)
Cấm gửi lệnh 1 xung rồi mặc định máy in đã đổi bản tin thành công. Bắt buộc tuân theo chuỗi trạng thái:
1. `IDLE` → nhận yêu cầu đổi bản tin (`Recipe/Batch`).
2. `SEND_CMD` → gửi lệnh chọn bản tin (`Select Message`) / cập nhật trường động (`Update Field`).
3. `WAIT_ACK` → chờ phản hồi đúng mã thành công với **`TON` Timeout** (thường 2–5s, `[VERIFY ON HARDWARE]`).
4. `RETRY` → nếu timeout hoặc nhận `NAK`, thử lại tối đa 3 lần (đếm lỗi rõ ràng).
5. `VERIFY_ACTIVE` → đọc ngược lại **Active Message Name / Field** đang chạy trên máy in để đối chiếu khớp 100% với Recipe của PLC.
6. `READY / INTERLOCK_OK` → chỉ khi xác thực khớp mới mở khóa Interlock cho phép băng tải chạy.

## Bước 4: Giám sát trạng thái & Interlock Dây chuyền
- Phân tách rõ 2 mức độ cảnh báo:
  - **Warning (Không dừng đột ngột):** Mực sắp hết (Low Ink), Dung môi sắp hết (Low Makeup), sắp đến giờ bảo trì → báo HMI/đèn vàng để công nhân chuẩn bị.
  - **Fault (Khóa băng tải / Dừng an toàn):** Đầu in chưa sẵn sàng (`Not Ready / Jet Stopped`), lỗi in (`Print Fault`), mất kết nối truyền thông quá `Watchdog`, chưa xác thực đúng bản tin → báo đèn đỏ/còi và **khóa băng tải** (hoặc kích hoạt chế độ Fail-Safe Reject nếu đang in dở).
- Lưu ý: Khi sản phẩm được in liên tục qua **Print Trigger** và **Print Complete**, có thể kết hợp với Camera Cognex/SICK ở phía sau để đối chiếu chéo nội dung thực tế đã in lên bao bì.

## Bước 5: Định dạng đầu ra bắt buộc
1. **Protocol Frame Table:** Cấu trúc lệnh gửi/nhận, delimiter, checksum (đánh dấu `[VERIFY ON HARDWARE]` nếu chờ đối chiếu manual thực tế).
2. **State Machine Diagram:** Luồng `Send` → `Wait ACK` → `Retry` → `Verify` → `Fault`.
3. **Code SCL:** Tách khối giao tiếp TCP (`TSEND_C`/`TRCV_C` + buffer parser) và khối nghiệp vụ bản tin/interlock.
4. **Test Checklist (Hercules / Packet Sender):** Kịch bản test gửi trực tiếp bằng máy tính trước khi đấu PLC thật, test rút cáp mạng, test sai tên bản tin, và test khôi phục sau lỗi.
