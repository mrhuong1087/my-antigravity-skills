# Tham khảo Handshake & FIFO Reject (Cognex / SICK)

## 1. Luồng Handshake chuẩn qua PROFINET IO
| Bước | PLC → Camera (Output) | Camera → PLC (Input) | Lưu ý kỹ thuật |
| :--- | :--- | :--- | :--- |
| 1 | `Trigger Enable = 1` | `Online = 1`, `Trigger Ready = 1` | Không phát trigger khi `Trigger Ready = 0` |
| 2 | `Trigger = 1` (Rising Edge) | — | Dùng xung rõ ràng, không quá ngắn dưới 1 chu kỳ RPI |
| 3 | — | `Trigger Ack = 1` | Có `TON` timeout; quá hạn thì tính `Missed Trigger` |
| 4 | `Trigger = 0` | — | Reset cờ trigger sau khi có Ack |
| 5 | — | `Results Available / Inspection Complete = 1` | Chỉ đọc vùng User Data tại đúng thời điểm này |
| 6 | `Results Ack / Clear = 1` | — | Xác nhận PLC đã đọc xong để camera sẵn sàng nhả bộ đệm |
| 7 | `Results Ack = 0` | `Results Available = 0` | Hoàn tất chu kỳ, sẵn sàng cho sản phẩm kế tiếp |

*Lưu ý:* Tên bit chính xác và địa chỉ byte có thể khác nhau theo từng firmware/GSDML (Cognex In-Sight Spreadsheet/EasyBuilder vs DataMan vs SICK Inspector/Lector). Luôn đối chiếu trực tiếp file GSDML & tài liệu thiết bị thật (`[VERIFY ON HARDWARE]`).

## 2. Bẫy Byte-Swap & Đọc kết quả trên Siemens S7
- Vùng **User Data / Inspection Results** gửi từ Cognex/SICK chứa chuỗi ASCII hoặc số `DInt`/`Real` thường gặp tình trạng đảo byte trong từng Word/DWord khi map vào vùng nhớ Big-Endian của Siemens.
- **Cách kiểm chứng nhanh:** Cho camera gửi chuỗi cố định `"ABCD"` và số nguyên `1234` → quan sát Watch Table ở dạng `Hex` trước khi viết hàm chuyển đổi.
- **Bẫy đọc nhầm kết quả cũ:** Nếu không kiểm tra tăng **Inspection ID / Result Counter** hoặc cờ **Results Valid**, khi camera xử lý chậm, PLC rất dễ đọc lại kết quả `PASS` của sản phẩm trước cho sản phẩm hiện tại (lọt hàng lỗi nghiêm trọng).

## 3. Tình huống biên bắt buộc phải xử lý trong FIFO Reject
1. **Chiều dài mảng FIFO (Array Size):** Tính theo `(Số sản phẩm tối đa giữa Camera và Reject) + hệ số dự phòng`, kiểm tra tràn mảng (`Head`/`Tail` wrap-around) hoặc dùng chỉ số quét vòng an toàn.
2. **Dừng băng tải / E-Stop giữa chừng:**
   - Khi băng tải dừng bình thường: giữ nguyên vị trí Encoder và dữ liệu FIFO (không reset mảng) để tiếp tục đá đúng khi chạy lại.
   - Khi nhấn **E-Stop** hoặc công nhân lấy hàng ra khỏi băng tải: bắt buộc có cảnh báo HMI hoặc chế độ **Purge/Flush** (đá sạch hoặc dừng kiểm tra thủ công) vì dữ liệu FIFO có thể đã lệch thực tế.
3. **Trượt xung Encoder / Kẹt sản phẩm:** So sánh thời gian/xung thực tế giữa 2 cảm biến để phát hiện mất xung hoặc sản phẩm bị dồn cục.
4. **Cảm biến xác nhận Reject (Confirm Sensor):** Nếu PLC đã phát lệnh đá sản phẩm NG nhưng sau khoảng trễ ngắn không thấy cảm biến xác nhận đi qua thùng phế phẩm → dừng băng tải và báo lỗi `REJECT VERIFICATION FAIL`.
