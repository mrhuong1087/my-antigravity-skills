---
name: tia-portal-v17-mcp
description: >-
  Use this skill when building, maintaining, configuring, or operating the TIA Portal V17
  Openness MCP Server (`D:\VS Code\PLC Program\TiaPortalMcpServer`) to automate Siemens
  S7-1200/S7-1500 projects, SCL/XML import-export, backups, and compilation.
---

# TIA Portal V17 Openness MCP Operations

Quy trình chuẩn tích hợp **kiến trúc Siemens TIA Portal** (`siemens-tia-architecture`) với **Safety Gate của workspace `D:\VS Code`** khi điều khiển TIA Portal V17 qua MCP Server (`tia-portal`).

## 1. Kiến trúc & Ràng buộc Openness V17

- **Đường dẫn SDK mặc định (`[VERIFY ON HARDWARE]`):** `C:\Program Files\Siemens\Automation\Portal V17\PublicAPI\V17\Siemens.Engineering.dll` (V17.0.0.0).
- **Target Framework:** `net48` (`x64`, `Prefer32Bit=false`), **không** copy `Siemens.Engineering.dll` vào `bin/` (`<Private>false</Private>`).
- **Dynamic AssemblyResolve:** `TiaOpennessResolver.Initialize()` phải chạy trước khi bất kỳ kiểu `Siemens.Engineering.*` nào được JIT-compile.
- **STA Thread:** Mọi API Openness bắt buộc đi qua `TiaStaDispatcher` (`ApartmentState.STA`).
- **Quyền Windows:** User chạy MCP phải nằm trong nhóm local `Siemens TIA Openness` (cần quyền Admin để thêm, sau đó đăng xuất/đăng nhập lại) và chấp nhận hộp thoại **Openness Firewall** lần đầu tiên.

## 2. Quy trình Tích hợp & An toàn (Backup-First + Safety Gates)

1. **Kiểm tra môi trường:** Gọi `tia_check_environment` để xác nhận DLL V17, x64 và nhóm `Siemens TIA Openness`.
2. **Kết nối phiên:** Gọi `tia_list_processes` → ưu tiên `tia_attach` vào TIA Portal đang mở (hoặc `tia_launch` nếu chưa mở).
3. **Backup-First (Bắt buộc trước mọi sửa đổi):**
   - Gọi `tia_archive_project` để xuất `.zap17` (`mode="Compressed"`).
4. **Rà soát kiến trúc (theo `siemens-tia-architecture`):**
   - Dùng `tia_list_devices`, `tia_list_blocks`, `tia_list_tags_and_types` để kiểm tra Optimized vs Standard DB (`memoryLayout`), ngôn ngữ (`SCL`/`LAD`), và `isConsistent`.
5. **Thay đổi có kiểm soát (`dryRun` → `confirm`):**
   - Luôn chạy `dryRun=true` trước khi gọi thật.
   - Các tool bắt buộc `confirm=true`: `tia_save_project`, `tia_close_project`, `tia_disconnect` (khi đóng instance do MCP launch), `tia_import_xml` (`overrideExisting=true`), và `tia_import_scl_source` (`overrideExisting=true`).
   - Ưu tiên `tia_import_scl_source` cho State Machine (`CASE OF`), xử lý chuỗi, FIFO/Shift Register; giữ `GenerateBlockOption.KeepOnError` để không mất code khi debug.
6. **Compile & Verify:**
   - Gọi `tia_compile` (`scope="software"` hoặc `"both"`), đọc danh sách errors/warnings đã flatten trước khi lưu (`tia_save_project` với `confirm=true`).

## 3. Pipeline Build & Self-Test Bắt buộc

Sau mọi thay đổi tại `TiaPortalMcpServer`:

```powershell
dotnet build "D:\VS Code\PLC Program\TiaPortalMcpServer\TiaPortalMcpServer.csproj" -c Release
& "D:\VS Code\PLC Program\TiaPortalMcpServer\bin\Release\net48\TiaPortalMcpServer.exe" --self-test
```

Xác nhận:
- `Siemens.Engineering.dll` **không** tồn tại trong `bin\Release\net48\`.
- `C:\Users\MRHUONG\.gemini\config\mcp_config.json` trỏ đúng `mcpServers.tia-portal.command` tới binary `Release`.
