import os
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

# Bảng màu khóa cứng (Minimal Corporate)
PRIMARY_HEX = "1B365D"   # Xanh Navy đậm
TEXT_HEX = "222222"      # Đen dịu mắt
MUTED_HEX = "64748B"     # Xám phụ đề / Header / Footer
BORDER_HEX = "CBD5E1"    # Viền mảnh

PRIMARY_RGB = RGBColor(0x1B, 0x36, 0x5D)
TEXT_RGB = RGBColor(0x22, 0x22, 0x22)
MUTED_RGB = RGBColor(0x64, 0x74, 0x8B)
FONT_NAME = "Segoe UI"   # Hỗ trợ tiếng Việt đẹp, có sẵn trên Windows


def set_paragraph_bottom_border(style, color_hex: str, size: str = "6"):
    """Thêm đường kẻ ngang toàn dòng dưới Heading 1."""
    pPr = style.element.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'  <w:bottom w:val="single" w:sz="{size}" w:space="4" w:color="{color_hex}"/>'
        f'</w:pBdr>'
    )
    pPr.append(pBdr)


def set_font(style, name: str, size_pt: float, bold: bool = False, color: RGBColor = TEXT_RGB):
    style.font.name = name
    style.font.size = Pt(size_pt)
    style.font.bold = bold
    style.font.color.rgb = color
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)
    rFonts.set(qn("w:cs"), name)


def build_reference_docx(output_path: str):
    doc = Document()

    # 1. Cài đặt khổ giấy A4 & lề chuẩn văn bản hành chính/kỹ thuật
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.0)

    # 2. Style: Normal
    normal = doc.styles["Normal"]
    set_font(normal, FONT_NAME, 10.5, bold=False, color=TEXT_RGB)
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.space_before = Pt(0)

    # 3. Style: Title & Subtitle (Pandoc map từ YAML frontmatter)
    title = doc.styles["Title"]
    set_font(title, FONT_NAME, 20, bold=True, color=PRIMARY_RGB)
    title.paragraph_format.space_before = Pt(0)
    title.paragraph_format.space_after = Pt(4)

    subtitle = doc.styles["Subtitle"]
    set_font(subtitle, FONT_NAME, 12, bold=False, color=MUTED_RGB)
    subtitle.paragraph_format.space_after = Pt(14)

    # 4. Style: Heading 1, 2, 3
    h1 = doc.styles["Heading 1"]
    set_font(h1, FONT_NAME, 14, bold=True, color=PRIMARY_RGB)
    h1.paragraph_format.space_before = Pt(16)
    h1.paragraph_format.space_after = Pt(6)
    h1.paragraph_format.keep_with_next = True
    set_paragraph_bottom_border(h1, PRIMARY_HEX, size="6")

    h2 = doc.styles["Heading 2"]
    set_font(h2, FONT_NAME, 12, bold=True, color=PRIMARY_RGB)
    h2.paragraph_format.space_before = Pt(12)
    h2.paragraph_format.space_after = Pt(4)
    h2.paragraph_format.keep_with_next = True

    h3 = doc.styles["Heading 3"]
    set_font(h3, FONT_NAME, 10.5, bold=True, color=TEXT_RGB)
    h3.paragraph_format.space_before = Pt(8)
    h3.paragraph_format.space_after = Pt(2)
    h3.paragraph_format.keep_with_next = True

    # 5. Header & Footer tối giản
    header_p = section.header.paragraphs[0]
    header_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run_h = header_p.add_run("BÁO CÁO KỸ THUẬT / NỘI BỘ")
    run_h.font.name = FONT_NAME
    run_h.font.size = Pt(8.5)
    run_h.font.color.rgb = MUTED_RGB

    footer_p = section.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run_f = footer_p.add_run("Tài liệu lưu hành nội bộ")
    run_f.font.name = FONT_NAME
    run_f.font.size = Pt(8.5)
    run_f.font.color.rgb = MUTED_RGB

    # Tạo thư mục assets nếu chưa có
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    doc.save(output_path)
    print(f"[OK] Đã tạo template chuẩn tại: {output_path}")


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_file = os.path.join(base_dir, "assets", "reference.docx")
    build_reference_docx(out_file)