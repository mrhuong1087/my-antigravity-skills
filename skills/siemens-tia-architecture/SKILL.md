---
name: siemens-tia-architecture
description: >-
  Use this skill when designing, structuring, writing, or reviewing Siemens S7-1200 or S7-1500
  TIA Portal programs, SCL/LAD logic, Optimized vs Non-Optimized DBs, State Machines,
  PROFINET IO mapping, or diagnostic organization blocks (OB82, OB86, OB121).
---

# Kiến trúc Siemens TIA Portal (S7-1200 / S7-1500)

Áp dụng quy trình 4 bước này cho mọi yêu cầu thiết kế, lập trình hoặc rà soát chương trình PLC Siemens. Xem chi tiết quy ước và bảng tra cứu tại [SCL & Diagnostics Reference](./references/scl-and-diagnostics.md).

## Bước 1: Chốt thông số nền tảng (Không đoán mò)
Trước khi viết code, xác định rõ (nếu thiếu thì hỏi kỹ sư):
- **Dòng CPU & Firmware:** S7-1200 hay S7-1500 (khác biệt lớn về dung lượng bộ nhớ, số kết nối TCP, hỗ trợ `Motion`/`Trace`, và hiệu năng chuỗi/Struct).
- **Phiên bản TIA Portal:** Ví dụ V15.1 / V16 / V17 / V18 (tránh đề xuất lệnh hoặc tính năng không tồn tại ở phiên bản cũ hơn).
- **Kiến trúc DB:**
  - Mặc định dùng **Optimized Block Access** cho logic nội bộ (truy xuất nhanh hơn, an toàn kiểu dữ liệu).
  - Chỉ dùng **Non-Optimized (Standard)** hoặc **`Serialize`/`Deserialize`** khi giao tiếp với hệ thống yêu cầu offset byte cố định (Modbus TCP, HMI/SCADA đời cũ, hoặc buffer truyền thông raw).

## Bước 2: Thiết kế State Machine chuẩn
- Tổ chức logic điều khiển theo mô hình máy trạng thái `CASE #stat_State OF` bằng SCL (tương thích tư duy PackML/Grafcet):
  `0: IDLE` → `10: INIT/HOME` → `20: READY` → `30: RUNNING` → `90: FAULT` → `100: RESET/RECOVERY`.
- **Lý do:** Tránh dùng `Set/Reset` (SR/RS) rải rác qua nhiều network gây kẹt trạng thái hoặc xung đột (race condition) khi dừng khẩn cấp.
- Mọi bước chờ phản hồi ngoại vi (sensor, xy-lanh, camera, máy in) phải đi kèm **`TON` timeout** chuyển sang trạng thái lỗi `90: FAULT` kèm mã `q_FaultID` rõ ràng.

## Bước 3: Chẩn đoán hệ thống & PROFINET IO
- Đảm bảo thiết kế đề cập các OB lỗi để CPU không chuyển sang `STOP` ngoài ý muốn khi đứt cáp/lỗi module (trừ trường hợp Safety yêu cầu dừng cứng):
  - `OB82` (Diagnostic Interrupt), `OB86` (Rack/Station Failure — rớt PROFINET device), `OB121` (Programming Error — chỉ dùng khi debug hoặc có cảnh báo rõ, tránh che giấu lỗi code).
- Dùng `DeviceStates` / `ModuleStates` để báo chính xác trạm PROFINET nào (Camera Cognex, SICK, Remote I/O, Biến tần) đang mất kết nối lên HMI.
- Kiểm tra **Endianness** khi giải mã dữ liệu từ thiết bị thứ 3 (dùng `SWAP` hoặc ghép byte tường minh).

## Bước 4: Định dạng đầu ra bắt buộc
Khi hoàn thành thiết kế hoặc khối code, trình bày đủ 4 phần:
1. **Architecture & State Flow:** Sơ đồ khối/trạng thái ngắn gọn và giải thích lý do chọn kiến trúc.
2. **DB / I-O Mapping Table:** Tên biến, Data Type, Offset (nếu Non-Optimized), Endianness và chú thích `[VERIFY ON HARDWARE]` với địa chỉ thực tế.
3. **Code SCL chuẩn IEC 61131-3:** Có tiền tố chuẩn (`i_`, `q_`, `iq_`, `stat_`, `temp_`), tách rõ phần Input/State/Output/Fault.
4. **Watch Table & Commissioning Checklist:** Danh sách biến cần theo dõi online và kịch bản test (bình thường, timeout, mất kết nối PROFINET, E-Stop recovery).
