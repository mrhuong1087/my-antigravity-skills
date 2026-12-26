---
name: videojet-laser-ultimate
description: >-
  Use this skill when modifying, building, testing, or troubleshooting the Videojet Laser
  Ultimate Protocol V1.6.6 solution (`D:\VS Code\Laser code\VideojetLaserUltimate.sln`),
  including `VideojetLaser.Protocol`, `VideojetLaser.App`, `VideojetLaser.SelfTest`,
  TXT/CSV code downloading, and `.vjstate.json` checkpoints.
---

# Videojet Laser Ultimate Protocol V1.6.6

Quy trình làm việc chuẩn cho solution `D:\VS Code\Laser code\VideojetLaserUltimate.sln` (`.NET 10`).

## 1. Cấu trúc Solution

- **`VideojetLaser.Protocol`** (`net10.0`, 0 NuGet ngoài):
  - `UltimateErrorCodes.cs` — 36 mã lỗi (General, Database, Command, TCL, XPath).
  - `UltimateProtocolCodec.cs` — Escape/unescape `\;`, tạo lệnh `AddBufferData` (phân cách `<TAB>`), parse `<ACK>/<NAK>` và 6 loại Event.
  - `UltimateLaserClient.cs` — TCP Command Port (`20001`), khóa half-duplex, timeout, retry tự động (kể cả `0002 Interface Busy`), `SetJobAsync(..., verifyAfterSet: true)`.
  - `UltimateEventListener.cs` — Listener nền TCP Event Port (`20003`), tự động reconnect.
  - `CodeFileSource.cs` — Đọc streaming `.txt`/`.csv` kèm checkpoint `<file>.vjstate.json`.
  - `LaserCodeDownloader.cs` — Bơm mã đồng bộ 2 chế độ (`BufferQueue` & `AsyncOneByOne`).
- **`VideojetLaser.App`** (`net10.0-windows` WinForms): Giao diện 1–8 máy Laser và 4 tab kỹ thuật.
- **`VideojetLaser.SelfTest`** (`net10.0` Console): Kiểm thử đầu-cuối với Mock Laser Command + Event Server.

## 2. Quy tắc Giao thức & An toàn

1. **Port & Event (`[VERIFY ON HARDWARE]`):** Command Port mặc định `20001`, Event Port `20003` (cần bật `pushstatechange:1`, `pushmarkingcounterchange:1`, `pushproductcounterchange:1`, `pushmarkresult:1` trong `Setup.txt`).
2. **Escape & Half-Duplex:** Mọi dữ liệu chuỗi đi qua `UltimateProtocolCodec` để escape `\;`. Mọi lệnh trên Command Port phải giữ khóa half-duplex và xử lý retry cho mã `0002 Interface Busy`.
3. **Chọn chế độ bơm mã:**
   - **`BufferQueue` (`AddBufferData`):** Mặc định cho tốc độ cao (`BatchSize=100`, `LowWatermark=100`, `MaxBuffer=200`, `PollInterval=500 ms`).
   - **`AsyncOneByOne` (`SetVarsAsync`):** Dùng khi firmware đời cũ không hỗ trợ `AddBufferData` / `GetRemainingBufferAmount` (`[VERIFY ON HARDWARE]`).
4. **Đồng bộ counter thật:** `Num. of printed/remaining codes` luôn tính theo `MarkingCounter` thật từ máy Laser, không đếm giả theo số byte đã gửi. Tự động gửi `Stop;` khi đủ tổng số mã.
5. **Bảo vệ Checkpoint:** Không xóa/ghi đè `<file>.vjstate.json` khi chưa có xác nhận từ người dùng để tránh in trùng mã.
6. **Lệnh cấu hình chỉ chạy khi `STOP`:** `SetIntensity`, `SetMarkSpeed`, `SetParameterSet`, `SetProductRegistration`, `SetEmissionSource`, trigger modes/delays. Không gọi `SetRTC` lặp lại quá thường xuyên.
7. **Backup-First:** Nhắc sao lưu database/template và `Setup.txt` trước khi thử nghiệm trên máy Laser thật.

## 3. Lệnh Build & Kiểm thử Bắt buộc

Sau mọi chỉnh sửa, chạy tại PowerShell:

```powershell
dotnet build "D:\VS Code\Laser code\VideojetLaserUltimate.sln" -c Release
& "D:\VS Code\Laser code\VideojetLaser.SelfTest\bin\Release\net10.0\VideojetLaser.SelfTest.exe"
```

Chỉ bàn giao khi `dotnet build` thành công với 0 lỗi và `VideojetLaser.SelfTest.exe` kết thúc với exit code `0`.
