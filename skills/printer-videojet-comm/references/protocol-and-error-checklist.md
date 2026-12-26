# Tham khảo Giao thức & Xử lý Lỗi Máy in Videojet

## 1. Bẫy Framing & Chuỗi ASCII trên TCP/IP
- **Dính gói / Cắt gói (TCP Fragmentation):** Khi gửi 2 lệnh quá sát nhau hoặc mạng bận, buffer nhận có thể chứa 2 phản hồi dính liền hoặc chỉ 1 nửa bản tin. Giải pháp: **chỉ gửi lệnh tiếp theo sau khi đã nhận phản hồi của lệnh trước (Half-Duplex Request/Response)** và luôn tìm ký tự kết thúc (`<CR>`, `<LF>`, hoặc `<ETX>`) trong mảng byte nhận.
- **Lẫn lộn String Siemens vs Char Array:** Kiểu `STRING` của Siemens có **2 byte header ẩn** (`MaxLength`, `ActualLength`) ở đầu. Khi truyền trực tiếp qua `TSEND_C` xuống Videojet, **phải chuyển sang `Array of Char` / `Array of Byte`** (dùng `Strg_TO_Chars`) nếu không máy in sẽ nhận 2 byte rác ở đầu và từ chối lệnh!
- **Sai Checksum / Ký tự điều khiển:** Phân biệt rõ ASCII literal (`"CR"`) và mã Hex thực (`16#0D`). Luôn kiểm chứng frame bằng công cụ test TCP (Hercules / Packet Sender) trước khi debug trên PLC.

## 2. Xử lý Socket treo & Reconnect trên Siemens
- **Sai lầm phổ biến:** Bật `REQ = TRUE` liên tục hoặc đổi nội dung buffer gửi khi `BUSY = TRUE`.
- **Chuẩn xử lý:**
  - Chốt cứng dữ liệu gửi vào `TX_Buffer` trước khi kích `REQ` cạnh lên.
  - Luôn theo dõi cả `DONE`, `ERROR` và `STATUS` (lưu `LastStatus` khi có lỗi để dễ chẩn đoán — ví dụ `16#7001`/`16#7002` đang bận vs `16#80xx` lỗi kết nối).
  - Khi quá `Watchdog` không nhận được Heartbeat/Status → đóng kết nối có kiểm soát, chờ 2–5s rồi mới mở lại socket.

## 3. Ma trận Interlock theo dòng máy Videojet (Tham khảo chung)
| Nhóm sự cố | CIJ (1580/1880) | TIJ (8520) | Laser | Hành động khuyến nghị |
| :--- | :--- | :--- | :--- | :--- |
| Vật tư sắp hết | Low Ink / Low Makeup | Low Cartridge | — | **Warning:** Báo HMI, lên kế hoạch thay |
| Không sẵn sàng in | Jet Stopped / Flushing / Fault | Cartridge Missing / Fault | Shutter Closed / Interlock Open / Laser Fault | **Fault:** Khóa băng tải & cảnh báo còi/đèn |
| Mất đồng bộ bản tin | Active Msg != Recipe | Active Msg != Recipe | Active Job != Recipe | **Fault:** Khóa chạy cho tới khi xác thực khớp |
| Mất kết nối TCP/PN | Comm Timeout | Comm Timeout | Comm Timeout | **Fault:** Dừng có kiểm soát + tự reconnect |
| Lỗi Print Complete | Đã Trigger nhưng quá hạn chưa in xong | Đã Trigger nhưng không in | Đã Trigger nhưng không bắn tia | **Reject / Fault:** Đánh dấu NG cho sản phẩm đó |

*Ghi chú:* Địa chỉ bit trạng thái và mã lỗi cụ thể phải tra đúng manual firmware của model máy in đang lắp đặt (`[VERIFY ON HARDWARE]`).
