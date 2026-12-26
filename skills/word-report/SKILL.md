---
name: word-report
description: Tạo báo cáo chuyên nghiệp định dạng Microsoft Word (.docx) theo phong cách tối giản, nhất quán từ template có sẵn và triệt tiêu lỗi "AI Slop". Dùng khi người dùng yêu cầu viết báo cáo, biên bản, đề xuất hoặc xuất file Word.
---

# Quy trình tạo báo cáo Word chuẩn (Template-First)

## 1. Nguyên tắc cốt lõi (Anti-Slop Rules)

TUYỆT ĐỐI tuân thủ các quy tắc sau để văn bản không bị mang chất "AI Slop":

- **Không tự ý định dạng màu sắc/font:** Mọi font chữ, cỡ chữ, màu Heading và style bảng đều được khóa cứng trong `assets/reference.docx` và `scripts/build_report.py`. Không chèn HTML inline (`<span style=...>`) vào Markdown.
- **Cấm Emoji & ký tự trang trí:** Không dùng emoji (🚀, ✅, 💡, 📊...) trong báo cáo chuyên nghiệp.
- **Cấu trúc sắc gọn:**
  - Chỉ dùng tối đa 3 cấp tiêu đề (`#`, `##`, `###`).
  - Danh sách gạch đầu dòng không lồng quá 2 cấp.
  - Mỗi đoạn văn không quá 4-5 dòng; tách ý rõ ràng.
- **Văn phong trực diện:** Bỏ các câu mở đầu sáo rỗng ("Trong bối cảnh hiện nay...", "Dưới đây là báo cáo chi tiết..."). Đi thẳng vào số liệu, hiện trạng, nguyên nhân và đề xuất.
- **Bảng biểu sạch:** Dùng bảng Markdown cho dữ liệu so sánh, tiến độ, thông số kỹ thuật hoặc ngân sách. Tiêu đề cột ngắn gọn, thống nhất đơn vị.

## 2. Quy trình thực hiện (Bắt buộc)

1. **Kiểm tra Template:**
   - Kiểm tra xem `%USERPROFILE%\.gemini\config\skills\word-report\assets\reference.docx` đã tồn tại chưa.
   - Nếu chưa có, chạy lệnh:
     ```bash
     python "$env:USERPROFILE\.gemini\config\skills\word-report\scripts\build_report.py" draft_report.md output_report.docx
     ```

2. **Soạn nội dung Markdown sạch:**
   - Tạo file tạm (ví dụ: `draft_report.md`) với YAML frontmatter ở đầu file để tự động điền tiêu đề báo cáo:
     ```markdown
     ---
     title: "TÊN BÁO CÁO VIẾT HOA HOẶC IN ĐẬM"
     subtitle: "Phụ đề hoặc phạm vi báo cáo (nếu có)"
     author: "Người lập báo cáo"
     date: "DD/MM/YYYY"
     ---
     ```
   - Viết toàn bộ nội dung báo cáo bằng Markdown chuẩn (Heading 1 cho các phần lớn, Heading 2 cho mục con, bảng Markdown chuẩn).

3. **Biên dịch sang Word (.docx):**
   - Chạy script build để áp template và tự động căn chỉnh bảng biểu:
     ```bash
     python .agent/skills/word-report/scripts/build_report.py draft_report.md output_report.docx
     ```

4. **Kiểm tra & bàn giao:**
   - Xóa file tạm `draft_report.md` nếu người dùng không yêu cầu giữ lại.
   - Báo đường dẫn file `.docx` đã xuất cho người dùng.

## 3. Tái sử dụng & Tùy biến giao diện

- Khi người dùng muốn đổi font, thêm Logo công ty, đổi Header/Footer hoặc đổi màu chủ đạo cho **tất cả các báo cáo sau này**, chỉ cần chỉnh sửa trực tiếp file `assets/reference.docx` bằng Microsoft Word rồi lưu đè lại. Không sửa code trừ khi cần đổi style bảng biểu.
