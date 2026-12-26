# my-antigravity-skills

Kho lưu trữ cá nhân các **Agent Skills** cho Google Antigravity / Gemini CLI, tổ chức theo cấu trúc chuẩn để `npx skills` tự động nhận diện và cài đặt.

## Cấu trúc thư mục

```text
my-antigravity-skills/
├── .gitignore
├── README.md
└── skills/
    ├── word-report/                  # SKILL.md, scripts/, assets/
    ├── ui-adaptive-workspace/        # SKILL.md
    ├── ui-apple-clean/               # SKILL.md
    ├── ui-enterprise-dashboard/      # SKILL.md
    ├── siemens-tia-architecture/     # SKILL.md, references/
    ├── printer-videojet-comm/        # SKILL.md, references/
    ├── vision-cognex-sick/           # SKILL.md, references/
    ├── field-root-cause-debug/       # SKILL.md
    ├── videojet-laser-ultimate/      # SKILL.md
    ├── videojet-mcp-ops/             # SKILL.md
    ├── tia-portal-v17-mcp/           # SKILL.md
    └── dotnet-workspace-maintainer/  # SKILL.md
```

## Cách cài đặt & kiểm tra nhanh

Trên Windows nếu PowerShell chặn `npx.ps1` (`ExecutionPolicy`), hãy chạy bằng **Git Bash** (hoặc dùng `npx.cmd` trong PowerShell):

```bash
# Xem danh sách skill trong repo (không cài đặt)
npx skills add mrhuong1087/my-antigravity-skills --list

# Cài toàn bộ skill vào Global
npx skills add mrhuong1087/my-antigravity-skills -g

# Liệt kê Global Skills đã cài trên máy
npx skills list -g
```

## Danh sách 12 Skills

### 1. Tài liệu & Thiết kế UI (4 skills)

| Skill | Mô tả ngắn | Thư mục phụ |
| :--- | :--- | :--- |
| `word-report` | Tạo báo cáo Microsoft Word (`.docx`) tối giản, nhất quán từ template có sẵn. | `scripts/`, `assets/` |
| `ui-adaptive-workspace` | Layout đa khung (multi-pane) thích ứng theo Material Design 3 & Fluent 2. | — |
| `ui-apple-clean` | Layout tối giản, ưu tiên nội dung lấy cảm hứng từ Apple HIG. | — |
| `ui-enterprise-dashboard` | Dashboard mật độ cao theo Ant Design, IBM Carbon & Atlassian Design System. | — |

### 2. Tự động hóa Công nghiệp (4 skills)

| Skill | Mô tả ngắn | Thư mục phụ |
| :--- | :--- | :--- |
| `siemens-tia-architecture` | Thiết kế kiến trúc PLC Siemens S7-1200/S7-1500, SCL/LAD, DB, State Machine, PROFINET. | `references/` |
| `printer-videojet-comm` | Tích hợp máy in Videojet (CIJ 1580/1880, TIJ 8520, Laser) với Siemens PLC qua TCP/PROFINET/Zipher. | `references/` |
| `vision-cognex-sick` | Tích hợp camera/đọc mã Cognex & SICK với Siemens PLC, trigger, OCR/OCV & FIFO Reject. | `references/` |
| `field-root-cause-debug` | Chẩn đoán sự cố dây chuyền công nghiệp 3 lớp (Vật lý/EMC → Mạng/Protocol → Logic/Timing). | — |

### 3. Vận hành Workspace & MCP Server (4 skills)

| Skill | Mô tả ngắn | Thư mục phụ |
| :--- | :--- | :--- |
| `videojet-laser-ultimate` | Phát triển, build & self-test Videojet Laser Ultimate Protocol V1.6.6. | — |
| `videojet-mcp-ops` | Bảo trì, mở rộng & kiểm thử Videojet MCP Server. | — |
| `tia-portal-v17-mcp` | Vận hành & bảo trì TIA Portal V17 Openness MCP Server kèm Safety Gate. | — |
| `dotnet-workspace-maintainer` | Bảo trì tổng thể các dự án `.NET` trong workspace (`GeminiAssistant`, Videojet, TIA Portal). | — |

## Lưu ý

- Nội dung 12 skill được giữ nguyên từ bản gốc trên máy làm việc (một số skill nhóm 3 có chứa đường dẫn/thông số workspace cục bộ để phục vụ tra cứu và đồng bộ cá nhân).
- Không lưu API key, token, mật khẩu hoặc `NOTES.md` trong repository này.
