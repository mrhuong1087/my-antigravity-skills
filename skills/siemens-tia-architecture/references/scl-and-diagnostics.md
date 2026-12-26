# Tham khảo SCL & Chẩn đoán Siemens TIA Portal

## 1. Quy ước đặt tên (Naming Convention)
| Vùng khai báo | Tiền tố | Ví dụ | Ghi chú |
| :--- | :--- | :--- | :--- |
| Input của FB/FC | `i_` | `i_Enable`, `i_TrigSensor` | Không ghi đè bên trong khối |
| Output của FB/FC | `q_` | `q_Done`, `q_FaultID` | Chỉ gán 1 nơi cuối chu kỳ nếu cần tránh glitch |
| InOut của FB/FC | `iq_` | `iq_FifoBuffer` | Truyền tham chiếu cho Array/UDT lớn |
| Static của FB | `stat_` | `stat_State`, `stat_TmrAck` | Giữ giá trị giữa các chu kỳ quét |
| Temp của FB/FC | `temp_` | `temp_Idx`, `temp_Len` | Luôn khởi tạo trước khi đọc |
| Constant | `C_` | `C_MAX_RETRY` | Dùng `CONSTANT` thay vì magic number |

## 2. Khác biệt chính S7-1200 vs S7-1500
- **Cổng truyền thông & Hiệu năng:** S7-1500 có CPU mạnh hơn, hỗ trợ `Trace` tốc độ cao hơn, số lượng tài nguyên kết nối OUC/PROFINET lớn hơn và phù hợp cho hệ thống nhiều camera + máy in tốc độ cao.
- **Vùng nhớ Retentive:** Không lạm dụng `Retain` cho toàn bộ DB trạng thái truyền thông (có thể làm kẹt cờ `Busy` cũ sau khi mất điện). Chỉ retain các thông số cài đặt (Recipe, Counter tổng, Offset cơ khí).
- **Truy cập UDT:** Luôn nhóm tín hiệu thiết bị (ví dụ `udt_VisionCtrl`, `udt_PrinterStatus`) để tái sử dụng Multi-Instance FB sạch sẽ.

## 3. Endianness & Chuyển đổi kiểu dữ liệu
- Siemens S7 lưu số nguyên nhiều byte theo **Big-Endian** (Byte cao ở địa chỉ thấp hơn).
- Nhiều thiết bị Cognex/SICK/Modbus gửi dữ liệu dạng **Little-Endian** hoặc yêu cầu đảo byte trong Word/DWord.
- **Giải pháp an toàn:**
  - Dùng `SWAP` cho `Word`/`DWord` khi đảo byte tường minh.
  - Dùng `Serialize` / `Deserialize` để đóng/mở gói tin byte stream trên Optimized DB thay vì mẹo con trỏ dễ hỏng.
  - Nếu dùng `AT` overlay: chỉ khả dụng ở Non-Optimized DB (hoặc biến có cài đặt `Set in IDB` phù hợp).

## 4. Bảng Diagnostic OBs thường dùng
| OB | Sự kiện kích hoạt | Ứng dụng thực tế | Lưu ý an toàn |
| :--- | :--- | :--- | :--- |
| `OB82` | Diagnostic Interrupt | Lỗi module analog/digital, đứt dây, mất nguồn phụ | Ghi log Diagnostic Buffer và kích hoạt cảnh báo HMI |
| `OB86` | Rack / Station Failure | Đứt cáp PROFINET tới Cognex/SICK/Videojet/ET200 | Kết hợp `DeviceStates` để khóa chạy máy hoặc chuyển Fail-Safe |
| `OB121` | Programming Error | Truy cập sai chỉ số Array, chia cho 0 | **Không để trống im lặng** — luôn phát Alarm nghiêm trọng để tránh che giấu bug |
| `OB122` | I/O Access Error | Đọc/ghi địa chỉ `%I`/`%Q` không còn tồn tại | Kiểm tra lại cấu hình phần cứng & GSDML |

## 5. Bẫy phổ biến cần tránh
- Khởi tạo biến `temp_` không đầy đủ khiến giá trị rác xuất hiện ngẫu nhiên.
- Gọi `TSEND_C` / `TRCV_C` trong một chu kỳ đơn lẻ (`1-shot`) mà không giữ khối được quét liên tục.
- Chạy song song nhiều lệnh `Set`/`Reset` vào cùng một bit điều khiển băng tải hoặc xy-lanh reject.
