import os
import sys
import shutil
import subprocess
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn

HEADER_BG_HEX = "F1F5F9"   # Nền xám xanh rất nhạt cho header bảng
BORDER_HEX = "CBD5E1"      # Viền ngang mảnh
PRIMARY_RGB = RGBColor(0x1B, 0x36, 0x5D)


def style_tables(docx_path: str):
    """Hậu xử lý toàn bộ bảng trong file Word cho sắc nét, chuẩn doanh nghiệp."""
    doc = Document(docx_path)

    for table in doc.tables:
        # 1. Cài đặt viền bảng: chỉ giữ viền ngang mảnh, bỏ viền dọc thô
        tblPr = table._tbl.tblPr
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="1B365D"/>'
            f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="1B365D"/>'
            f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
            f'  <w:left w:val="none"/>'
            f'  <w:right w:val="none"/>'
            f'  <w:insideV w:val="none"/>'
            f'</w:tblBorders>'
        )
        old_borders = tblPr.find(qn("w:tblBorders"))
        if old_borders is not None:
            tblPr.remove(old_borders)
        tblPr.append(borders)

        # 2. Padding thoáng cho từng ô (Top/Bottom 100 dxa, Left/Right 140 dxa)
        cell_mar = parse_xml(
            f'<w:tblCellMar {nsdecls("w")}>'
            f'  <w:top w:w="100" w:type="dxa"/>'
            f'  <w:bottom w:w="100" w:type="dxa"/>'
            f'  <w:left w:w="140" w:type="dxa"/>'
            f'  <w:right w:w="140" w:type="dxa"/>'
            f'</w:tblCellMar>'
        )
        old_mar = tblPr.find(qn("w:tblCellMar"))
        if old_mar is not None:
            tblPr.remove(old_mar)
        tblPr.append(cell_mar)

        # 3. Định dạng từng hàng
        for row_idx, row in enumerate(table.rows):
            trPr = row._tr.get_or_add_trPr()
            # Không cho phép 1 hàng bị cắt đôi qua 2 trang
            trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

            if row_idx == 0:
                # Lặp lại dòng tiêu đề nếu bảng dài sang trang sau
                trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
                for cell in row.cells:
                    tcPr = cell._tc.get_or_add_tcPr()
                    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{HEADER_BG_HEX}"/>'))
                    for p in cell.paragraphs:
                        p.paragraph_format.space_after = Pt(0)
                        for run in p.runs:
                            run.bold = True
                            run.font.color.rgb = PRIMARY_RGB
            else:
                for cell in row.cells:
                    for p in cell.paragraphs:
                        p.paragraph_format.space_after = Pt(0)

    doc.save(docx_path)


def main():
    if len(sys.argv) < 3:
        print("Cách dùng: python build_report.py <input.md> <output.docx>")
        sys.exit(1)

    input_md = sys.argv[1]
    output_docx = sys.argv[2]

    if not shutil.which("pandoc"):
        print("[LỖI] Chưa cài đặt Pandoc. Hãy cài bằng: winget install JohnMacFarlane.Pandoc")
        sys.exit(1)

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ref_docx = os.path.join(base_dir, "assets", "reference.docx")

    if not os.path.exists(ref_docx):
        print(f"[LỖI] Không tìm thấy template tại {ref_docx}. Hãy chạy create_reference.py trước.")
        sys.exit(1)

    cmd = [
        "pandoc",
        input_md,
        "-o", output_docx,
        f"--reference-doc={ref_docx}",
        "--from=markdown+pipe_tables+yaml_metadata_block"
    ]

    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        print("[LỖI PANDOC]:", result.stderr)
        sys.exit(1)

    style_tables(output_docx)
    print(f"[OK] Đã xuất báo cáo chuẩn tại: {output_docx}")


if __name__ == "__main__":
    main()