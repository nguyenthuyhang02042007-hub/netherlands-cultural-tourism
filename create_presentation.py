from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(23, 62, 78)
ORANGE = RGBColor(239, 106, 67)
YELLOW = RGBColor(245, 201, 75)
PEACH = RGBColor(247, 230, 212)
WHITE = RGBColor(255, 255, 255)
INK = RGBColor(23, 38, 43)

def title_slide(title, subtitle, n):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid(); bg.fore_color.rgb = NAVY
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(.5), Inches(.5), Inches(12.333), Inches(6.5))
    shape.fill.solid(); shape.fill.fore_color.rgb = PEACH
    shape.line.color.rgb = YELLOW
    tb = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(11), Inches(2.5))
    p = tb.text_frame.paragraphs[0]; p.text = title; p.font.size = Pt(48); p.font.bold = True; p.font.name = "Georgia"; p.font.color.rgb = ORANGE
    st = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(11), Inches(1.2))
    p = st.text_frame.paragraphs[0]; p.text = subtitle; p.font.size = Pt(24); p.font.name = "Arial"; p.font.color.rgb = INK
    foot = slide.shapes.add_textbox(Inches(11.7), Inches(6.7), Inches(.8), Inches(.3))
    p = foot.text_frame.paragraphs[0]; p.text = str(n); p.font.size=Pt(12); p.font.color.rgb=NAVY

def content_slide(title, bullets, n, accent=ORANGE):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid(); bg.fore_color.rgb = PEACH
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(.18), Inches(7.5))
    bar.fill.solid(); bar.fill.fore_color.rgb = accent; bar.line.fill.background()
    tb = slide.shapes.add_textbox(Inches(.8), Inches(.55), Inches(11.8), Inches(.8))
    p = tb.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(34); p.font.bold=True; p.font.name="Georgia"; p.font.color.rgb=NAVY
    cb = slide.shapes.add_textbox(Inches(.9), Inches(1.65), Inches(11.4), Inches(4.8))
    tf = cb.text_frame
    for i, text in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = text
        p.font.size = Pt(21); p.font.name="Arial"; p.font.color.rgb=INK
        p.space_after = Pt(16)
    foot = slide.shapes.add_textbox(Inches(12), Inches(6.9), Inches(.6), Inches(.3))
    p=foot.text_frame.paragraphs[0]; p.text=str(n); p.font.size=Pt(12); p.font.color.rgb=NAVY

title_slide("HÀ LAN — KHÁM PHÁ VĂN HÓA", "Dự án du lịch đa ngôn ngữ | Việt • 英文 • 繁體中文", 1)
content_slide("Vì sao chọn Hà Lan?", [
    "Di sản có cấu trúc: kênh đào, cối xay gió, nghệ thuật và lịch sử thương mại.",
    "Tư duy thiết kế sáng tạo: Delftware, kiến trúc, xe đạp và đô thị bền vững.",
    "Dễ hình dung bằng infographic, bản đồ và trải nghiệm tương tác.",
    "Màu sắc nhận diện mạnh: cam Hà Lan, xanh Delft, vàng tulip."
], 2)
content_slide("Tổng quan lịch sử", [
    "1581 — Các tỉnh hình thành Cộng hòa Hà Lan.",
    "1602 — Công ty Đông Ấn làm Amsterdam thành trung tâm thương mại.",
    "Thế kỷ 20–21 — Phục hồi, đổi mới và phát triển chống nước.",
    "Hà Lan ngày nay — quốc gia sáng tạo, thân thiện xe đạp và du lịch."
], 3)
content_slide("Điểm nổi bật", [
    "Amsterdam: kênh đào, bảo tàng, khu phố cổ.",
    "Keukenhof: hoa tulip rực rỡ theo mùa.",
    "Kinderdijk: di sản cối xay gió UNESCO.",
    "Delft & Gouda: gốm, phô mai và thủ công truyền thống."
], 4)
content_slide("Ẩm thực & thủ công mỹ nghệ", [
    "Stroopwafel — bánh waffle kẹp caramel.",
    "Gouda — phô mai được ưa chuộng toàn cầu.",
    "Delftware — gốm men xanh trắng.",
    "Klompen — giày gỗ truyền thống."
], 5)
content_slide("Hệ thống website", [
    "10 khu vực: Trang chủ, Lịch sử, Điểm nổi bật, Ẩm thực, Thư viện ảnh.",
    "Áp phích, Video, Trò chơi, Tham quan, Bản đồ, Trình bày.",
    "Chuyển đổi ba ngôn ngữ: Việt — Anh — Trung phồn thể.",
    "Nhạc nền Web Audio, 2 trò chơi tương tác và phụ đề video."
], 6)
content_slide("Công cụ AI & cách ứng dụng", [
    "Claude: tạo cấu trúc và triển khai website.",
    "ChatGPT: lên ý tưởng prompt và tạo/điều chỉnh hình ảnh.",
    "UtilLab: giọng nói, lồng tiếng và tạo phụ đề.",
    "GitHub: quản lý mã nguồn và đăng tải công khai.",
    "Python: tạo tự động file trình bày PowerPoint."
], 7)
content_slide("Vận dụng kiến thức môn AI", [
    "Prompt engineering: đặt mục tiêu, ngữ cảnh, định dạng và ràng buộc.",
    "Tạo nội dung đa phương thức: văn bản, hình ảnh, âm thanh và video.",
    "Tư duy thuật toán: trò chơi ghép đôi và quiz.",
    "Thiết kế tương tác: ngôn ngữ, điều hướng, phản hồi người dùng.",
    "Kiểm tra kết quả AI: độ chính xác, nhất quán và bản quyền."
], 8)
content_slide("Prompt đã sử dụng", [
    "Website: “Thiết kế website du lịch văn hóa Hà Lan, responsive, ba ngôn ngữ...”",
    "Hình ảnh: “Phong cách minh họa vector, màu Delft blue và orange, tỉ lệ poster 3:4...”",
    "Video: “Kịch bản 60 giây, 5–7 giây/cảnh, giọng ấm, phụ đề ba ngôn ngữ...”",
    "Trò chơi: “Tạo ghép đôi và quiz bằng JavaScript, bám văn hóa, phản hồi ngay...”"
], 9)
title_slide("Kết luận", "Hà Lan không chỉ được xem — mà được khám phá bằng âm thanh, hình ảnh và tương tác.", 10)

output = "presentation/Ha-Lan-Van-Hoa.pptx"
prs.save(output)
print(output)
