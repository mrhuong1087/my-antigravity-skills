---
name: dotnet-workspace-maintainer
description: >-
  Use this skill when maintaining the .NET workspace under `D:\VS Code`
  (`GeminiAssistant`, `VideojetLaserUltimate`, `VideojetMcpServer`, `TiaPortalMcpServer`),
  adding tools to `GeminiAssistant`, resolving stale `obj/` path caches after folder moves,
  auditing hardcoded paths, or checking `.gitignore` and secrets hygiene.
---

# .NET Workspace Maintainer (`D:\VS Code`)

Hướng dẫn bảo trì thống nhất cho 4 dự án .NET trong `D:\VS Code` (không chạm `D:\VS Code\Data`).

## 1. Danh mục Dự án

| Dự án | Đường dẫn | Target Framework | Kiểm thử |
| :--- | :--- | :--- | :--- |
| **GeminiAssistant** | `D:\VS Code\Engineer Project\GeminiAssistant.csproj` | `net8.0` (`Google.GenAI` v2.0.0) | `dotnet build -c Release` |
| **VideojetLaserUltimate** | `D:\VS Code\Laser code\VideojetLaserUltimate.sln` | `net10.0` / `net10.0-windows` | `dotnet build -c Release` + `VideojetLaser.SelfTest.exe` |
| **VideojetMcpServer** | `D:\VS Code\Visua Study 2026\VideojetMcpServer\VideojetMcpServer.csproj` | `net10.0` | `dotnet build -c Release` + `--self-test` |
| **TiaPortalMcpServer** | `D:\VS Code\PLC Program\TiaPortalMcpServer\TiaPortalMcpServer.csproj` | `net48` (`x64`) | `dotnet build -c Release` + `--self-test` |

## 2. Thêm Tool Mới cho `GeminiAssistant`

Chỉnh sửa `D:\VS Code\Engineer Project\Tools.cs`:
1. Khai báo `FunctionDeclaration` mới trong `AssistantTools.GetToolDefinitions()`.
2. Thêm nhánh `case` tương ứng trong `AssistantTools.ExecuteAsync(FunctionCall)`.
3. Giữ ràng buộc an toàn (ví dụ: chặn path traversal với các thao tác file) và không hardcode `GEMINI_API_KEY` (luôn đọc từ `$env:GEMINI_API_KEY`).
4. Build kiểm tra: `dotnet build "D:\VS Code\Engineer Project\GeminiAssistant.csproj" -c Release`.

## 3. Xử lý Cache `obj/` Sau Khi Di Chuyển Thư mục

Nếu gặp lỗi MSBuild/NuGet sau khi đổi đường dẫn dự án (ví dụ: trỏ nhầm `project.assets.json` cũ):
1. Dọn `bin/` và `obj/` trong dự án bị lỗi (tránh đụng `D:\VS Code\Data`).
2. Chạy `dotnet restore` và `dotnet build -c Release` lại từ đầu.

## 4. Quét Đường Dẫn Cứng (Hardcoded Paths Audit)

Chạy PowerShell để rà soát nhanh đường dẫn ổ đĩa cũ trong code/tài liệu:

```powershell
$roots = @("D:\VS Code\Engineer Project", "D:\VS Code\Laser code", "D:\VS Code\Visua Study 2026", "D:\VS Code\PLC Program")
foreach ($r in $roots) {
    Get-ChildItem -Path $r -Recurse -File -ErrorAction SilentlyContinue |
        Where-Object { $_.FullName -notmatch '\\(bin|obj|\.git|\.vs|node_modules)\\' -and $_.Extension -in @('.cs','.csproj','.sln','.json','.md','.txt','.ps1','.bat','.cmd','.config','.xml','.yaml','.yml') } |
        Select-String -Pattern '([A-Za-z]:\\|C:/|D:/|F:/|MRHUONG)' -ErrorAction SilentlyContinue |
        ForEach-Object { "$($_.Path):$($_.LineNumber): $($_.Line.Trim())" }
}
```

## 5. Checklist Vệ sinh Git & Bảo mật

- Xác nhận `.gitignore` loại trừ: `bin/`, `obj/`, `.vs/`, `*.vjstate.json`, và các file dữ liệu mã sản xuất (`.txt`/`.csv`).
- Không commit secret hoặc API key; kiểm tra nhanh bằng `git status -s` trong các thư mục có `.git` (`Engineer Project`, `Laser code`).
