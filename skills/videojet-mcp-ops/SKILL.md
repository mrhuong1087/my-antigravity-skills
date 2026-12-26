---
name: videojet-mcp-ops
description: >-
  Use this skill when maintaining, extending, building, testing, or reconfiguring the
  Videojet MCP Server (`D:\VS Code\Visua Study 2026\VideojetMcpServer`) and its
  registration in `C:\Users\MRHUONG\.gemini\config\mcp_config.json`.
---

# Videojet MCP Server Operations

Quy trình chuẩn để phát triển, kiểm thử và phát hành `VideojetMcpServer` (`.NET 10`, MCP over `stdio`, 0 NuGet ngoài).

## 1. Tóm tắt Giao thức (`STX/ETX`)

- **Khung lệnh:** `[STX=0x02][TYPE][DATA...][ETX=0x03]` (không có Checksum/CRC trong `Client\Form1.cs` gốc).
- **Cấu hình mặc định (`[VERIFY ON HARDWARE]`):** Host `192.168.100.2`, Port `3100`, Timeout `3000 ms`.
- **`padTo200Bytes` / `VIDEOJET_PAD_200`:** Mặc định `false` (gửi khung sạch không kèm byte `0x00` thừa). Chỉ bật `true` nếu firmware máy thật bắt buộc đệm 200 byte.
- **Xác thực chọn bản tin:** Lệnh `M` (`videojet_select_message`) hỗ trợ `verifyAfterSelect=true` để hỏi lại bằng `Q`.
- **Giao tiếp an toàn:** Luôn giữ half-duplex lock (`SemaphoreSlim`), timeout rõ ràng, retry có giới hạn và đọc stream theo delimiter `ETX`/`ACK`/`NAK`.

## 2. Khóa An toàn (Safety Gate)

- Luôn test khung lệnh bằng `dryRun=true` trước khi gửi xuống máy thật.
- Các lệnh nguy hiểm bắt buộc yêu cầu `confirm=true`:
  - `C` (`videojet_delete_message`)
  - `O2` (`videojet_turn_print_off`)
  - `K` (`videojet_stop_jet`)
  - `RA` (`videojet_reset_print_count`)
  - `RB` (`videojet_reset_product_count`)

## 3. Checklist Thêm MCP Tool Mới

1. **`VideojetProtocol.cs`:** Định nghĩa builder/validator cho khung lệnh mới (chặn chuỗi rỗng, sai độ dài hoặc sai định dạng ngày/giờ trước khi gửi).
2. **`McpServer.cs`:** Đăng ký schema tool, gắn cờ `dryRun` (hoặc `confirm=true` nếu là lệnh nguy hiểm/dừng in), và ánh xạ tới `VideojetTcpClient`.
3. **`SelfTest.cs`:** Thêm test case kiểm tra encoding, validation lỗi và round-trip mock response.
4. **`README.md`:** Cập nhật bảng Protocol Frame Table (dùng đường dẫn `D:\VS Code\Visua Study 2026\VideojetMcpServer`).

## 4. Pipeline Phát hành & Kiểm tra Bắt buộc

Chạy đủ 3 bước sau mọi thay đổi:

```powershell
dotnet build "D:\VS Code\Visua Study 2026\VideojetMcpServer\VideojetMcpServer.csproj" -c Release
& "D:\VS Code\Visua Study 2026\VideojetMcpServer\bin\Release\net10.0\VideojetMcpServer.exe" --self-test
```

Sau đó xác minh đường dẫn `mcpServers.videojet.command` trong `C:\Users\MRHUONG\.gemini\config\mcp_config.json` khớp chính xác với binary `Release` vừa build:

```powershell
$cfg = Get-Content "C:\Users\MRHUONG\.gemini\config\mcp_config.json" -Raw | ConvertFrom-Json
$cmd = $cfg.mcpServers.videojet.command
Write-Host "Command: $cmd | Exists: $(Test-Path $cmd)"
```
