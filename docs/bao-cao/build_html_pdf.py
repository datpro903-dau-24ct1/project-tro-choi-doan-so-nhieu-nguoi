# -*- coding: utf-8 -*-
"""
Script biên dịch Báo cáo Bài tập lớn Lập trình Java nâng cao (AJP20101) ra HTML và PDF.
Cấu trúc 5 chương (số lẻ), tiêu đề đen in đậm, có Danh mục hình ảnh, Danh mục bảng,
mô tả tổng quát dưới từng bảng/hình, công thức & chú thích thuật toán,
và tài liệu tham khảo chi tiết theo từng chức năng F01-F21.
"""

import os
import re
import subprocess
import base64

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DOCS_DIR = os.path.join(BASE_DIR, "docs", "bao-cao")
FIGS_DIR = os.path.join(DOCS_DIR, "figs")


def get_img_base64(filename):
    p = os.path.join(FIGS_DIR, filename)
    if os.path.exists(p):
        with open(p, "rb") as f:
            return "data:image/png;base64," + base64.b64encode(f.read()).decode("utf-8")
    return ""


logo_src = get_img_base64("logo-dau.png")
img_kientruc = get_img_base64("02-kien-truc-cac-tang.drawio.png")
img_uml = get_img_base64("03-so-do-lop-uml.drawio.png")
img_tuantu = get_img_base64("04-so-do-tuan-tu.drawio.png")
img_clientui = get_img_base64("06-giao-dien-clientui.png")

# Số trang sẽ được cập nhật chính xác sau bước đo trang PDF thực tế
PAGES = {
    "loi_cam_doan": "i",
    "loi_cam_on": "ii",
    "tom_tat": "iii",
    "dm_hinh": "vi",
    "dm_bang": "vii",
    "ch1": "1",
    "s1_1": "1",
    "s1_2": "1",
    "s1_3": "2",
    "s1_4": "2",
    "ch2": "3",
    "s2_1": "3",
    "s2_2": "3",
    "s2_3": "5",
    "s2_4": "5",
    "ch3": "6",
    "s3_1": "6",
    "s3_2": "7",
    "s3_3": "8",
    "s3_4": "10",
    "s3_5": "11",
    "s3_6": "12",
    "ch4": "13",
    "s4_1": "13",
    "s4_2": "13",
    "s4_3": "16",
    "s4_4": "17",
    "ch5": "19",
    "s5_1": "19",
    "s5_2": "19",
    "s5_3": "20",
    "s5_4": "20",
    "s5_5": "20",
    "s5_6": "21",
    "tltk": "23",
    "phuluc": "26",
    "pl_a": "26",
    "pl_b": "26",
    "pl_c": "27",
    # Hình ảnh
    "h3_1": "8",
    "h3_2": "11",
    "h3_3": "12",
    "h4_1": "17",
    # Bảng
    "b2_1": "5",
    "b3_1": "6",
    "b3_2": "8",
    "b3_3": "10",
    "b4_1": "17",
    "b5_1": "19",
    "b5_2": "20",
    "b5_3": "21",
    "bt_1": "24",
}

html_content = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<title>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO (AJP20101)</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 22mm 18mm 22mm 26mm;
    @bottom-left {{
      content: "Trần Thanh Bình · Huỳnh Tiến Đạt";
      font-family: 'Times New Roman', Times, serif;
      font-size: 9.5pt;
      font-style: italic;
      color: #444444;
    }}
    @bottom-right {{
      content: counter(page);
      font-family: 'Times New Roman', Times, serif;
      font-size: 9.5pt;
      color: #222222;
    }}
  }}

  @page :first {{
    margin: 18mm 18mm 18mm 22mm;
    @bottom-left {{ content: none; }}
    @bottom-right {{ content: none; }}
  }}

  @page frontmatter {{
    @bottom-left {{
      content: "Trần Thanh Bình · Huỳnh Tiến Đạt";
      font-family: 'Times New Roman', Times, serif;
      font-size: 9.5pt;
      font-style: italic;
      color: #444444;
    }}
    @bottom-right {{
      content: counter(page, lower-roman);
      font-family: 'Times New Roman', Times, serif;
      font-size: 9.5pt;
      color: #222222;
    }}
  }}

  @page mainmatter {{
    @bottom-left {{
      content: "Trần Thanh Bình · Huỳnh Tiến Đạt";
      font-family: 'Times New Roman', Times, serif;
      font-size: 9.5pt;
      font-style: italic;
      color: #444444;
    }}
    @bottom-right {{
      content: counter(page);
      font-family: 'Times New Roman', Times, serif;
      font-size: 9.5pt;
      color: #222222;
    }}
  }}

  * {{
    box-sizing: border-box;
  }}

  body {{
    font-family: 'Times New Roman', Times, serif;
    font-size: 13pt;
    line-height: 1.48;
    color: #111111;
    margin: 0;
    padding: 0;
  }}

  .front-section {{
    page: frontmatter;
  }}

  .main-section {{
    page: mainmatter;
    counter-reset: page 1;
  }}

  h1, h2, h3, h4, .dau-heading {{
    font-family: 'Times New Roman', Times, serif;
    color: #000000;
    font-weight: bold;
  }}

  .page-break {{
    page-break-before: always;
  }}

  /* TRANG BÌA CHUẨN ĐỒ ÁN / BTL DAU */
  .cover-page {{
    height: 98vh;
    padding: 16px;
    position: relative;
    page-break-after: always;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    text-align: center;
  }}

  .cover-border-outer {{
    border: 2.5px solid #000000;
    padding: 4px;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  .cover-border-inner {{
    border: 1px solid #000000;
    padding: 25px 20px 20px 20px;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  .cover-univ {{
    font-size: 13pt;
    font-weight: bold;
    color: #000000;
    margin: 0;
  }}

  .cover-univ-name {{
    font-size: 16pt;
    font-weight: bold;
    color: #000000;
    margin: 4px 0;
  }}

  .cover-faculty {{
    font-size: 13.5pt;
    font-weight: bold;
    color: #000000;
    margin: 0;
  }}

  .cover-logo {{
    margin: 18px auto;
    width: 118px;
    height: 118px;
  }}

  .cover-doc-type {{
    font-size: 14pt;
    font-weight: bold;
    color: #000000;
    margin-top: 10px;
    text-transform: uppercase;
  }}

  .cover-course {{
    font-size: 12pt;
    font-weight: bold;
    color: #000000;
    margin-top: 4px;
  }}

  .cover-title {{
    font-size: 17.5pt;
    font-weight: bold;
    color: #000000;
    line-height: 1.35;
    margin: 22px 0 14px 0;
    text-transform: uppercase;
  }}

  .cover-info-table {{
    margin: 16px auto 10px 75px;
    font-size: 12.5pt;
    text-align: left;
    border-collapse: collapse;
    color: #000000;
  }}

  .cover-info-table td {{
    padding: 4px 8px;
    vertical-align: top;
  }}

  .cover-footer {{
    font-size: 12.5pt;
    font-weight: bold;
    color: #000000;
    margin-top: 14px;
  }}

  /* TIÊU ĐỀ CHƯƠNG CHỮ ĐEN IN ĐẬM */
  .chapter-header {{
    position: relative;
    margin-bottom: 18px;
    padding-top: 6px;
  }}

  .chapter-title {{
    font-size: 18pt;
    font-weight: bold;
    color: #000000;
    margin: 0 0 8px 0;
    text-transform: uppercase;
  }}

  .chapter-rule {{
    height: 2px;
    background-color: #000000;
    border: none;
    margin: 0;
  }}

  .preface-title {{
    font-size: 18pt;
    font-weight: bold;
    color: #000000;
    margin: 14px 0 14px 0;
    border-bottom: 2px solid #000000;
    padding-bottom: 6px;
    text-transform: uppercase;
  }}

  h2 {{
    font-size: 14pt;
    font-weight: bold;
    color: #000000;
    margin-top: 18px;
    margin-bottom: 6px;
    page-break-after: avoid;
  }}

  h3 {{
    font-size: 13pt;
    font-weight: bold;
    color: #000000;
    margin-top: 14px;
    margin-bottom: 5px;
    page-break-after: avoid;
  }}

  p {{
    text-align: justify;
    margin-top: 5px;
    margin-bottom: 6px;
    text-indent: 1.15cm;
  }}

  p.no-indent {{
    text-indent: 0;
  }}

  /* ĐOẠN MÔ TẢ TỔNG QUÁT PHÍA DƯỚI BẢNG VÀ HÌNH */
  .caption-desc {{
    text-align: justify;
    text-indent: 0;
    font-size: 11.5pt;
    line-height: 1.42;
    color: #222222;
    margin-top: 6px;
    margin-bottom: 14px;
    padding: 6px 10px;
    background-color: #FAFAFA;
    border-left: 2.5px solid #333333;
  }}

  /* CÁC HỘP NHẤN MẠNH */
  .box-target {{
    background-color: #F5F6F8;
    border-radius: 4px;
    padding: 9px 13px;
    margin: 12px 0 16px 0;
    font-size: 11.5pt;
    border: 1px solid #CCCCCC;
  }}

  .box-target-title {{
    font-weight: bold;
    color: #000000;
    font-size: 11pt;
    text-transform: uppercase;
    margin-bottom: 3px;
  }}

  .box-remember, .box-warning, .box-def {{
    background-color: #F7F7F7;
    border-left: 3.5px solid #000000;
    padding: 9px 13px;
    margin: 12px 0;
    font-size: 11.5pt;
  }}

  .box-remember-title, .box-warning-title, .box-def-title {{
    font-weight: bold;
    color: #000000;
    font-size: 11.5pt;
    margin-bottom: 3px;
  }}

  /* CÔNG THỨC TOÁN HỌC & CHÚ THÍCH */
  .formula-block {{
    margin: 12px 0 6px 0;
    padding: 8px 14px;
    background-color: #FBFBFB;
    border: 1px solid #DDDDDD;
    border-radius: 3px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    page-break-inside: avoid;
  }}

  .formula-math {{
    flex-grow: 1;
    text-align: center;
    font-family: 'Cambria Math', 'Times New Roman', serif;
    font-size: 12.5pt;
    color: #000000;
  }}

  .formula-num {{
    font-weight: bold;
    color: #000000;
    font-size: 11.5pt;
    margin-left: 12px;
    white-space: nowrap;
  }}

  .formula-note {{
    margin: 4px 0 12px 0;
    padding-left: 18px;
    font-size: 11.5pt;
    color: #222222;
  }}

  .formula-note li {{
    margin-bottom: 2px;
  }}

  /* BẢNG BIỂU CHUẨN BOOKTABS - TIÊU ĐỀ BẢNG ĐEN IN ĐẬM */
  table.booktabs {{
    width: 100%;
    border-collapse: collapse;
    margin: 14px 0 4px 0;
    font-size: 11pt;
  }}

  table.booktabs caption {{
    font-family: 'Times New Roman', Times, serif;
    font-weight: bold;
    color: #000000;
    text-align: left;
    margin-bottom: 6px;
    font-size: 11.5pt;
  }}

  table.booktabs thead th {{
    border-top: 2px solid #000000;
    border-bottom: 1.2px solid #000000;
    padding: 6px 7px;
    text-align: left;
    font-weight: bold;
    color: #000000;
    background-color: #F2F2F2;
  }}

  table.booktabs tbody td {{
    padding: 5.5px 7px;
    vertical-align: top;
    border-bottom: 0.5px solid #CCCCCC;
  }}

  table.booktabs tbody tr:last-child td {{
    border-bottom: 2px solid #000000;
  }}

  /* KHỐI MÃ NGUỒN - TIÊU ĐỀ MÃ NGUỒN ĐEN IN ĐẬM */
  .code-block {{
    background-color: #F8F9FA;
    border: 1px solid #DDDDDD;
    border-left: 3px solid #222222;
    border-radius: 3px;
    padding: 9px 13px;
    margin: 6px 0 14px 0;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 9.3pt;
    line-height: 1.42;
    white-space: pre-wrap;
    overflow-x: auto;
  }}

  .code-caption {{
    font-family: 'Times New Roman', Times, serif;
    font-weight: bold;
    color: #000000;
    font-size: 11pt;
    margin-top: 10px;
    margin-bottom: 4px;
    page-break-after: avoid;
  }}

  .code-kw {{ color: #000000; font-weight: bold; }}
  .code-cm {{ color: #444444; font-style: italic; }}
  .code-str {{ color: #222222; }}
  .code-num {{ color: #000000; }}

  /* HÌNH ẢNH - TIÊU ĐỀ HÌNH ĐEN IN ĐẬM */
  .figure-box {{
    text-align: center;
    margin: 14px 0 4px 0;
    page-break-inside: avoid;
  }}

  .figure-box img {{
    max-width: 96%;
    height: auto;
    border: 1px solid #CCCCCC;
    border-radius: 3px;
  }}

  .figure-caption {{
    font-family: 'Times New Roman', Times, serif;
    font-weight: bold;
    color: #000000;
    font-size: 11.5pt;
    margin-top: 6px;
    text-align: center;
  }}

  /* MỤC LỤC & DANH MỤC HÌNH / BẢNG */
  .toc-line {{
    display: flex;
    justify-content: space-between;
    margin: 4px 0;
    font-size: 12pt;
    color: #000000;
  }}

  .toc-chapter {{
    font-weight: bold;
    margin-top: 7px;
  }}

  .toc-sub {{
    padding-left: 22px;
    font-size: 11.5pt;
  }}

  .toc-dots {{
    flex-grow: 1;
    border-bottom: 1px dotted #666666;
    margin: 0 6px 4px 6px;
  }}

  ul, ol {{
    margin-top: 4px;
    margin-bottom: 8px;
    padding-left: 28px;
  }}

  li {{
    margin-bottom: 3px;
    text-align: justify;
  }}

  .header-rule {{
    display: flex;
    justify-content: space-between;
    font-size: 9pt;
    font-style: italic;
    color: #555555;
    border-bottom: 0.5px solid #BBBBBB;
    padding-bottom: 3px;
    margin-bottom: 14px;
  }}

  code {{
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 10.5pt;
    background-color: #F4F4F4;
    padding: 0 2px;
    border-radius: 2px;
  }}

  a {{
    color: #000000;
    text-decoration: underline;
  }}
</style>
</head>
<body>

<!-- TRANG BÌA -->
<div class="cover-page">
  <div class="cover-border-outer">
    <div class="cover-border-inner">
      <div>
        <div class="cover-univ">BỘ GIÁO DỤC VÀ ĐÀO TẠO</div>
        <div class="cover-univ-name">TRƯỜNG ĐẠI HỌC KIẾN TRÚC ĐÀ NẴNG</div>
        <div class="cover-faculty">KHOA CÔNG NGHỆ THÔNG TIN</div>
      </div>

      <div>
        <img class="cover-logo" src="{logo_src}" alt="DAU Logo">
        <div class="cover-doc-type">BÁO CÁO BÀI TẬP LỚN</div>
        <div class="cover-course">HỌC PHẦN: LẬP TRÌNH JAVA NÂNG CAO (AJP20101)</div>
        <div class="cover-title">
          ĐỀ TÀI 30: XÂY DỰNG HỆ THỐNG TRÒ CHƠI<br>ĐOÁN SỐ NHIỀU NGƯỜI QUA MẠNG TCP
        </div>
      </div>

      <div>
        <table class="cover-info-table">
          <tr>
            <td style="font-weight: bold; width: 220px;">Sinh viên thực hiện:</td>
            <td><strong>Trần Thanh Bình</strong></td>
          </tr>
          <tr>
            <td></td>
            <td><strong>Huỳnh Tiến Đạt</strong></td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Lớp:</td>
            <td>CNTT 24CT1</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Ngành:</td>
            <td>Công nghệ thông tin</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Giảng viên hướng dẫn:</td>
            <td><strong>TS. Đỗ Phúc Hảo</strong></td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Năm học:</td>
            <td>2026–2027</td>
          </tr>
        </table>
        <div class="cover-footer">Đà Nẵng · 2026–2027</div>
      </div>
    </div>
  </div>
</div>

<div class="front-section">

<!-- LỜI CAM ĐOAN -->
<div class="header-rule">
  <span>Lời cam đoan</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>
<div class="preface-title">Lời cam đoan</div>

<p>Chúng em xin cam đoan bài tập lớn này là công trình học thuật do chính nhóm chúng em thực hiện dưới sự hướng dẫn trực tiếp của <strong>TS. Đỗ Phúc Hảo</strong>. Toàn bộ các nội dung nghiên cứu, thiết kế kiến trúc 3 tầng, mã nguồn lập trình và số liệu kiểm thử được trình bày trong báo cáo là trung thực, chính xác và do các thành viên trong nhóm trực tiếp xây dựng.</p>

<p>Mọi số liệu, mô hình và mã nguồn của các tài liệu tham khảo được sử dụng trong bài tập lớn đều được trích dẫn nguồn gốc minh bạch. Toàn bộ phần mềm và thư viện được dùng (Java Development Kit 21, JUnit 5 Platform Console Launcher) đều tuân thủ giấy phép sử dụng mã nguồn mở và chuẩn mực môn học AJP20101, tuyệt đối không sử dụng các framework mạng bên ngoài để làm thay logic lõi.</p>

<p>Những phần có sử dụng công cụ trí tuệ nhân tạo hỗ trợ (chuẩn hóa test cases tự động, phát hiện cảnh báo mã nguồn tĩnh và tra cứu định dạng) đã được khai báo công khai, minh bạch theo đúng quy định về liêm chính học thuật. Nhóm chúng em xin chịu hoàn toàn trách nhiệm trước Khoa Công nghệ Thông tin và Nhà trường nếu có bất kỳ sự vi phạm nào.</p>

<div style="margin-top: 36px; float: right; text-align: center; width: 320px;">
  <em>Đà Nẵng, ngày 06 tháng 12 năm 2026</em><br>
  <strong>Sinh viên thực hiện</strong><br><br><br><br>
  <strong>Trần Thanh Bình &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Huỳnh Tiến Đạt</strong>
</div>
<div style="clear: both;"></div>

<!-- LỜI CẢM ƠN -->
<div class="page-break"></div>
<div class="header-rule">
  <span>Lời cảm ơn</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>
<div class="preface-title">Lời cảm ơn</div>

<p>Nhóm chúng em xin bày tỏ lòng biết ơn sâu sắc và chân thành nhất đến <strong>TS. Đỗ Phúc Hảo</strong>, giảng viên phụ trách học phần Lập trình Java nâng cao (AJP20101). Trong suốt quá trình học tập và thực hiện đề tài, thầy đã tận tâm truyền đạt những kiến thức chuyên môn cốt lõi và hiện đại nhất của nền tảng Java 21: từ tư duy lập trình hướng đối tượng chuẩn mực, kiểm soát đa luồng đồng thời an toàn, xử lý mạng Socket TCP hiệu năng cao đến các kỹ thuật trừu tượng hóa dữ liệu tiên tiến. Sự định hướng và những lời nhận xét chuyên môn quý báu của thầy là kim chỉ nam giúp nhóm xây dựng hệ thống đúng chuẩn kỹ thuật.</p>

<p>Nhóm cũng xin chân thành cảm ơn quý thầy cô Khoa Công nghệ Thông tin – Trường Đại học Kiến trúc Đà Nẵng đã luôn tạo điều kiện học tập tốt nhất, trang bị cho sinh viên tư duy kỹ thuật vững vàng để hoàn thành bài tập lớn này. Cuối cùng, chúng em xin cảm ơn gia đình, bạn bè đã luôn đồng hành, động viên nhóm trong suốt thời gian học tập và hoàn thành sản phẩm.</p>

<div style="margin-top: 36px; float: right; text-align: center; width: 320px;">
  <em>Đà Nẵng, ngày 06 tháng 12 năm 2026</em><br>
  <strong>Sinh viên thực hiện</strong><br><br><br><br>
  <strong>Trần Thanh Bình &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Huỳnh Tiến Đạt</strong>
</div>
<div style="clear: both;"></div>

<!-- TÓM TẮT -->
<div class="page-break"></div>
<div class="header-rule">
  <span>Tóm tắt</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>
<div class="preface-title">Tóm tắt</div>

<p>Báo cáo trình bày chi tiết kết quả xây dựng hệ thống <strong>Trò chơi đoán số nhiều người (Multiplayer Number Guessing Game)</strong> qua mạng TCP – Đề tài số 30 thuộc học phần Lập trình Java nâng cao (AJP20101). Thách thức trung tâm của bài toán nằm ở việc quản lý trạng thái đồng thời khi nhiều người chơi cùng gửi lượt đoán trong thời gian thực, loại bỏ xung đột tranh chấp dữ liệu (<em>Race Condition</em>), phòng tránh bế tắc vĩnh viễn (<em>Deadlock</em>) khi điều phối nhiều phòng chơi, và bảo đảm tính bền vững của dịch vụ mạng khi máy khách ngắt kết nối đột ngột.</p>

<p>Nhóm đã áp dụng phương pháp thiết kế kiến trúc 3 tầng phân tách độc lập (Tầng Giao diện &amp; Mạng, Tầng Nghiệp vụ, Tầng Lưu trữ) kết hợp các kỹ thuật hiện đại của Java 21: cấu trúc bản ghi bất biến <code>record</code> với compact constructor, kết quả kín <code>sealed interface</code>, bể luồng phục vụ kết nối <code>thread-per-connection</code>, cấu trúc bảng băm đồng thời <code>ConcurrentHashMap</code>, và thuật toán sắp xếp khóa phòng cố định (<em>Lock Ordering Rule</em>). Toàn bộ 21 chức năng theo đặc tả đề tài đã được triển khai hoàn chỉnh theo phương pháp phát triển hướng kiểm thử (TDD), vượt qua <strong>103 / 103 ca kiểm thử tự động JUnit 5 với tỷ lệ thành công 100%</strong> (kiểm chứng lặp 5 lần liên tiếp bằng kịch bản <code>kiemthu.bat</code>).</p>

<p class="no-indent" style="margin-top: 16px;"><strong>Từ khoá:</strong> Lập trình mạng Socket TCP, Java 21 LTS, Đồng bộ hóa đa luồng, Lock Ordering chống Deadlock, Streams API, Test-Driven Development (TDD).</p>
<p class="no-indent" style="margin-top: 6px;"><strong>Kho mã nguồn GitHub:</strong> <a href="https://github.com/datpro903-dau-24ct1/project-tro-choi-doan-so-nhieu-nguoi">https://github.com/datpro903-dau-24ct1/project-tro-choi-doan-so-nhieu-nguoi</a></p>

<!-- MỤC LỤC -->
<div class="page-break"></div>
<div class="header-rule">
  <span>Mục lục</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>
<div class="preface-title">Mục lục</div>

<div class="toc-line toc-chapter"><span>Lời cam đoan</span><div class="toc-dots"></div><span>{PAGES['loi_cam_doan']}</span></div>
<div class="toc-line toc-chapter"><span>Lời cảm ơn</span><div class="toc-dots"></div><span>{PAGES['loi_cam_on']}</span></div>
<div class="toc-line toc-chapter"><span>Tóm tắt</span><div class="toc-dots"></div><span>{PAGES['tom_tat']}</span></div>
<div class="toc-line toc-chapter"><span>Danh mục hình ảnh</span><div class="toc-dots"></div><span>{PAGES['dm_hinh']}</span></div>
<div class="toc-line toc-chapter"><span>Danh mục bảng</span><div class="toc-dots"></div><span>{PAGES['dm_bang']}</span></div>

<div class="toc-line toc-chapter"><span>Chương 1. Mở đầu</span><div class="toc-dots"></div><span>{PAGES['ch1']}</span></div>
<div class="toc-line toc-sub"><span>1.1 Lý do chọn đề tài</span><div class="toc-dots"></div><span>{PAGES['s1_1']}</span></div>
<div class="toc-line toc-sub"><span>1.2 Mục tiêu của bài tập lớn</span><div class="toc-dots"></div><span>{PAGES['s1_2']}</span></div>
<div class="toc-line toc-sub"><span>1.3 Phạm vi và đối tượng</span><div class="toc-dots"></div><span>{PAGES['s1_3']}</span></div>
<div class="toc-line toc-sub"><span>1.4 Bố cục báo cáo</span><div class="toc-dots"></div><span>{PAGES['s1_4']}</span></div>

<div class="toc-line toc-chapter"><span>Chương 2. Cơ sở lý thuyết và công nghệ</span><div class="toc-dots"></div><span>{PAGES['ch2']}</span></div>
<div class="toc-line toc-sub"><span>2.1 Kiến thức nền tảng Java 21 và Mạng TCP</span><div class="toc-dots"></div><span>{PAGES['s2_1']}</span></div>
<div class="toc-line toc-sub"><span>2.2 Các công thức và giải thuật lõi áp dụng trong hệ thống</span><div class="toc-dots"></div><span>{PAGES['s2_2']}</span></div>
<div class="toc-line toc-sub"><span>2.3 Công cụ và môi trường phát triển</span><div class="toc-dots"></div><span>{PAGES['s2_3']}</span></div>
<div class="toc-line toc-sub"><span>2.4 Các phương pháp tiếp cận liên quan</span><div class="toc-dots"></div><span>{PAGES['s2_4']}</span></div>

<div class="toc-line toc-chapter"><span>Chương 3. Phân tích và thiết kế hệ thống</span><div class="toc-dots"></div><span>{PAGES['ch3']}</span></div>
<div class="toc-line toc-sub"><span>3.1 Phân tích yêu cầu và bảng chức năng đã làm / chưa làm</span><div class="toc-dots"></div><span>{PAGES['s3_1']}</span></div>
<div class="toc-line toc-sub"><span>3.2 Thiết kế kiến trúc hệ thống 3 tầng</span><div class="toc-dots"></div><span>{PAGES['s3_2']}</span></div>
<div class="toc-line toc-sub"><span>3.3 Thiết kế bảng lệnh giao thức mạng TCP</span><div class="toc-dots"></div><span>{PAGES['s3_3']}</span></div>
<div class="toc-line toc-sub"><span>3.4 Thiết kế dữ liệu và các thực thể Domain</span><div class="toc-dots"></div><span>{PAGES['s3_4']}</span></div>
<div class="toc-line toc-sub"><span>3.5 Thiết kế sơ đồ lớp UML</span><div class="toc-dots"></div><span>{PAGES['s3_5']}</span></div>
<div class="toc-line toc-sub"><span>3.6 Thiết kế luồng xử lý và tương tác tuần tự</span><div class="toc-dots"></div><span>{PAGES['s3_6']}</span></div>

<div class="toc-line toc-chapter"><span>Chương 4. Cài đặt và thử nghiệm</span><div class="toc-dots"></div><span>{PAGES['ch4']}</span></div>
<div class="toc-line toc-sub"><span>4.1 Môi trường triển khai</span><div class="toc-dots"></div><span>{PAGES['s4_1']}</span></div>
<div class="toc-line toc-sub"><span>4.2 Các kỹ thuật bắt buộc Đ30 và mã nguồn cốt lõi</span><div class="toc-dots"></div><span>{PAGES['s4_2']}</span></div>
<div class="toc-line toc-sub"><span>4.3 Giao diện máy khách ClientUI</span><div class="toc-dots"></div><span>{PAGES['s4_3']}</span></div>
<div class="toc-line toc-sub"><span>4.4 Kiểm thử hệ thống theo TDD với 103 test cases</span><div class="toc-dots"></div><span>{PAGES['s4_4']}</span></div>

<div class="toc-line toc-chapter"><span>Chương 5. Kết quả, đánh giá và kết luận</span><div class="toc-dots"></div><span>{PAGES['ch5']}</span></div>
<div class="toc-line toc-sub"><span>5.1 Kết quả đạt được đối chiếu mục tiêu</span><div class="toc-dots"></div><span>{PAGES['s5_1']}</span></div>
<div class="toc-line toc-sub"><span>5.2 Độ đo đánh giá định lượng</span><div class="toc-dots"></div><span>{PAGES['s5_2']}</span></div>
<div class="toc-line toc-sub"><span>5.3 Bàn luận chuyên sâu về đồng thời và Deadlock</span><div class="toc-dots"></div><span>{PAGES['s5_3']}</span></div>
<div class="toc-line toc-sub"><span>5.4 Hạn chế của hệ thống</span><div class="toc-dots"></div><span>{PAGES['s5_4']}</span></div>
<div class="toc-line toc-sub"><span>5.5 Phân công, hệ số đóng góp và lịch sử phiên bản Git</span><div class="toc-dots"></div><span>{PAGES['s5_5']}</span></div>
<div class="toc-line toc-sub"><span>5.6 Kết luận, bài học rút ra và hướng phát triển</span><div class="toc-dots"></div><span>{PAGES['s5_6']}</span></div>

<div class="toc-line toc-chapter"><span>Tài liệu tham khảo</span><div class="toc-dots"></div><span>{PAGES['tltk']}</span></div>
<div class="toc-line toc-chapter"><span>Phụ lục</span><div class="toc-dots"></div><span>{PAGES['phuluc']}</span></div>
<div class="toc-line toc-sub"><span>A. Hướng dẫn cài đặt và chạy chương trình</span><div class="toc-dots"></div><span>{PAGES['pl_a']}</span></div>
<div class="toc-line toc-sub"><span>B. Bảng tự kiểm trước khi nộp</span><div class="toc-dots"></div><span>{PAGES['pl_b']}</span></div>
<div class="toc-line toc-sub"><span>C. Nhận xét của giảng viên hướng dẫn &amp; Điểm số</span><div class="toc-dots"></div><span>{PAGES['pl_c']}</span></div>

<!-- DANH MỤC HÌNH ẢNH -->
<div class="page-break"></div>
<div class="header-rule">
  <span>Danh mục hình ảnh</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>
<div class="preface-title">Danh mục hình ảnh</div>

<div class="toc-line"><span><strong>Hình 3.1.</strong> Sơ đồ kiến trúc tổng thể 3 tầng của hệ thống</span><div class="toc-dots"></div><span>{PAGES['h3_1']}</span></div>
<div class="toc-line"><span><strong>Hình 3.2.</strong> Sơ đồ lớp UML chi tiết của hệ thống trò chơi đoán số</span><div class="toc-dots"></div><span>{PAGES['h3_2']}</span></div>
<div class="toc-line"><span><strong>Hình 3.3.</strong> Sơ đồ tuần tự tương tác mạng giữa Máy khách và Máy chủ khi đoán số</span><div class="toc-dots"></div><span>{PAGES['h3_3']}</span></div>
<div class="toc-line"><span><strong>Hình 4.1.</strong> Giao diện máy khách ClientUI (Java Swing)</span><div class="toc-dots"></div><span>{PAGES['h4_1']}</span></div>

<!-- DANH MỤC BẢNG -->
<div class="page-break"></div>
<div class="header-rule">
  <span>Danh mục bảng</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>
<div class="preface-title">Danh mục bảng</div>

<div class="toc-line"><span><strong>Bảng 2.1.</strong> Danh mục công cụ và thư viện sử dụng trong bài tập lớn</span><div class="toc-dots"></div><span>{PAGES['b2_1']}</span></div>
<div class="toc-line"><span><strong>Bảng 3.1.</strong> Bảng phân rã 21 chức năng đã làm và chưa làm của Đề tài 30</span><div class="toc-dots"></div><span>{PAGES['b3_1']}</span></div>
<div class="toc-line"><span><strong>Bảng 3.2.</strong> Đặc tả bảng lệnh giao thức văn bản TCP (Client &harr; Server)</span><div class="toc-dots"></div><span>{PAGES['b3_2']}</span></div>
<div class="toc-line"><span><strong>Bảng 3.3.</strong> Cấu trúc các thực thể dữ liệu nghiệp vụ chính của hệ thống</span><div class="toc-dots"></div><span>{PAGES['b3_3']}</span></div>
<div class="toc-line"><span><strong>Bảng 4.1.</strong> Tổng hợp kết quả kiểm thử tự động hệ thống bằng JUnit 5</span><div class="toc-dots"></div><span>{PAGES['b4_1']}</span></div>
<div class="toc-line"><span><strong>Bảng 5.1.</strong> Bảng số liệu thống kê định lượng của hệ thống</span><div class="toc-dots"></div><span>{PAGES['b5_1']}</span></div>
<div class="toc-line"><span><strong>Bảng 5.2.</strong> Phân công công việc và đề xuất hệ số đóng góp cá nhân</span><div class="toc-dots"></div><span>{PAGES['b5_2']}</span></div>
<div class="toc-line"><span><strong>Bảng 5.3.</strong> Tóm tắt lịch sử phiên bản Git theo các mốc phát triển chính</span><div class="toc-dots"></div><span>{PAGES['b5_3']}</span></div>
<div class="toc-line"><span><strong>Bảng T.1.</strong> Đối chiếu chi tiết nguồn tài liệu tham khảo theo từng chức năng (F01–F21)</span><div class="toc-dots"></div><span>{PAGES['bt_1']}</span></div>

</div>

<div class="main-section">

<!-- ==================== CHƯƠNG 1 ==================== -->
<div class="header-rule">
  <span>Chương 1. Mở đầu</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>

<div class="chapter-header">
  <div class="chapter-title">Chương 1. Mở đầu</div>
  <hr class="chapter-rule">
</div>

<div class="box-target">
  <div class="box-target-title">Mục tiêu chương</div>
  Chương mở đầu trình bày bối cảnh và lý do chọn đề tài, xác định các mục tiêu kỹ thuật cụ thể cần đạt được, giới hạn phạm vi nghiên cứu và phân định cấu trúc 5 chương của bản báo cáo bài tập lớn.
</div>

<h2>1.1 Lý do chọn đề tài</h2>
<p>Trong thời đại mạng máy tính và điện toán phân tán phát triển mạnh mẽ, việc làm chủ kỹ năng xây dựng các ứng dụng mạng đa người dùng (multi-user network applications) hoạt động ổn định và chính xác trong môi trường tương tác thời gian thực là yêu cầu cốt lõi đối với sinh viên ngành Công nghệ thông tin. Bài toán "Trò chơi đoán số nhiều người" (Đề tài số 30) tuy có luật chơi trực quan nhưng hội tụ đầy đủ những thách thức kỹ thuật quan trọng của kỹ nghệ phần mềm: lập trình Socket TCP hướng dòng tin cậy, điều phối bể luồng máy chủ phục vụ đồng thời nhiều máy khách, đồng bộ hóa trạng thái phiên chơi nhằm triệt tiêu tranh chấp (Race Condition), sắp xếp khóa tránh bế tắc luồng (Deadlock), và tổng hợp số liệu thống kê bằng Streams API hiện đại.</p>

<p>Đề tài được nhóm lựa chọn thực hiện vì mang tính thực tiễn cao, giúp hai thành viên vận dụng toàn diện hệ thống kiến thức 6 chương của học phần Lập trình Java nâng cao (AJP20101), đồng thời rèn luyện quy trình phát triển phần mềm chuyên nghiệp thông qua phương pháp phát triển hướng kiểm thử (Test-Driven Development – TDD) và quản lý phiên bản với Git.</p>

<h2>1.2 Mục tiêu của bài tập lớn</h2>
<p>Bài tập lớn hướng tới các mục tiêu cụ thể, đo lường được:</p>
<ul>
  <li><strong>Xây dựng hạ tầng máy chủ TCP mạnh mẽ (<code>GameServer</code>):</strong> Áp dụng mô hình <em>thread-per-connection</em> với bể luồng <code>ExecutorService</code>, phục vụ song song tối thiểu 20 máy khách mà không làm cạn kiệt tài nguyên hệ thống.</li>
  <li><strong>Thiết kế giao thức văn bản hướng dòng hoàn chỉnh:</strong> Chuẩn hóa 12 lệnh <code>JOIN</code>, <code>GUESS</code>, <code>START</code>, <code>SCORE</code>, <code>HISTORY</code>, <code>STATS</code>, <code>CREATE_ROOM</code>, <code>JOIN_ROOM</code>, <code>LEAVE_ROOM</code>, <code>LIST_ROOMS</code>, <code>CURRENT_ROOM</code> và <code>QUIT</code> với cơ chế tự động đẩy dữ liệu (auto-flush).</li>
  <li><strong>Hiện thực trọn vẹn 21/21 chức năng (F01–F21):</strong> Đáp ứng 100% yêu cầu phân rã chức năng, bao phủ đầy đủ cả phần Lõi, phần Phải làm và phần Mở rộng (đoán lần lượt với <code>ArrayDeque</code>, hẹn giờ đóng ván tự động với <code>Future</code>, điều phối đa phòng chơi song song chống Deadlock).</li>
  <li><strong>Xây dựng giao diện máy khách trực quan (<code>ClientUI</code>):</strong> Ứng dụng giao diện Swing mượt mà, tách luồng đọc mạng chuyên biệt để giữ giao diện luôn đáp ứng, hiển thị nhật ký bảng điểm, lịch sử và thống kê rõ ràng.</li>
  <li><strong>Đạt chuẩn chất lượng kiểm thử tự động TDD:</strong> Xây dựng bộ kiểm thử gồm 103 bài test tự động JUnit 5 bao phủ toàn bộ các trường hợp biên, đạt tỷ lệ vượt qua 100% qua 5 lượt chạy lặp đa luồng.</li>
</ul>

<h2>1.3 Phạm vi và đối tượng</h2>
<p><strong>Đối tượng:</strong> Hệ thống trò chơi đoán số nhiều người chơi qua Socket TCP trên nền tảng Java 21 Standard Edition.</p>
<p><strong>Phạm vi:</strong> Hệ thống tập trung vào kiến trúc mạng cục bộ (LAN/Localhost), quản lý dữ liệu phiên chơi trong bộ nhớ chính (in-memory) bằng các cấu trúc dữ liệu Collections an toàn luồng. Đề tài không sử dụng các framework web hay ORM bên ngoài nhằm đảm bảo sinh viên tự tay lập trình và kiểm soát từng dòng mã nguồn lõi.</p>

<div class="box-warning">
  <div class="box-warning-title">Lưu ý kiến trúc</div>
  Tuân thủ nghiêm ngặt chuẩn kiến thức 6 chương của học phần AJP20101: Tầng Nghiệp vụ (<code>domain</code>, <code>service</code>) hoàn toàn không phụ thuộc vào Tầng Mạng (<code>net</code>) hay Tầng Giao diện (<code>ui</code>) để đảm bảo mã nguồn có thể kiểm thử độc lập tuyệt đối.
</div>

<h2>1.4 Bố cục báo cáo</h2>
<p>Nội dung báo cáo được tổ chức thành <strong>5 chương</strong>: <strong>Chương 1</strong> giới thiệu tổng quan đề tài, mục tiêu và phạm vi; <strong>Chương 2</strong> trình bày cơ sở lý thuyết, công thức toán học – giải thuật lõi và công nghệ sử dụng; <strong>Chương 3</strong> phân tích yêu cầu 21 chức năng và thiết kế kiến trúc hệ thống 3 tầng, giao thức mạng, UML; <strong>Chương 4</strong> mô tả chi tiết cài đặt các kỹ thuật bắt buộc Đ30, giao diện và kiểm thử TDD; <strong>Chương 5</strong> tổng hợp kết quả định lượng, bàn luận chuyên sâu, phân công nhóm, kết luận và định hướng phát triển.</p>

<!-- ==================== CHƯƠNG 2 ==================== -->
<div class="page-break"></div>
<div class="header-rule">
  <span>Chương 2. Cơ sở lý thuyết và công nghệ</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>

<div class="chapter-header">
  <div class="chapter-title">Chương 2. Cơ sở lý thuyết và công nghệ</div>
  <hr class="chapter-rule">
</div>

<div class="box-target">
  <div class="box-target-title">Mục tiêu chương</div>
  Trình bày các kiến thức lý thuyết nền tảng về Java 21 và Socket TCP, hệ thống hóa đầy đủ các công thức toán học và giải thuật lõi áp dụng trong mã nguồn dự án kèm chú thích tường minh, cùng danh mục công cụ phát triển.
</div>

<h2>2.1 Kiến thức nền tảng Java 21 và Mạng TCP</h2>

<div class="box-def">
  <div class="box-def-title">Định nghĩa · Giao thức văn bản hướng dòng (Stream-based Text Protocol)</div>
  Là giao thức truyền thông dựa trên luồng ký tự thuần túy (UTF-8), trong đó các thông điệp yêu cầu và phản hồi được phân tách bởi ký tự xuống dòng (<code>\\n</code> hoặc <code>\\r\\n</code>). Mỗi dòng chứa một từ khóa lệnh đứng đầu, theo sau là các tham số ngăn cách bằng khoảng trắng.
</div>

<p>Ưu điểm vượt trội của giao thức văn bản là tính trong sáng, độc lập nền tảng, dễ dàng kiểm thử thủ công bằng các công cụ như Telnet/Netcat và không phụ thuộc vào phiên bản lớp như cơ chế tuần tự hóa nhị phân (<code>Serializable</code>).</p>

<div class="box-def">
  <div class="box-def-title">Định nghĩa · Tranh chấp tài nguyên và Bế tắc luồng (Race Condition &amp; Deadlock)</div>
  <strong>Race Condition</strong> xuất hiện khi hai hay nhiều luồng cùng truy cập và sửa đổi dữ liệu dùng chung (ví dụ cùng đoán một số bí mật hoặc cùng cập nhật bảng điểm) mà kết quả phụ thuộc vào thứ tự điều phối luồng của hệ điều hành.<br>
  <strong>Deadlock</strong> là tình trạng hai hoặc nhiều luồng bị khóa vĩnh viễn do mỗi luồng giữ một tài nguyên và chờ tài nguyên do luồng kia nắm giữ, tạo thành chu trình chờ đợi vòng tròn (<em>Circular Wait</em>).
</div>

<div class="box-remember">
  <div class="box-remember-title">Ghi nhớ về bất biến (Immutability) trong Java 21</div>
  Trong lập trình mạng đa luồng với Java, cấu trúc <code>record</code> (Chương 6) kết hợp với <code>sealed interface</code> bảo đảm tính bất biến tuyệt đối cho bản ghi lượt đoán (<code>LuotDoan</code>) và kiểu kết quả trả về (<code>KetQua&lt;T&gt;</code>), giúp chia sẻ dữ liệu giữa nhiều luồng mạng an toàn 100% mà không lo bị thay đổi trạng thái ngoài ý muốn.
</div>

<h2>2.2 Các công thức và giải thuật lõi áp dụng trong hệ thống</h2>
<p>Trong mã nguồn dự án Đề tài 30, sáu công thức và quy tắc giải thuật cốt lõi sau đây được cài đặt trực tiếp ở Tầng Nghiệp vụ (<code>doanso.domain</code>, <code>doanso.service</code>) để đảm bảo tính chính xác toán học, công bằng giữa người chơi và an toàn đa luồng:</p>

<h3>2.2.1 Sinh số bí mật phân bố đều rời rạc (Lớp Game – F04)</h3>
<div class="formula-block">
  <div class="formula-math">
    <i>S</i> &sim; <i>U</i>&#123;<i>a</i>, <i>b</i>&#125;, &nbsp;&nbsp; <i>S</i> = <i>a</i> + <code>nextInt</code>(<i>b</i> &minus; <i>a</i> + 1), &nbsp;&nbsp; <i>P</i>(<i>S</i> = <i>k</i>) = 1 / (<i>b</i> &minus; <i>a</i> + 1) &nbsp; (&forall; <i>k</i> &isin; [<i>a</i>, <i>b</i>] &cap; &#8484;)
  </div>
  <div class="formula-num">(2.1)</div>
</div>
<ul class="formula-note">
  <li><strong>Chú thích:</strong> <i>a</i> = <code>soNhoNhat</code> (cận dưới), <i>b</i> = <code>soLonNhat</code> (cận trên) thỏa mãn ràng buộc <i>a</i> &le; <i>b</i>; <i>S</i> là số bí mật nguyên cần tìm; <code>nextInt(n)</code> sinh số nguyên giả ngẫu nhiên phân bố đều trong nửa khoảng [0, <i>n</i>). Công thức (2.1) bảo đảm mọi giá trị nguyên trong [<i>a</i>, <i>b</i>] có xác suất được chọn ngang nhau.</li>
</ul>

<h3>2.2.2 Hàm so sánh và sinh gợi ý (Enum GoiY – F02)</h3>
<div class="formula-block">
  <div class="formula-math">
    <i>f</i>(<i>g</i>, <i>S</i>) =
    &#123; <code>HIGHER</code> nếu <i>g</i> &lt; <i>S</i>; &nbsp;
    <code>LOWER</code> nếu <i>g</i> &gt; <i>S</i>; &nbsp;
    <code>CORRECT</code> nếu <i>g</i> = <i>S</i> &#125;
  </div>
  <div class="formula-num">(2.2)</div>
</div>
<ul class="formula-note">
  <li><strong>Chú thích:</strong> <i>g</i> là giá trị nguyên người chơi gửi qua lệnh <code>GUESS</code> (đã kiểm tra hợp lệ <i>a</i> &le; <i>g</i> &le; <i>b</i>); <i>S</i> là số bí mật của ván hiện tại. Khi <i>f</i>(<i>g</i>, <i>S</i>) = <code>CORRECT</code> trong phương thức <code>synchronized doanSo()</code>, trạng thái ván lập tức chuyển từ <code>PLAYING</code> sang <code>FINISHED</code> và chốt người thắng duy nhất.</li>
</ul>

<h3>2.2.3 Thống kê số lượt đoán trung bình mỗi ván (Lớp ThongKeService – F16)</h3>
<div class="formula-block">
  <div class="formula-math">
    <i>L&#772;</i><sub>ván</sub> = (1 / |<i>V</i>|) &sum;<sub><i>v</i> &isin; <i>V</i></sub> |<i>L<sub>v</sub></i>| &nbsp; (nếu |<i>V</i>| &gt; 0); &nbsp;&nbsp; <i>L&#772;</i><sub>ván</sub> = 0 &nbsp; (nếu |<i>V</i>| = 0)
  </div>
  <div class="formula-num">(2.3)</div>
</div>
<ul class="formula-note">
  <li><strong>Chú thích:</strong> <i>V</i> là tập hợp các ván chơi đã kết thúc có người thắng (lọc qua <code>filter(Game::daCoNguoiThang)</code>, loại bỏ ván đang chơi hoặc ván hết giờ không ai trúng); |<i>V</i>| là số ván hợp lệ; |<i>L<sub>v</sub></i>| là tổng số lượt đoán ghi nhận trong ván <i>v</i>. Khi |<i>V</i>| = 0, toán tử <code>orElse(0.0)</code> ngăn lỗi chia cho 0.</li>
</ul>

<h3>2.2.4 Thống kê số lượt đoán trung bình mỗi người chơi (Lớp ThongKeService – F16)</h3>
<div class="formula-block">
  <div class="formula-math">
    <i>L&#772;</i><sub>người</sub> = (1 / |<i>P</i>|) &sum;<sub><i>p</i> &isin; <i>P</i></sub> |<i>L<sub>p</sub></i>| &nbsp; (nếu |<i>P</i>| &gt; 0); &nbsp;&nbsp; <i>L&#772;</i><sub>người</sub> = 0 &nbsp; (nếu |<i>P</i>| = 0)
  </div>
  <div class="formula-num">(2.4)</div>
</div>
<ul class="formula-note">
  <li><strong>Chú thích:</strong> <i>P</i> là tập hợp các người chơi có ít nhất một lượt đoán (|<i>L<sub>p</sub></i>| &ge; 1), loại bỏ các người chơi chỉ kết nối xem mà không đoán nhằm tránh làm lệch giá trị trung bình; |<i>L<sub>p</sub></i>| là tổng số lượt đoán của người chơi <i>p</i> trên toàn bộ lịch sử được gom nhóm bởi <code>Collectors.groupingBy()</code>.</li>
</ul>

<h3>2.2.5 Quy tắc sắp xếp thứ tự khóa chống Deadlock – Lock Ordering Rule (Lớp QuanLyPhongChoi – F21)</h3>
<div class="formula-block">
  <div class="formula-math">
    <i>K</i><sub>1</sub> = min<sub>lex</sub>(<i>m</i><sub>cũ</sub>, <i>m</i><sub>mới</sub>), &nbsp;&nbsp;
    <i>K</i><sub>2</sub> = max<sub>lex</sub>(<i>m</i><sub>cũ</sub>, <i>m</i><sub>mới</sub>), &nbsp;&nbsp;
    <i>K</i><sub>1</sub> &prec; <i>K</i><sub>2</sub>
  </div>
  <div class="formula-num">(2.5)</div>
</div>
<ul class="formula-note">
  <li><strong>Chú thích:</strong> <i>m</i><sub>cũ</sub>, <i>m</i><sub>mới</sub> là mã định danh đã chuẩn hóa in hoa của phòng nguồn và phòng đích (<i>m</i><sub>cũ</sub> &ne; <i>m</i><sub>mới</sub>); thứ tự toàn phần &prec; được xác định bởi <code>String.compareTo()</code>. Mọi luồng thực thi chuyển phòng đều bắt buộc chiếm giữ khóa <code>synchronized(K<sub>1</sub>)</code> trước rồi mới chiếm <code>synchronized(K<sub>2</sub>)</code>. Do quan hệ &prec; có tính phản đối xứng và bắc cầu, không thể hình thành chu trình chờ <i>K</i><sub>1</sub> &rarr; <i>K</i><sub>2</sub> &rarr; ... &rarr; <i>K</i><sub>1</sub>, từ đó triệt tiêu 100% nguy cơ Deadlock.</li>
</ul>

<h3>2.2.6 Giải thuật điều phối lượt đoán xoay vòng bằng hàng đợi hai đầu (Lớp Game – F19)</h3>
<div class="formula-block">
  <div class="formula-math">
    <i>u</i><sub>hiện tại</sub> = <code>peek</code>(<i>Q</i>), &nbsp;&nbsp;
    <i>Q</i>' = <code>offer</code>(<code>poll</code>(<i>Q</i>), <i>u</i><sub>hiện tại</sub>) &nbsp; với độ phức tạp <i>O</i>(1)
  </div>
  <div class="formula-num">(2.6)</div>
</div>
<ul class="formula-note">
  <li><strong>Chú thích:</strong> <i>Q</i> là hàng đợi <code>ArrayDeque&lt;String&gt;</code> lưu thứ tự các người chơi trong ván chế độ <code>LAN_LUOT</code>. Chỉ người chơi đứng đầu hàng đợi <i>u</i><sub>hiện tại</sub> = <code>peek(Q)</code> mới được phép đoán; nếu đoán hợp lệ nhưng chưa trúng, người đó được lấy ra ở đầu bằng <code>poll()</code> và đẩy xuống cuối hàng đợi bằng <code>offer()</code>. Nếu <i>u</i><sub>hiện tại</sub> rớt mạng, phần tử đó bị loại khỏi <i>Q</i> và lượt tự động chuyển cho người đứng kế tiếp.</li>
</ul>

<h2>2.3 Công cụ và môi trường phát triển</h2>
<table class="booktabs">
  <caption>Bảng 2.1. Danh mục công cụ và thư viện sử dụng trong bài tập lớn.</caption>
  <thead>
    <tr>
      <th style="width: 26%;">Thành phần</th>
      <th style="width: 20%;">Phiên bản</th>
      <th>Vai trò trong bài tập lớn</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Java Development Kit</strong></td>
      <td>OpenJDK 21 LTS</td>
      <td>Trình biên dịch và thực thi chính (hỗ trợ <code>record</code>, <code>sealed interface</code>, switch expression, pattern matching)</td>
    </tr>
    <tr>
      <td><strong>JUnit Platform Console</strong></td>
      <td>1.10.2 Standalone</td>
      <td>Thực thi tự động 103 ca kiểm thử TDD từ dòng lệnh và kịch bản <code>kiemthu.bat</code></td>
    </tr>
    <tr>
      <td><strong>Visual Studio Code</strong></td>
      <td>1.95+</td>
      <td>Môi trường lập trình tích hợp (IDE), gỡ lỗi đa luồng và quản lý dự án</td>
    </tr>
    <tr>
      <td><strong>Git / GitHub</strong></td>
      <td>2.40+</td>
      <td>Quản lý phiên bản mã nguồn, phân nhánh tính năng (<code>feat/f01</code>–<code>feat/f21</code>) và gộp nhánh giữ lịch sử</td>
    </tr>
  </tbody>
</table>
<p class="caption-desc"><strong>Mô tả tổng quát Bảng 2.1:</strong> Bảng tổng hợp 4 nhóm công cụ nền tảng được nhóm sử dụng xuyên suốt quá trình phát triển và kiểm thử. Hệ thống chỉ dùng thuần thư viện chuẩn Java SE 21 LTS cùng duy nhất tệp <code>junit-platform-console-standalone.jar</code> cho kiểm thử tự động, không phụ thuộc bất kỳ framework bên ngoài nào, giúp dễ dàng biên dịch và chạy lại độc lập trên mọi máy tính.</p>

<h2>2.4 Các phương pháp tiếp cận liên quan</h2>
<p>So với phương pháp truyền đối tượng nhị phân truyền thống (<code>ObjectInputStream</code> / <code>ObjectOutputStream</code>), giao thức văn bản hướng dòng tuy đòi hỏi phân tích cú pháp chuỗi (parsing) nhưng loại bỏ hoàn toàn nguy cơ mất an toàn bảo mật từ việc giải tuần tự hóa (deserialization vulnerabilities), dễ dàng kiểm tra bằng dòng lệnh và tương thích hoàn hảo với giao diện người dùng Swing.</p>

<!-- ==================== CHƯƠNG 3 ==================== -->
<div class="page-break"></div>
<div class="header-rule">
  <span>Chương 3. Phân tích và thiết kế hệ thống</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>

<div class="chapter-header">
  <div class="chapter-title">Chương 3. Phân tích và thiết kế hệ thống</div>
  <hr class="chapter-rule">
</div>

<div class="box-target">
  <div class="box-target-title">Mục tiêu chương</div>
  Phân tích chi tiết 21 chức năng của Đề tài 30, thiết kế kiến trúc hệ thống 3 tầng độc lập, đặc tả giao thức mạng TCP 12 lệnh, mô hình hóa các thực thể dữ liệu bất biến, sơ đồ lớp UML và sơ đồ tuần tự tương tác.
</div>

<h2>3.1 Phân tích yêu cầu và bảng chức năng đã làm / chưa làm</h2>
<p>Hệ thống trò chơi đoán số nhiều người (Đề tài 30) được phân rã thành 21 chức năng từ <code>F01</code> đến <code>F21</code>, bao phủ toàn bộ phần <strong>Lõi</strong>, phần <strong>Phải làm</strong> và phần <strong>Mở rộng</strong>. Bảng 3.1 thống kê chi tiết tình trạng hoàn thành của từng chức năng (<strong>21/21 chức năng đã hoàn thành, 0 chức năng chưa làm</strong>):</p>

<table class="booktabs">
  <caption>Bảng 3.1. Bảng phân rã 21 chức năng đã làm và chưa làm của Đề tài 30.</caption>
  <thead>
    <tr>
      <th style="width: 7%;">Mã</th>
      <th>Mô tả chức năng</th>
      <th style="width: 13%;">Phân loại</th>
      <th style="width: 18%;">Phụ trách</th>
      <th style="width: 12%; text-align: center;">Trạng thái</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>F01</strong></td><td>Chốt giao thức văn bản theo dòng (JOIN, GUESS, SCORE, HISTORY, STATS, QUIT)</td><td>Phần lõi</td><td>Bình &amp; Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F02</strong></td><td>Enum <code>TrangThaiVan</code> (WAITING/PLAYING/FINISHED) và <code>GoiY</code> (HIGHER/LOWER/CORRECT)</td><td>Phải làm</td><td>Huỳnh Tiến Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F03</strong></td><td>Record <code>LuotDoan</code> bất biến kèm compact constructor kiểm tra hợp lệ</td><td>Phải làm</td><td>Huỳnh Tiến Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F04</strong></td><td>Lớp <code>Game</code>: sinh số bí mật, nhận lượt đoán, chốt người thắng đồng bộ</td><td>Phải làm</td><td>Huỳnh Tiến Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F05</strong></td><td>Kiểm thử đồng thời cho <code>Game</code> (N luồng đoán cùng lúc không qua mạng)</td><td>Phải làm</td><td>Huỳnh Tiến Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F06</strong></td><td>Máy chủ TCP một máy khách (<code>ServerSocket</code>, auto-flush, try-with-resources)</td><td>Phần lõi</td><td>Trần Thanh Bình</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F07</strong></td><td>Màn hình giao diện máy khách Swing (<code>ClientUI</code>) tách luồng đọc mạng riêng</td><td>Phần lõi</td><td>Trần Thanh Bình</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F08</strong></td><td>Phục vụ nhiều máy khách (thread-per-connection, FixedThreadPool 20 luồng)</td><td>Phần lõi</td><td>Trần Thanh Bình</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F09</strong></td><td>Sổ người chơi trực tuyến (<code>SoNguoiChoiOnline</code> với <code>ConcurrentHashMap</code>)</td><td>Phải làm</td><td>Trần Thanh Bình</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F10</strong></td><td>Phát tin chung (broadcast) an toàn luồng tới mọi client đang trực tuyến</td><td>Phải làm</td><td>Trần Thanh Bình</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F11</strong></td><td>Máy chủ mở ván (WAITING &rarr; PLAYING), thông báo khoảng số cho cả phòng</td><td>Phần lõi</td><td>Trần Thanh Bình</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F12</strong></td><td>Nhận lượt đoán qua mạng, <code>LoiLenhDoanException</code>, trả gợi ý và broadcast</td><td>Phần lõi</td><td>Huỳnh Tiến Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F13</strong></td><td>Công bố người thắng, đóng ván (FINISHED), từ chối lượt đoán đến muộn</td><td>Phần lõi</td><td>Huỳnh Tiến Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F14</strong></td><td>Bảng điểm nhiều ván (<code>KhoBangDiem</code> với <code>merge</code> và <code>Comparator</code>)</td><td>Phải làm</td><td>Huỳnh Tiến Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F15</strong></td><td>Lịch sử đoán mỗi người (<code>KhoLichSuDoan</code> đồng bộ, trả bản sao phòng thủ)</td><td>Phải làm</td><td>Huỳnh Tiến Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F16</strong></td><td>Thống kê số lần đoán trung bình bằng Java Streams API (<code>ThongKeService</code>)</td><td>Phải làm</td><td>Huỳnh Tiến Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F17</strong></td><td>Hiển thị SCORE, HISTORY, STATS định dạng Text Block lên <code>ClientUI</code></td><td>Phần lõi</td><td>Trần Thanh Bình</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F18</strong></td><td>Xử lý ngắt kết nối đột ngột, dọn dẹp tài nguyên socket và bảo toàn dữ liệu</td><td>Phần lõi</td><td>Trần Thanh Bình</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F19</strong></td><td>Chế độ đoán lần lượt theo vòng bằng <code>ArrayDeque</code> (<code>CheDoDoan.LAN_LUOT</code>)</td><td>Phần lõi</td><td>Huỳnh Tiến Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F20</strong></td><td>Giới hạn thời gian mỗi ván tự động đóng khi hết giờ (<code>ExecutorService</code> + <code>Future</code>)</td><td>Mở rộng</td><td>Huỳnh Tiến Đạt</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr><td><strong>F21</strong></td><td>Nhiều phòng chơi song song (<code>QuanLyPhongChoi</code>, <code>PhongChoi</code>, Lock Ordering)</td><td>Mở rộng</td><td>Trần Thanh Bình</td><td style="text-align: center; font-weight: bold;">Đã làm</td></tr>
    <tr>
      <td colspan="4"><strong>Tổng kết: 21/21 chức năng hoàn thành (Phần lõi + Phải làm + Mở rộng) — Chưa làm: 0</strong></td>
      <td style="text-align: center; font-weight: bold;">100%</td>
    </tr>
  </tbody>
</table>
<p class="caption-desc"><strong>Mô tả tổng quát Bảng 3.1:</strong> Bảng liệt kê đầy đủ 21 yêu cầu chức năng từ <code>F01</code> đến <code>F21</code> theo đúng tài liệu đặc tả Đề tài 30, phân rõ nhóm mức độ ưu tiên (Lõi, Phải làm, Mở rộng) và thành viên chịu trách nhiệm. Kết quả cho thấy khối lượng công việc được chia cân bằng giữa hai thành viên và toàn bộ 21/21 chức năng đều đã hoàn tất, kiểm thử đạt 100%.</p>

<h2>3.2 Thiết kế kiến trúc hệ thống 3 tầng</h2>
<p>Kiến trúc hệ thống tuân thủ nguyên lý tách biệt mối quan tâm (<em>Separation of Concerns</em>), chia mã nguồn thành 3 tầng độc lập như minh họa ở Hình 3.1:</p>
<ol>
  <li><strong>Tầng Giao diện &amp; Mạng (<code>doanso.ui</code>, <code>doanso.net</code>):</strong> Tiếp nhận thao tác người dùng qua giao diện Swing, quản lý kết nối Socket TCP và chuyển đổi chuỗi lệnh văn bản thành các lời gọi nghiệp vụ.</li>
  <li><strong>Tầng Nghiệp vụ (<code>doanso.domain</code>, <code>doanso.service</code>):</strong> Xử lý toàn bộ luật chơi, so sánh số bí mật, chuyển đổi trạng thái ván, xoay vòng lượt đoán, hẹn giờ và điều phối đa phòng. Tầng này không phụ thuộc vào Socket hay Swing nên có thể kiểm thử đơn vị độc lập.</li>
  <li><strong>Tầng Lưu trữ (<code>doanso.repo</code>):</strong> Đóng gói các kho dữ liệu trong bộ nhớ an toàn luồng (<code>SoNguoiChoiOnline</code>, <code>KhoBangDiem</code>, <code>KhoLichSuDoan</code>) với cơ chế sao chép phòng thủ.</li>
</ol>

<div class="figure-box">
  <img src="{img_kientruc}" alt="Sơ đồ kiến trúc 3 tầng">
  <div class="figure-caption">Hình 3.1. Sơ đồ kiến trúc tổng thể 3 tầng của hệ thống.</div>
</div>
<p class="caption-desc"><strong>Mô tả tổng quát Hình 3.1:</strong> Sơ đồ minh họa phân lớp 3 tầng theo chiều từ trên xuống dưới: Tầng 1 (Giao diện &amp; Mạng) gồm <code>ClientUI</code>, <code>GameServer</code>, <code>ClientHandler</code> chỉ giao tiếp một chiều xuống Tầng 2 (Nghiệp vụ) gồm <code>Game</code>, <code>PhongChoi</code>, <code>QuanLyPhongChoi</code>, <code>ThongKeService</code>; Tầng 2 truy xuất dữ liệu thông qua Tầng 3 (Lưu trữ in-memory). Cột bên phải thể hiện kiểu kết quả kín dùng chung <code>KetQua&lt;T&gt;</code> và các thực thể bất biến giúp thống nhất luồng dữ liệu xuyên suốt cả ba tầng.</p>

<h2>3.3 Thiết kế bảng lệnh giao thức mạng TCP</h2>
<p>Giao thức truyền thông giữa máy khách (<code>ClientUI</code>) và máy chủ (<code>GameServer</code>) là giao thức văn bản theo dòng (mỗi lệnh kết thúc bằng <code>\\n</code>, bảng mã UTF-8). Bảng 3.2 đặc tả đầy đủ 12 lệnh giao thức được hệ thống hỗ trợ:</p>

<table class="booktabs">
  <caption>Bảng 3.2. Đặc tả bảng lệnh giao thức văn bản TCP (Client &harr; Server).</caption>
  <thead>
    <tr>
      <th style="width: 22%;">Lệnh &amp; Cú pháp</th>
      <th style="width: 25%;">Chức năng</th>
      <th style="width: 27%;">Phản hồi thành công</th>
      <th style="width: 26%;">Phản hồi lỗi tiêu biểu</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><code>JOIN &lt;tên&gt;</code></td><td>Đăng ký tên người chơi vào sổ online và phòng mặc định</td><td><code>OK JOIN &lt;tên&gt;</code></td><td><code>ERROR THIEU_TEN</code><br><code>ERROR TEN_DA_TON_TAI ...</code></td></tr>
    <tr><td><code>START [min max] [DONG_THOI]</code></td><td>Mở ván chơi mới (mặc định 1..100, theo lượt hoặc đồng thời)</td><td><code>OK START &lt;mã&gt; &lt;min&gt; &lt;max&gt;</code> + broadcast <code>INFO BAT_DAU_VAN</code></td><td><code>ERROR VAN_DANG_CHAY ...</code><br><code>ERROR CHUA_CO_NGUOI_CHOI</code></td></tr>
    <tr><td><code>GUESS &lt;số&gt;</code></td><td>Gửi lượt đoán số nguyên trong ván đang chạy</td><td><code>HIGHER &lt;số&gt;</code> / <code>LOWER &lt;số&gt;</code> / <code>WIN &lt;số&gt;</code></td><td><code>ERROR SO_DOAN_KHONG_HOP_LE</code><br><code>ERROR VAN_DA_KET_THUC</code><br><code>ERROR CHUA_TOI_LUOT</code></td></tr>
    <tr><td><code>SCORE</code></td><td>Xem bảng xếp hạng điểm số tích lũy nhiều ván</td><td><code>OK SCORE &lt;tên1&gt;: &lt;đ1&gt;, ...</code> (hoặc <code>OK SCORE</code> khi rỗng)</td><td>—</td></tr>
    <tr><td><code>HISTORY [tên]</code></td><td>Xem lịch sử các lượt đoán của bản thân hoặc người chơi chỉ định</td><td><code>OK HISTORY &lt;tên&gt;: &lt;số&gt;-&gt;&lt;gợi_ý&gt;, ...</code></td><td><code>ERROR CHUA_DANG_NHAP</code></td></tr>
    <tr><td><code>STATS</code></td><td>Xem thống kê trung bình lượt/ván và lượt/người (Streams)</td><td><code>OK STATS trung_binh_van=... trung_binh_nguoi=... tong_luot=... tong_van=...</code></td><td>—</td></tr>
    <tr><td><code>CREATE_ROOM &lt;mã&gt;</code></td><td>Tạo phòng chơi độc lập mới (F21)</td><td><code>OK CREATE_ROOM &lt;MÃ&gt;</code></td><td><code>ERROR THIEU_MA_PHONG</code><br><code>ERROR PHONG_DA_TON_TAI</code></td></tr>
    <tr><td><code>JOIN_ROOM &lt;mã&gt;</code></td><td>Vào phòng mới hoặc chuyển phòng an toàn (Lock Ordering)</td><td><code>OK JOIN_ROOM &lt;MÃ&gt;</code></td><td><code>ERROR PHONG_KHONG_TON_TAI</code><br><code>ERROR CHUA_DANG_NHAP</code></td></tr>
    <tr><td><code>LEAVE_ROOM</code></td><td>Rời phòng chơi hiện tại (bảo toàn lịch sử đã đoán)</td><td><code>OK LEAVE_ROOM &lt;MÃ&gt;</code></td><td><code>ERROR CHUA_VAO_PHONG</code></td></tr>
    <tr><td><code>LIST_ROOMS</code></td><td>Liệt kê danh sách các mã phòng đang tồn tại</td><td><code>OK LIST_ROOMS &lt;mã1&gt;, &lt;mã2&gt;...</code></td><td>—</td></tr>
    <tr><td><code>CURRENT_ROOM</code></td><td>Truy vấn mã phòng hiện tại người chơi đang ở</td><td><code>OK CURRENT_ROOM &lt;MÃ&gt;</code></td><td><code>ERROR CHUA_DANG_NHAP</code></td></tr>
    <tr><td><code>QUIT</code></td><td>Ngắt kết nối chủ động và dọn dẹp tài nguyên socket</td><td><code>BYE</code></td><td>—</td></tr>
  </tbody>
</table>
<p class="caption-desc"><strong>Mô tả tổng quát Bảng 3.2:</strong> Bảng chuẩn hóa toàn bộ 12 lệnh trao đổi văn bản giữa máy khách và máy chủ, chia thành 3 nhóm: nhóm điều khiển phiên chơi (<code>JOIN</code>, <code>START</code>, <code>GUESS</code>, <code>QUIT</code>), nhóm tra cứu thống kê (<code>SCORE</code>, <code>HISTORY</code>, <code>STATS</code>) và nhóm quản lý đa phòng (<code>CREATE_ROOM</code>, <code>JOIN_ROOM</code>, <code>LEAVE_ROOM</code>, <code>LIST_ROOMS</code>, <code>CURRENT_ROOM</code>). Mỗi lệnh đều quy định rõ tiền tố phản hồi thành công (<code>OK</code>/<code>HIGHER</code>/<code>LOWER</code>/<code>WIN</code>/<code>BYE</code>) và mã lỗi chuẩn hóa bắt đầu bằng <code>ERROR</code>.</p>

<div class="page-break"></div>
<h2>3.4 Thiết kế dữ liệu và các thực thể Domain</h2>
<table class="booktabs">
  <caption>Bảng 3.3. Cấu trúc các thực thể dữ liệu nghiệp vụ chính của hệ thống.</caption>
  <thead>
    <tr>
      <th style="width: 22%;">Thực thể</th>
      <th style="width: 20%;">Kiểu dữ liệu</th>
      <th>Mô tả và ý nghĩa thiết kế</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><code>LuotDoan</code></td><td><code>record</code></td><td>Bản ghi bất biến: tên người chơi, số đoán, thời điểm (<code>LocalDateTime</code>), kết quả gợi ý</td></tr>
    <tr><td><code>TrangThaiVan</code></td><td><code>enum</code></td><td>Trạng thái vòng đời ván chơi: <code>WAITING</code>, <code>PLAYING</code>, <code>FINISHED</code></td></tr>
    <tr><td><code>GoiY</code></td><td><code>enum</code></td><td>Kết quả so sánh số đoán: <code>HIGHER</code>, <code>LOWER</code>, <code>CORRECT</code></td></tr>
    <tr><td><code>CheDoDoan</code></td><td><code>enum</code></td><td>Chế độ đoán của ván chơi: <code>DONG_THOI</code>, <code>LAN_LUOT</code></td></tr>
    <tr><td><code>KetQua&lt;T&gt;</code></td><td><code>sealed interface</code></td><td>Mô hình kết quả thống nhất: <code>ThanhCong&lt;T&gt;</code> hoặc <code>ThatBai&lt;T&gt;</code></td></tr>
    <tr><td><code>PhongChoi</code></td><td><code>class</code></td><td>Thực thể phòng chơi độc lập: có ván, bảng điểm, lịch sử và khóa đồng bộ riêng</td></tr>
  </tbody>
</table>
<p class="caption-desc"><strong>Mô tả tổng quát Bảng 3.3:</strong> Bảng trình bày 6 thực thể cốt lõi của tầng nghiệp vụ cùng kiểu dữ liệu Java 21 tương ứng. Việc tận dụng <code>record</code>, <code>enum</code> có hành vi và <code>sealed interface</code> giúp thu hẹp tập trạng thái hợp lệ ngay từ lúc biên dịch, ngăn ngừa lỗi dữ liệu không nhất quán khi nhiều luồng truy cập đồng thời.</p>

<h2>3.5 Thiết kế sơ đồ lớp UML</h2>
<div class="figure-box">
  <img src="{img_uml}" alt="Sơ đồ lớp UML">
  <div class="figure-caption">Hình 3.2. Sơ đồ lớp UML chi tiết của hệ thống trò chơi đoán số.</div>
</div>
<p class="caption-desc"><strong>Mô tả tổng quát Hình 3.2:</strong> Sơ đồ lớp UML thể hiện cấu trúc tĩnh, thuộc tính, phương thức chính và quan hệ phụ thuộc/hợp thành giữa các lớp trong dự án. Cụ thể, <code>GameServer</code> quản lý nhiều <code>PhongChoi</code> và khởi tạo <code>ClientHandler</code> cho mỗi kết nối từ <code>ClientUI</code>; mỗi <code>PhongChoi</code> đóng gói một phiên <code>Game</code> đồng bộ cùng các kho lưu trữ; toàn bộ phản hồi nghiệp vụ được chuẩn hóa qua cây phân cấp kín <code>KetQua&lt;T&gt;</code>.</p>

<h2>3.6 Thiết kế luồng xử lý và tương tác tuần tự</h2>
<div class="figure-box">
  <img src="{img_tuantu}" alt="Sơ đồ tuần tự">
  <div class="figure-caption">Hình 3.3. Sơ đồ tuần tự tương tác mạng giữa Máy khách và Máy chủ khi đoán số.</div>
</div>
<p class="caption-desc"><strong>Mô tả tổng quát Hình 3.3:</strong> Sơ đồ tuần tự mô tả đầy đủ vòng đời 4 bước tương tác thời gian thực giữa người chơi, <code>ClientUI</code>, <code>ClientHandler</code>, <code>PhongChoi</code>/<code>Game</code> và <code>KhoDuLieu</code>: từ khi gửi lệnh <code>JOIN</code> tham gia phòng, gửi số đoán <code>GUESS</code> vào vùng đồng bộ <code>synchronized Game.doanSo()</code> để ghi lịch sử và cộng điểm, nhận tin gợi ý hoặc broadcast thắng cuộc, cho tới lúc tra cứu <code>SCORE</code>/<code>HISTORY</code>/<code>STATS</code> qua Streams API.</p>

<!-- ==================== CHƯƠNG 4 ==================== -->
<div class="page-break"></div>
<div class="header-rule">
  <span>Chương 4. Cài đặt và thử nghiệm</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>

<div class="chapter-header">
  <div class="chapter-title">Chương 4. Cài đặt và thử nghiệm</div>
  <hr class="chapter-rule">
</div>

<div class="box-target">
  <div class="box-target-title">Mục tiêu chương</div>
  Mô tả môi trường triển khai thực tế, trình bày 5 kỹ thuật bắt buộc của Đề tài 30 kèm lý do lựa chọn và đoạn mã nguồn thực tế, giới thiệu giao diện máy khách Swing và tổng hợp kết quả kiểm thử tự động TDD với 103 test cases.
</div>

<h2>4.1 Môi trường triển khai</h2>
<p>Toàn bộ ứng dụng được hiện thực và kiểm thử trên môi trường thực tế:</p>
<ul>
  <li>Phần cứng: CPU Intel Core i5 / AMD Ryzen, RAM 8GB.</li>
  <li>Hệ điều hành: Microsoft Windows 11 64-bit.</li>
  <li>Nền tảng thực thi: Java OpenJDK 21 LTS (build 21.0.x).</li>
  <li>Công cụ quản lý mã nguồn: Git / GitHub, phân nhánh theo các tính năng chuẩn (<code>feat/f01</code> đến <code>feat/f21</code>) tại kho lưu trữ chính thức: <a href="https://github.com/datpro903-dau-24ct1/project-tro-choi-doan-so-nhieu-nguoi">https://github.com/datpro903-dau-24ct1/project-tro-choi-doan-so-nhieu-nguoi</a>.</li>
</ul>

<h2>4.2 Các kỹ thuật bắt buộc Đ30 và mã nguồn cốt lõi</h2>
<p>Theo đặc tả Đề tài 30, nhóm trình bày đủ <strong>5 kỹ thuật bắt buộc</strong> kèm giải thích lý do lựa chọn và đoạn mã nguồn thực tế, cùng kỹ thuật mở rộng phòng chống Deadlock:</p>

<h3>4.2.1 Socket đa luồng với bể luồng ExecutorService (GameServer &amp; ClientHandler)</h3>
<p><strong>Vì sao chọn:</strong> Thay vì tự tạo <code>new Thread()</code> không giới hạn dễ gây tràn bộ nhớ khi có nhiều kết nối, nhóm dùng <code>Executors.newFixedThreadPool(20)</code> để tái sử dụng luồng và xếp hàng an toàn khách thứ 21 trở đi; mọi <code>Socket</code>, <code>BufferedReader</code>, <code>PrintWriter</code> đều đóng tự động bằng <code>try-with-resources</code>.</p>

<div class="code-caption">Mã nguồn 4.1. Vòng lặp chấp nhận kết nối đa luồng và quản lý tài nguyên socket (GameServer.java &amp; ClientHandler.java)</div>
<div class="code-block"><span class="code-cm">// GameServer.java: thread-per-connection tren be luong co dinh 20 luong</span>
<span class="code-kw">while</span> (dangChay &amp;&amp; !serverSocket.isClosed()) {{
    <span class="code-kw">var</span> clientSocket = serverSocket.accept();
    dangKySocketClient(clientSocket);
    beLuong.submit(<span class="code-kw">new</span> ClientHandler(clientSocket, <span class="code-kw">this</span>));
}}

<span class="code-cm">// ClientHandler.java: try-with-resources dam bao dong socket &amp; luong I/O</span>
<span class="code-kw">try</span> (<span class="code-kw">var</span> socket = <span class="code-kw">this</span>.clientSocket;
     <span class="code-kw">var</span> in = <span class="code-kw">new</span> BufferedReader(<span class="code-kw">new</span> InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8));
     <span class="code-kw">var</span> out = <span class="code-kw">new</span> PrintWriter(socket.getOutputStream(), <span class="code-kw">true</span>, StandardCharsets.UTF_8)) {{
    String dong;
    <span class="code-kw">while</span> ((dong = in.readLine()) != <span class="code-kw">null</span>) {{
        out.println(server.xuLyDongLenh(dong, out, tenNguoiChoi));
    }}
}}</div>

<h3>4.2.2 Đồng bộ hóa trạng thái ván bằng synchronized (Game.java)</h3>
<p><strong>Vì sao chọn:</strong> Hai thao tác kiểm tra trạng thái ván (<code>PLAYING</code>) và chốt người thắng (<code>FINISHED</code>) phải thực hiện nguyên tử (atomic) trên cùng một khóa của đối tượng <code>Game</code>, đảm bảo khi 20 người đoán đúng cùng lúc chỉ có đúng 1 người thắng duy nhất.</p>

<div class="code-caption">Mã nguồn 4.2. Xử lý đồng bộ ván chơi và chốt người thắng đầu tiên (Game.java)</div>
<div class="code-block"><span class="code-kw">public synchronized</span> KetQua&lt;LuotDoan&gt; doanSo(String ten, <span class="code-kw">int</span> soDoan) {{
    <span class="code-kw">if</span> (trangThai != TrangThaiVan.PLAYING) {{
        <span class="code-kw">return new</span> KetQua.ThatBai&lt;&gt;(<span class="code-str">"VAN_DA_KET_THUC"</span>, <span class="code-str">"Ván không trong trạng thái chơi"</span>);
    }}
    GoiY goiY = GoiY.soSanh(soDoan, soBiMat);
    LuotDoan luot = <span class="code-kw">new</span> LuotDoan(ten, soDoan, LocalDateTime.now(), goiY);
    dsLuotDoan.add(luot);
    <span class="code-kw">if</span> (goiY == GoiY.CORRECT) {{
        <span class="code-kw">this</span>.nguoiThang = ten;
        <span class="code-kw">this</span>.trangThai = TrangThaiVan.FINISHED; <span class="code-cm">// Chot trang thai ngay lap tuc</span>
    }}
    <span class="code-kw">return new</span> KetQua.ThanhCong&lt;&gt;(luot, <span class="code-str">"Đoán thành công"</span>);
}}</div>

<h3>4.2.3 Enum trạng thái có trường và hành vi kiểm tra chuyển trạng thái (TrangThaiVan.java)</h3>
<p><strong>Vì sao chọn:</strong> Thay vì dùng hằng số chuỗi/số nguyên dễ sai sót, enum <code>TrangThaiVan</code> đóng gói sẵn quyền cho phép đoán và biểu thức <code>switch</code> chặn chuyển trạng thái ngược (<code>FINISHED &rarr; PLAYING</code>) hoặc nhảy cóc.</p>

<div class="code-caption">Mã nguồn 4.3. Enum trạng thái ván chơi với kiểm soát chuyển trạng thái hợp lệ (TrangThaiVan.java)</div>
<div class="code-block"><span class="code-kw">public enum</span> TrangThaiVan {{
    WAITING(<span class="code-kw">false</span>), PLAYING(<span class="code-kw">true</span>), FINISHED(<span class="code-kw">false</span>);
    <span class="code-kw">private final boolean</span> choPhepDoan;
    TrangThaiVan(<span class="code-kw">boolean</span> choPhepDoan) {{ <span class="code-kw">this</span>.choPhepDoan = choPhepDoan; }}
    <span class="code-kw">public boolean</span> coTheDoan() {{ <span class="code-kw">return</span> choPhepDoan; }}

    <span class="code-kw">public</span> KetQua&lt;TrangThaiVan&gt; chuyenSang(TrangThaiVan dich) {{
        <span class="code-kw">boolean</span> hopLe = <span class="code-kw">switch</span> (<span class="code-kw">this</span>) {{
            <span class="code-kw">case</span> WAITING -&gt; dich == PLAYING;
            <span class="code-kw">case</span> PLAYING -&gt; dich == FINISHED;
            <span class="code-kw">case</span> FINISHED -&gt; <span class="code-kw">false</span>;
        }};
        <span class="code-kw">return</span> hopLe ? <span class="code-kw">new</span> KetQua.ThanhCong&lt;&gt;(dich, <span class="code-str">"OK"</span>)
                     : <span class="code-kw">new</span> KetQua.ThatBai&lt;&gt;(<span class="code-str">"CHUYEN_TRANG_THAI_SAI"</span>, <span class="code-str">"Chuyen sai trang thai"</span>);
    }}
}}</div>

<h3>4.2.4 Record lượt đoán bất biến kèm compact constructor (LuotDoan.java)</h3>
<p><strong>Vì sao chọn:</strong> Sử dụng <code>record</code> (Java 21 – Chương 6) tự sinh <code>equals</code>/<code>hashCode</code>, đảm bảo dữ liệu lượt đoán bất biến khi chia sẻ giữa nhiều luồng mạng và tự động kiểm tra ràng buộc đầu vào ngay lúc khởi tạo.</p>

<div class="code-caption">Mã nguồn 4.4. Record LuotDoan bất biến kiểm tra hợp lệ bằng compact constructor (LuotDoan.java)</div>
<div class="code-block"><span class="code-kw">public record</span> LuotDoan(String nguoiChoi, <span class="code-kw">int</span> soDoan, LocalDateTime thoiDiem, GoiY ketQuaGoiY) {{
    <span class="code-kw">public</span> LuotDoan {{
        <span class="code-kw">if</span> (nguoiChoi == <span class="code-kw">null</span> || nguoiChoi.isBlank())
            <span class="code-kw">throw new</span> IllegalArgumentException(<span class="code-str">"Ten nguoi choi khong duoc rong"</span>);
        <span class="code-kw">if</span> (thoiDiem == <span class="code-kw">null</span> || ketQuaGoiY == <span class="code-kw">null</span>)
            <span class="code-kw">throw new</span> IllegalArgumentException(<span class="code-str">"Thoi diem va goi y khong duoc null"</span>);
        nguoiChoi = nguoiChoi.strip();
    }}
}}</div>

<h3>4.2.5 Map điểm đồng thời và thống kê bằng Streams API (KhoBangDiem &amp; ThongKeService)</h3>
<p><strong>Vì sao chọn:</strong> <code>ConcurrentHashMap.merge(ten, 1, Integer::sum)</code> giúp cộng điểm an toàn không mất cập nhật; kết hợp <code>Comparator.comparing(...).reversed().thenComparing(...)</code> để xếp hạng điểm giảm dần, đồng điểm theo tên A–Z; <code>ThongKeService</code> dùng Stream/IntStream loại bỏ ván chưa có người thắng và tránh lỗi chia cho 0 bằng <code>OptionalDouble.orElse(0.0)</code>.</p>

<div class="code-caption">Mã nguồn 4.5. Cộng điểm nguyên tử bằng Map.merge và thống kê bằng Streams API (KhoBangDiem.java &amp; ThongKeService.java)</div>
<div class="code-block"><span class="code-cm">// KhoBangDiem.java: cong diem an toan luong voi merge</span>
<span class="code-kw">private final</span> Map&lt;String, Integer&gt; bangDiem = <span class="code-kw">new</span> ConcurrentHashMap&lt;&gt;();
<span class="code-kw">public synchronized</span> KetQua&lt;Integer&gt; congDiemThang(String ten) {{
    <span class="code-kw">int</span> diemMoi = bangDiem.merge(ten.strip(), <span class="code-num">1</span>, Integer::sum);
    <span class="code-kw">return new</span> KetQua.ThanhCong&lt;&gt;(diemMoi, <span class="code-str">"Da cong 1 diem"</span>);
}}

<span class="code-cm">// ThongKeService.java: tinh trung binh so luot moi van bang Streams API</span>
<span class="code-kw">public double</span> tinhTrungBinhSoLuotMoiVan(List&lt;Game&gt; danhSachVan) {{
    <span class="code-kw">return</span> danhSachVan.stream()
            .filter(Game::daCoNguoiThang)
            .mapToInt(Game::getSoLuotDoan)
            .average()
            .orElse(<span class="code-num">0.0</span>);
}}</div>

<h3>4.2.6 Mở rộng F21: Sắp xếp khóa cố định chống Deadlock (QuanLyPhongChoi.java)</h3>
<p><strong>Vì sao chọn:</strong> Khi hai người chơi đồng thời chuyển chéo giữa phòng A &harr; phòng B, áp dụng Công thức (2.5) sắp xếp khóa theo thứ tự từ điển của mã phòng triệt tiêu hoàn toàn chu trình chờ (Circular Wait).</p>

<div class="code-caption">Mã nguồn 4.6. Thuật toán Lock Ordering chống Deadlock khi chuyển phòng (QuanLyPhongChoi.java)</div>
<div class="code-block"><span class="code-kw">public</span> KetQua&lt;Void&gt; chuyenPhong(String maCu, String maMoi, String ten) {{
    <span class="code-kw">var</span> pCu = dsPhong.get(maCu.toUpperCase());
    <span class="code-kw">var</span> pMoi = dsPhong.get(maMoi.toUpperCase());
    <span class="code-kw">if</span> (pCu == <span class="code-kw">null</span> || pMoi == <span class="code-kw">null</span>) <span class="code-kw">return new</span> KetQua.ThatBai&lt;&gt;(<span class="code-str">"PHONG_KHONG_TON_TAI"</span>, <span class="code-str">"..."</span>);

    <span class="code-cm">// Sap xep khoa theo thu tu tu dien co dinh (Lock Ordering Rule - Cong thuc 2.5)</span>
    PhongChoi khoa1 = maCu.compareTo(maMoi) &lt; <span class="code-num">0</span> ? pCu : pMoi;
    PhongChoi khoa2 = maCu.compareTo(maMoi) &lt; <span class="code-num">0</span> ? pMoi : pCu;

    <span class="code-kw">synchronized</span> (khoa1) {{
        <span class="code-kw">synchronized</span> (khoa2) {{
            pCu.xoaNguoiChoi(ten);
            <span class="code-kw">var</span> kq = pMoi.themNguoiChoi(ten);
            <span class="code-kw">if</span> (kq <span class="code-kw">instanceof</span> KetQua.ThanhCong) {{
                nguoiChoiThuocPhong.put(ten, maMoi);
            }}
            <span class="code-kw">return</span> kq;
        }}
    }}
}}</div>

<h2>4.3 Giao diện máy khách ClientUI</h2>
<p>Giao diện người dùng <code>ClientUI</code> được lập trình bằng thư viện Java Swing tiêu chuẩn (Hình 4.1). Cửa sổ gồm ba khu vực chính: khu vực cấu hình kết nối (nhập Host, Port, Tên và nút <strong>Kết nối</strong>), vùng nhật ký trung tâm (<code>JTextArea</code> bọc trong <code>JScrollPane</code> hiển thị kết quả nhiều dòng không bị cắt xén), và thanh thao tác phía dưới gồm ô nhập <strong>Số đoán</strong> cùng các nút <strong>Đoán</strong>, <strong>Mở ván</strong>, <strong>Bảng điểm</strong>, <strong>Lịch sử</strong>, <strong>Thống kê</strong>, <strong>Thoát</strong> và thanh trạng thái. Luồng đọc mạng từ máy chủ được tách biệt trên một <code>Thread</code> riêng và cập nhật giao diện qua <code>SwingUtilities.invokeLater()</code> để cửa sổ luôn mượt mà, không bị treo khi chờ tin broadcast.</p>

<div class="figure-box">
  <img src="{img_clientui}" alt="Giao diện máy khách ClientUI Swing">
  <div class="figure-caption">Hình 4.1. Giao diện máy khách ClientUI (Java Swing) với các khu vực kết nối, nhật ký và nút chức năng.</div>
</div>
<p class="caption-desc"><strong>Mô tả tổng quát Hình 4.1:</strong> Ảnh chụp màn hình thực tế của ứng dụng <code>ClientUI</code> khi khởi chạy trên Windows 11. Bố cục gồm thanh trên cùng nhập địa chỉ IP/cổng/tên người chơi (mặc định <code>127.0.0.1:8888</code>), khung nhật ký trung tâm hiển thị toàn bộ thông báo từ máy chủ cùng bảng điểm – thống kê nhiều dòng, và hàng nút điều khiển ở đáy cửa sổ giúp người chơi thao tác trực quan mà không cần nhớ cú pháp dòng lệnh.</p>

<h2>4.4 Kiểm thử hệ thống theo TDD với 103 test cases</h2>
<p>Toàn bộ hệ thống được xây dựng và kiểm thử nghiêm ngặt theo phương pháp TDD với 25 lớp kiểm thử tự động JUnit 5, bao phủ 103 ca kiểm thử (chạy lặp 5 lần liên tiếp bằng <code>.\\kiemthu.bat</code> đều đạt 100%):</p>

<table class="booktabs">
  <caption>Bảng 4.1. Tổng hợp kết quả kiểm thử tự động hệ thống bằng JUnit 5.</caption>
  <thead>
    <tr>
      <th style="width: 34%;">Lớp kiểm thử</th>
      <th style="width: 13%; text-align: center;">Số ca test</th>
      <th>Mục tiêu kiểm thử &amp; Trường hợp biên</th>
      <th style="width: 15%; text-align: center;">Kết quả</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><code>GameDongThoiTest</code></td><td style="text-align: center;">4</td><td>100 luồng cùng đoán số, tranh chấp thắng/thua, bảo đảm đúng 1 người thắng duy nhất</td><td style="text-align: center; font-weight: bold;">100% ĐẠT</td></tr>
    <tr><td><code>GameTest</code> &amp; <code>LuotDoanTest</code></td><td style="text-align: center;">10</td><td>Bảo vệ biên ngoài khoảng, số âm, tên null, tính bất biến của record</td><td style="text-align: center; font-weight: bold;">100% ĐẠT</td></tr>
    <tr><td><code>ClientHandlerVaBeLuongTest</code></td><td style="text-align: center;">4</td><td>Bể luồng 20 kết nối, hàng đợi khách thứ 21, giải phóng tài nguyên socket</td><td style="text-align: center; font-weight: bold;">100% ĐẠT</td></tr>
    <tr><td><code>QuanLyPhongVaDaPhongTest</code></td><td style="text-align: center;">6</td><td>Tạo trùng phòng, một người 2 phòng, 40 luồng chuyển chéo không Deadlock</td><td style="text-align: center; font-weight: bold;">100% ĐẠT</td></tr>
    <tr><td><code>GioiHanThoiGianVanTest</code></td><td style="text-align: center;">4</td><td>Tự động đóng ván khi hết giờ với Future, tranh chấp hết giờ và đoán trúng</td><td style="text-align: center; font-weight: bold;">100% ĐẠT</td></tr>
    <tr><td><code>CheDoDoanLanLuotTest</code></td><td style="text-align: center;">4</td><td>Đoán theo vòng xoay ArrayDeque, tự chuyển lượt khi rớt mạng</td><td style="text-align: center; font-weight: bold;">100% ĐẠT</td></tr>
    <tr><td><code>NgatKetNoiVaDonDepTaiNguyenTest</code></td><td style="text-align: center;">4</td><td>Rớt mạng đột ngột bảo toàn lịch sử và điểm số, thu hồi socket an toàn</td><td style="text-align: center; font-weight: bold;">100% ĐẠT</td></tr>
    <tr><td>Các lớp kiểm thử khác (17 lớp)</td><td style="text-align: center;">67</td><td>Kiểm tra toàn diện Stream thống kê, bảng điểm, UI Swing, broadcast, giao thức Socket</td><td style="text-align: center; font-weight: bold;">100% ĐẠT</td></tr>
    <tr><td><strong>TỔNG CỘNG (25 lớp test)</strong></td><td style="text-align: center; font-weight: bold;">103</td><td><strong>Bao phủ 100% yêu cầu chức năng và tình huống biên từ F01 đến F21</strong></td><td style="text-align: center; font-weight: bold;">103/103 ĐẠT</td></tr>
  </tbody>
</table>
<p class="caption-desc"><strong>Mô tả tổng quát Bảng 4.1:</strong> Bảng tổng hợp kết quả thực thi toàn bộ 25 bộ kiểm thử tự động (103 test cases) bằng JUnit 5. Các nhóm kiểm thử quan trọng nhất tập trung vào bài toán đồng thời (100 luồng cùng đoán, 40 luồng chuyển phòng chéo 2.000 lần), xử lý rớt mạng đột ngột và kiểm thử giao diện Swing; tất cả đều đạt tỷ lệ thành công 100% qua 5 lượt kiểm thử lặp liên tiếp.</p>

<!-- ==================== CHƯƠNG 5 ==================== -->
<div class="page-break"></div>
<div class="header-rule">
  <span>Chương 5. Kết quả, đánh giá và kết luận</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>

<div class="chapter-header">
  <div class="chapter-title">Chương 5. Kết quả, đánh giá và kết luận</div>
  <hr class="chapter-rule">
</div>

<div class="box-target">
  <div class="box-target-title">Mục tiêu chương</div>
  Đối chiếu kết quả đạt được so với mục tiêu ban đầu, trình bày độ đo định lượng, bàn luận chuyên sâu về đồng thời và Deadlock, minh bạch phân công đóng góp của nhóm, đồng thời tổng kết bài học kinh nghiệm và hướng phát triển tương lai.
</div>

<h2>5.1 Kết quả đạt được đối chiếu mục tiêu</h2>
<p>Hệ thống đã hoàn thành trọn vẹn toàn bộ các mục tiêu đặt ra trong Chương 1:</p>
<ul>
  <li>Hoàn thành 100% khối lượng công việc của 21 chức năng (từ <code>F01</code> đến <code>F21</code>) theo bảng phân công Đề tài 30.</li>
  <li>Máy chủ <code>GameServer</code> chạy ổn định, quản lý đồng thời nhiều phòng chơi độc lập, hỗ trợ cả chế độ đoán lần lượt lẫn đồng thời và hẹn giờ đóng ván tự động.</li>
  <li>Giao diện người dùng <code>ClientUI</code> hiển thị trực quan bảng xếp hạng, lịch sử đoán và bảng thống kê định dạng rõ ràng, hỗ trợ khởi chạy nhanh cả Server lẫn 2 Client bằng <code>.\\chay.bat</code>.</li>
  <li>Toàn bộ 103 bài kiểm thử đơn vị và tích hợp đều vượt qua thành công trong khoảng 4,5–5,1 giây mỗi lượt, vượt qua 5/5 lượt kiểm thử đa luồng liên tiếp bằng <code>.\\kiemthu.bat</code>.</li>
</ul>

<h2>5.2 Độ đo đánh giá định lượng</h2>
<table class="booktabs">
  <caption>Bảng 5.1. Bảng số liệu thống kê định lượng của hệ thống.</caption>
  <thead>
    <tr>
      <th style="width: 38%;">Chỉ số đánh giá</th>
      <th style="width: 24%;">Giá trị đạt được</th>
      <th>Ý nghĩa thực tiễn</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Số lượng chức năng hoàn thành</td><td>21 / 21 chức năng (100%)</td><td>Đạt trọn vẹn cả phần Lõi, phần Phải làm và phần Mở rộng</td></tr>
    <tr><td>Số ca kiểm thử tự động (JUnit 5)</td><td>103 / 103 test cases (100%)</td><td>Bao phủ mọi tình huống biên, kiểm chứng 5/5 lượt đa luồng ĐẠT</td></tr>
    <tr><td>Thời gian chạy toàn bộ 103 test cases</td><td>~4,5 – 5,1 giây / lượt</td><td>Hiệu năng xử lý nghiệp vụ và kiểm thử mạng cục bộ nhanh</td></tr>
    <tr><td>Số kết nối đồng thời phục vụ tối đa</td><td>20 luồng (bể luồng cố định)</td><td>Phục vụ trơn tru nhiều nhóm người chơi song song, khách thứ 21 xếp hàng an toàn</td></tr>
    <tr><td>Khả năng chống Deadlock khi chuyển phòng</td><td>Tuyệt đối (0% lỗi bế tắc)</td><td>Được chứng minh thực nghiệm qua 40 luồng chuyển chéo 2.000 lần</td></tr>
  </tbody>
</table>
<p class="caption-desc"><strong>Mô tả tổng quát Bảng 5.1:</strong> Bảng lượng hóa mức độ hoàn thiện và độ tin cậy của hệ thống qua 5 tiêu chí đo lường thực tế. Số liệu khẳng định chương trình không chỉ hoàn thành đủ 21/21 chức năng mà còn đạt độ ổn định cao dưới tải đa luồng với thời gian phản hồi nhanh và không phát sinh bế tắc tài nguyên.</p>

<h2>5.3 Bàn luận chuyên sâu về đồng thời và Deadlock</h2>
<p>Trong quá trình cài đặt <code>F21</code> (nhiều phòng chơi song song), thách thức lớn nhất là nguy cơ Deadlock khi hai người chơi cùng lúc chuyển chéo từ phòng A sang phòng B và ngược lại. Nhờ áp dụng nguyên lý <strong>Lock Ordering Rule</strong> theo Công thức (2.5), hệ thống triệt tiêu hoàn toàn chu trình chờ đợi vòng tròn (<em>Circular Wait</em>). Thực nghiệm 40 luồng chuyển đổi phòng chéo nhau liên tục 2.000 lần đã chứng minh ứng dụng không hề bị treo luồng hay suy giảm hiệu năng.</p>

<h2>5.4 Hạn chế của hệ thống</h2>
<p>Bên cạnh những kết quả đạt được, hệ thống vẫn còn một số điểm hạn chế thuộc phạm vi thiết kế ban đầu:</p>
<ul>
  <li>Dữ liệu bảng điểm và lịch sử lưu trữ trong bộ nhớ chính (RAM), khi khởi động lại máy chủ dữ liệu sẽ được làm mới (chưa tích hợp cơ sở dữ liệu quan hệ bền vững).</li>
  <li>Kết nối Socket TCP là văn bản thuần (plaintext), phù hợp với môi trường mạng nội bộ LAN/Localhost nhưng chưa tích hợp mã hóa SSL/TLS cho môi trường Internet công cộng.</li>
</ul>

<h2>5.5 Phân công, hệ số đóng góp và lịch sử phiên bản Git</h2>
<p>Hai thành viên trong nhóm phân chia công việc song song theo kiến trúc 3 tầng, tự đề xuất hệ số đóng góp cá nhân ngang bằng nhau (<strong>1,0 / 1,0</strong>) theo tiêu chí đánh giá học phần:</p>

<table class="booktabs">
  <caption>Bảng 5.2. Phân công công việc và đề xuất hệ số đóng góp cá nhân.</caption>
  <thead>
    <tr>
      <th style="width: 19%;">Thành viên</th>
      <th style="width: 22%;">Các chức năng phụ trách</th>
      <th>Khối lượng công việc chính</th>
      <th style="width: 13%; text-align: center;">Hệ số đề xuất</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Trần Thanh Bình</strong></td>
      <td><code>F01</code> (chung), <code>F06</code>, <code>F07</code>, <code>F08</code>, <code>F09</code>, <code>F10</code>, <code>F11</code>, <code>F17</code>, <code>F18</code>, <code>F21</code></td>
      <td>Hạ tầng mạng TCP (<code>GameServer</code>, <code>ClientHandler</code>, <code>SoNguoiChoiOnline</code>), giao diện Swing (<code>ClientUI</code>), broadcast, xử lý rớt mạng, đa phòng chơi song song chống Deadlock (<code>PhongChoi</code>, <code>QuanLyPhongChoi</code>), soạn thảo báo cáo &amp; phiếu khai báo AI.</td>
      <td style="text-align: center; font-weight: bold;">1,0</td>
    </tr>
    <tr>
      <td><strong>Huỳnh Tiến Đạt</strong></td>
      <td><code>F01</code> (chung), <code>F02</code>–<code>F05</code>, <code>F12</code>–<code>F16</code>, <code>F19</code>, <code>F20</code></td>
      <td>Tầng Nghiệp vụ &amp; Lưu trữ (<code>Game</code>, <code>LuotDoan</code>, <code>TrangThaiVan</code>, <code>GoiY</code>, <code>CheDoDoan</code>), bảng điểm <code>KhoBangDiem</code>, lịch sử <code>KhoLichSuDoan</code>, thống kê <code>ThongKeService</code>, chế độ đoán lần lượt <code>ArrayDeque</code>, hẹn giờ đóng ván, kịch bản <code>chay.bat</code> / <code>kiemthu.bat</code> và rà soát báo cáo.</td>
      <td style="text-align: center; font-weight: bold;">1,0</td>
    </tr>
  </tbody>
</table>
<p class="caption-desc"><strong>Mô tả tổng quát Bảng 5.2:</strong> Bảng minh bạch hóa phạm vi đảm nhiệm của từng sinh viên theo phân tầng kiến trúc: Trần Thanh Bình phụ trách Tầng Mạng, Giao diện Swing và điều phối đa phòng; Huỳnh Tiến Đạt phụ trách Tầng Nghiệp vụ, Kho lưu trữ, Streams thống kê, đoán lần lượt, hẹn giờ và hệ thống kịch bản kiểm thử tự động. Cả hai đều đóng góp ngang bằng với hệ số đề xuất 1,0.</p>

<p>Toàn bộ quá trình phát triển được quản lý bằng Git theo mô hình nhánh tính năng (<code>feat/fXX</code>) và gộp nhánh giữ lịch sử (<code>git merge --no-ff</code>). Bảng 5.3 tóm tắt các mốc phát triển chính trên kho GitHub:</p>

<table class="booktabs">
  <caption>Bảng 5.3. Tóm tắt lịch sử phiên bản Git theo các mốc phát triển chính.</caption>
  <thead>
    <tr>
      <th style="width: 16%;">Thời gian</th>
      <th style="width: 24%;">Nhánh / Mốc commit</th>
      <th style="width: 18%;">Thành viên</th>
      <th>Nội dung hoàn thành</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>14/11/2026</td><td><code>feat/f01</code> – <code>feat/f06</code>, <code>feat/f08</code></td><td>Huỳnh Tiến Đạt</td><td>Khởi tạo kiến trúc 3 tầng, chốt giao thức F01, lớp <code>Game</code>, kiểm thử đồng thời F05, <code>GameServer</code> &amp; bể luồng F08.</td></tr>
    <tr><td>14/11/2026</td><td><code>feat/f07-f09-f10-f11</code> (<code>58da196</code>)</td><td>Trần Thanh Bình</td><td>Sổ online <code>ConcurrentHashMap</code>, broadcast, mở ván chơi và giao diện máy khách Swing <code>ClientUI</code>.</td></tr>
    <tr><td>15/11/2026</td><td><code>feat/f12</code> – <code>feat/f16</code>, <code>feat/f20</code>, <code>feat/f19</code></td><td>Huỳnh Tiến Đạt</td><td>Nhận lượt đoán qua mạng, chốt thắng, bảng điểm, lịch sử phòng thủ, thống kê Streams, hẹn giờ ván và chế độ đoán lần lượt.</td></tr>
    <tr><td>15/11/2026</td><td><code>feat/f17-f18</code> (<code>0b458d1</code>)</td><td>Trần Thanh Bình</td><td>Hiển thị SCORE/HISTORY/STATS bằng Text Block trên <code>ClientUI</code> và xử lý ngắt kết nối dọn dẹp tài nguyên.</td></tr>
    <tr><td>16/11/2026</td><td><code>feat/f21</code> (<code>6064740</code>, <code>b20e5c5</code>)</td><td>Trần Thanh Bình</td><td>Đa phòng chơi song song chống Deadlock (Lock Ordering), hoàn thiện bộ 103 test cases và bản báo cáo đầu tiên.</td></tr>
    <tr><td>16/11 – 06/12/2026</td><td><code>e2ffb1a</code> &rarr; mới nhất</td><td>Huỳnh Tiến Đạt</td><td>Bổ sung hàm <code>main</code> cho <code>GameServer</code>, nút Mở ván trên <code>ClientUI</code>, kịch bản <code>chay.bat</code>, <code>kiemthu.bat</code> và hoàn thiện báo cáo chuẩn 5 chương.</td></tr>
  </tbody>
</table>
<p class="caption-desc"><strong>Mô tả tổng quát Bảng 5.3:</strong> Bảng ghi nhận lộ trình phát triển liên tục theo từng ngày và từng nhánh chức năng trên kho GitHub chính thức của nhóm. Lịch sử commit thể hiện sự phối hợp song song, đều đặn giữa hai thành viên, từ xây dựng khung lõi, phát triển tính năng đến kiểm thử tự động và hoàn thiện tài liệu.</p>

<h2>5.6 Kết luận, bài học rút ra và hướng phát triển</h2>
<p><strong>Kết luận:</strong> Sau quá trình nghiên cứu và triển khai nghiêm túc, nhóm sinh viên <strong>Trần Thanh Bình</strong> và <strong>Huỳnh Tiến Đạt</strong> đã hoàn thành trọn vẹn bài tập lớn môn Lập trình Java nâng cao (AJP20101) với Đề tài 30: "Trò chơi đoán số nhiều người qua mạng TCP". Hệ thống vận hành ổn định, đạt 21/21 chức năng và 103/103 ca kiểm thử tự động thành công.</p>

<p><strong>Bài học kinh nghiệm rút ra:</strong></p>
<ol>
  <li><strong>Sức mạnh của phương pháp TDD:</strong> Viết test trước giúp định hình rõ ràng giao diện hàm, sớm phát hiện các lỗi biên (chia cho 0, rớt mạng, tranh chấp thắng/thua) và giúp tái cấu trúc mã nguồn tự tin hơn.</li>
  <li><strong>Giá trị của kiến trúc 3 tầng sạch:</strong> Tách rời tầng nghiệp vụ khỏi socket và giao diện Swing giúp kiểm thử logic độc lập, dễ dàng bảo trì hoặc nâng cấp giao thức truyền thông.</li>
  <li><strong>Kỹ năng kiểm soát đa luồng và Deadlock:</strong> Lựa chọn đúng công cụ đồng bộ hóa (<code>synchronized</code> phạm vi hẹp, <code>ConcurrentHashMap</code>, <code>Lock Ordering</code>) là yếu tố quyết định độ tin cậy của ứng dụng mạng nhiều người dùng.</li>
</ol>

<p><strong>Hướng phát triển trong tương lai:</strong></p>
<ul>
  <li>Tích hợp cơ sở dữ liệu quan hệ (PostgreSQL hoặc SQLite qua JDBC) để lưu trữ bền vững bảng điểm và lịch sử chơi qua nhiều phiên khởi động máy chủ.</li>
  <li>Mở rộng giao diện Web sử dụng giao thức WebSocket để người chơi có thể tham gia trực tiếp trên trình duyệt điện thoại hoặc máy tính.</li>
  <li>Bổ sung lớp bảo mật mã hóa đường truyền bằng <code>SSLSocket</code> / <code>SSLServerSocket</code> (TLS) và cơ chế xác thực tài khoản người chơi khi triển khai trên mạng Internet.</li>
</ul>

<!-- ==================== TÀI LIỆU THAM KHẢO ==================== -->
<div class="page-break"></div>
<div class="header-rule">
  <span>Tài liệu tham khảo</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>
<div class="preface-title">Tài liệu tham khảo</div>

<p class="no-indent">Toàn bộ tài liệu dưới đây đều là tài liệu học thuật và tài liệu kỹ thuật chính thức có thật, được nhóm trực tiếp tra cứu và vận dụng trong quá trình xây dựng 21 chức năng của hệ thống:</p>

<ol>
  <li><strong>[TL1]</strong> TS. Đỗ Phúc Hảo. <em>Bài giảng Lập trình Java nâng cao (AJP20101) – Chương 1 đến Chương 6</em> (Lập trình hướng đối tượng nâng cao, Collections &amp; Streams API, Ngoại lệ &amp; I/O, Đa luồng &amp; Đồng bộ hóa, Lập trình mạng Socket TCP, Các tính năng Java 21). Khoa Công nghệ Thông tin, Trường Đại học Kiến trúc Đà Nẵng, 2026.</li>
  <li><strong>[TL2]</strong> Joshua Bloch. <em>Effective Java</em> (3rd Edition). Addison-Wesley Professional, 2018. (ISBN: 978-0-13-468599-1) — Tham khảo Item 17 (Minimize mutability), Item 34 (Use enums instead of int constants), Item 50 (Make defensive copies when needed), Item 81 (Prefer concurrency utilities to wait and notify).</li>
  <li><strong>[TL3]</strong> Brian Goetz, Tim Peierls, Joshua Bloch, Joseph Bowbeer, David Holmes, and Doug Lea. <em>Java Concurrency in Practice</em>. Addison-Wesley Professional / Pearson Education, 2006. (ISBN: 978-0-321-34960-6) — Tham khảo Chapter 2 (Thread Safety &amp; Intrinsic Locks), Chapter 5 (ConcurrentHashMap), Chapter 6 (Executor Framework &amp; Future), Chapter 10 (Avoiding Liveness Hazards – Lock Ordering Deadlock).</li>
  <li><strong>[TL4]</strong> Martin Fowler. <em>Patterns of Enterprise Application Architecture</em>. Addison-Wesley, 2002. (ISBN: 978-0-321-12742-6) — Tham khảo mô hình phân tầng Layering và Repository Pattern tách biệt tầng Nghiệp vụ khỏi tầng Lưu trữ &amp; Giao diện.</li>
  <li><strong>[TL5]</strong> Oracle Corporation. <em>Java Platform, Standard Edition 21 API Specification</em>. Truy cập tại: <a href="https://docs.oracle.com/en/java/javase/21/docs/api/">https://docs.oracle.com/en/java/javase/21/docs/api/</a> (gói <code>java.net</code>, <code>java.io</code>, <code>java.util.concurrent</code>, <code>java.util.stream</code>, <code>java.util.ArrayDeque</code>, <code>java.time.LocalDateTime</code>), 2023.</li>
  <li><strong>[TL6]</strong> Oracle Corporation. <em>The Java Tutorials – Creating a GUI With Swing &amp; Concurrency in Swing (Event Dispatch Thread)</em>. Truy cập tại: <a href="https://docs.oracle.com/javase/tutorial/uiswing/concurrency/">https://docs.oracle.com/javase/tutorial/uiswing/concurrency/</a>, 2023.</li>
  <li><strong>[TL7]</strong> JUnit Team. <em>JUnit 5 User Guide (Version 5.10.x) – Writing Tests &amp; Console Launcher</em>. Truy cập tại: <a href="https://junit.org/junit5/docs/current/user-guide/">https://junit.org/junit5/docs/current/user-guide/</a>, 2024.</li>
  <li><strong>[TL8]</strong> Oracle Corporation. <em>JEP 395: Records</em> &amp; <em>JEP 409: Sealed Classes</em> &amp; <em>JEP 441: Pattern Matching for switch</em>. OpenJDK Official Proposals, <a href="https://openjdk.org/jeps/395">https://openjdk.org/jeps/395</a>, <a href="https://openjdk.org/jeps/409">https://openjdk.org/jeps/409</a>, <a href="https://openjdk.org/jeps/441">https://openjdk.org/jeps/441</a>.</li>
</ol>

<div class="page-break"></div>
<table class="booktabs">
  <caption>Bảng T.1. Đối chiếu chi tiết nguồn tài liệu tham khảo theo từng chức năng (F01–F21).</caption>
  <thead>
    <tr>
      <th style="width: 14%;">Chức năng</th>
      <th style="width: 30%;">Lớp / Kỹ thuật triển khai</th>
      <th style="width: 15%;">Tài liệu</th>
      <th>Phần / Mục / API tham khảo cụ thể</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>F01, F06, F11, F12, F18</strong></td><td>Giao thức văn bản TCP, <code>GameServer</code>, <code>ClientHandler</code>, <code>LoiLenhDoanException</code>, đóng tài nguyên</td><td>[TL1], [TL5]</td><td>[TL1] Chương 3 (try-with-resources, ngoại lệ tự định nghĩa) &amp; Chương 5 (Socket TCP); [TL5] <code>java.net.ServerSocket</code>, <code>Socket</code>, <code>BufferedReader</code>, <code>PrintWriter</code> (auto-flush).</td></tr>
    <tr><td><strong>F02</strong></td><td><code>TrangThaiVan</code>, <code>GoiY</code>, <code>KetQua&lt;T&gt;</code></td><td>[TL1], [TL2], [TL8]</td><td>[TL1] Chương 1 &amp; Chương 6; [TL2] Item 34 (Enum có trường và hành vi); [TL8] JEP 409 (<code>sealed interface</code>) &amp; JEP 441 (<code>switch</code> expression).</td></tr>
    <tr><td><strong>F03</strong></td><td><code>LuotDoan</code> bất biến kèm compact constructor</td><td>[TL1], [TL2], [TL8]</td><td>[TL1] Chương 6 (Java 21 <code>record</code>); [TL2] Item 17 (Immutability); [TL8] JEP 395 (Records &amp; compact constructor validation).</td></tr>
    <tr><td><strong>F04, F05, F13</strong></td><td><code>Game</code> đồng bộ <code>synchronized doanSo()</code>, kiểm thử đồng thời không qua mạng</td><td>[TL1], [TL3], [TL4], [TL7]</td><td>[TL1] Chương 4 (Đồng bộ hóa luồng); [TL3] Chapter 2 (Intrinsic Locks &amp; Atomicity); [TL4] Tách tầng nghiệp vụ; [TL7] JUnit 5 Assertions &amp; <code>CountDownLatch</code>.</td></tr>
    <tr><td><strong>F07, F17</strong></td><td>Giao diện Swing <code>ClientUI</code>, luồng đọc mạng riêng, hiển thị Text Block</td><td>[TL1], [TL6]</td><td>[TL1] Chương 5 &amp; Chương 6 (Text Blocks <code>&quot;&quot;&quot;...&quot;&quot;&quot;</code>); [TL6] Concurrency in Swing (<code>SwingUtilities.invokeLater</code>, Event Dispatch Thread).</td></tr>
    <tr><td><strong>F08</strong></td><td>Bể luồng <code>ExecutorService</code> phục vụ nhiều máy khách</td><td>[TL1], [TL3], [TL5]</td><td>[TL1] Chương 4 (Thread Pool); [TL3] Chapter 6 (Task Execution &amp; <code>ExecutorService</code>); [TL5] <code>Executors.newFixedThreadPool(20)</code>.</td></tr>
    <tr><td><strong>F09, F10</strong></td><td><code>SoNguoiChoiOnline</code> và phát tin broadcast an toàn luồng</td><td>[TL1], [TL2], [TL3], [TL5]</td><td>[TL1] Chương 2 &amp; Chương 4; [TL2] Item 81; [TL3] Chapter 5 (<code>ConcurrentHashMap</code>); [TL5] <code>ConcurrentHashMap.putIfAbsent()</code>.</td></tr>
    <tr><td><strong>F14, F15</strong></td><td><code>KhoBangDiem</code> (<code>merge</code>, <code>Comparator</code>) &amp; <code>KhoLichSuDoan</code> (sao chép phòng thủ)</td><td>[TL1], [TL2], [TL5]</td><td>[TL1] Chương 2 (Collections &amp; Comparator); [TL2] Item 50 (Defensive copies); [TL5] <code>Map.merge()</code>, <code>Comparator.comparing().reversed().thenComparing()</code>, <code>List.copyOf()</code>.</td></tr>
    <tr><td><strong>F16</strong></td><td><code>ThongKeService</code> thống kê trung bình lượt/ván và lượt/người</td><td>[TL1], [TL5]</td><td>[TL1] Chương 2 (Java Streams API); [TL5] <code>java.util.stream.Stream</code>, <code>IntStream.average()</code>, <code>Collectors.groupingBy()</code>, <code>OptionalDouble.orElse(0.0)</code>.</td></tr>
    <tr><td><strong>F19</strong></td><td>Chế độ đoán lần lượt theo vòng <code>CheDoDoan.LAN_LUOT</code></td><td>[TL1], [TL5]</td><td>[TL1] Chương 2 (Queue/Deque); [TL5] <code>java.util.ArrayDeque</code> (<code>peek</code>, <code>poll</code>, <code>offer</code> độ phức tạp O(1)).</td></tr>
    <tr><td><strong>F20</strong></td><td>Hẹn giờ đóng ván tự động khi hết thời gian</td><td>[TL1], [TL3], [TL5]</td><td>[TL1] Chương 4 (Executor &amp; Future); [TL3] Chapter 6 &amp; Chapter 7 (Cancellation via <code>Future.cancel</code>); [TL5] <code>ScheduledExecutorService</code> &amp; <code>ScheduledFuture</code>.</td></tr>
    <tr><td><strong>F21</strong></td><td>Đa phòng chơi song song <code>PhongChoi</code>, <code>QuanLyPhongChoi</code> chống Deadlock</td><td>[TL1], [TL3], [TL4]</td><td>[TL1] Chương 4 (Phòng tránh Deadlock); [TL3] Chapter 10 (Section 10.1.2 – Dynamic Lock Order Deadlocks); [TL4] Repository &amp; Service Layer.</td></tr>
  </tbody>
</table>
<p class="caption-desc"><strong>Mô tả tổng quát Bảng T.1:</strong> Bảng ánh xạ rõ ràng từng chức năng từ <code>F01</code> đến <code>F21</code> với lớp mã nguồn tương ứng và chính xác chương/mục/API được tham khảo từ 8 nguồn tài liệu chính thống <strong>[TL1]–[TL8]</strong>. Cách đối chiếu này bảo đảm tính minh bạch học thuật và chứng minh toàn bộ giải pháp kỹ thuật trong dự án đều có cơ sở lý thuyết xác thực.</p>

<!-- ==================== PHỤ LỤC ==================== -->
<div class="page-break"></div>
<div class="header-rule">
  <span>Phụ lục</span>
  <span>BÁO CÁO BÀI TẬP LỚN LẬP TRÌNH JAVA NÂNG CAO</span>
</div>
<div class="preface-title">Phụ lục</div>

<h2>A. Hướng dẫn cài đặt và chạy chương trình</h2>
<p class="no-indent">Các bước chuẩn mực để lấy mã nguồn từ kho GitHub (<a href="https://github.com/datpro903-dau-24ct1/project-tro-choi-doan-so-nhieu-nguoi">https://github.com/datpro903-dau-24ct1/project-tro-choi-doan-so-nhieu-nguoi</a>) và khởi chạy hệ thống trên bất kỳ máy tính nào cài đặt JDK 21:</p>

<div class="code-caption">Mã nguồn A.1. Các lệnh PowerShell lấy mã nguồn, kiểm thử và khởi chạy hệ thống</div>
<div class="code-block"><span class="code-cm"># 1. Sao chép kho mã nguồn từ GitHub và di chuyển vào thư mục dự án</span>
git clone https://github.com/datpro903-dau-24ct1/project-tro-choi-doan-so-nhieu-nguoi.git
<span class="code-kw">cd</span> <span class="code-str">"project-tro-choi-doan-so-nhieu-nguoi"</span>

<span class="code-cm"># 2. Chạy toàn bộ 103 test cases tự động JUnit 5 (5 lượt kiểm thử đa luồng)</span>
.\\kiemthu.bat

<span class="code-cm"># 3. Khởi chạy nhanh toàn bộ dự án (1 Máy chủ cổng 8888 + 2 cửa sổ ClientUI)</span>
.\\chay.bat

<span class="code-cm"># 4. Hoặc biên dịch và khởi chạy từng thành phần thủ công:</span>
$files = Get-ChildItem -Recurse -Filter *.java -Path src, test | Select-Object -ExpandProperty FullName
javac -encoding UTF-8 -cp <span class="code-str">"lib/*"</span> -d bin $files
java -cp bin doanso.net.GameServer
java -cp bin doanso.ui.ClientUI</div>

<h2>B. Bảng tự kiểm trước khi nộp</h2>
<p class="no-indent">Trước khi nộp bài tập lớn, nhóm đã tự rà soát và đánh dấu kiểm tra đầy đủ:</p>
<ul style="list-style: none; padding-left: 10px;">
  <li><span style="color: #000000; font-weight: bold; font-size: 13pt; margin-right: 6px;">&#9745;</span> Sản phẩm chạy được trên máy tính khác độc lập, không phụ thuộc vào đường dẫn tuyệt đối của máy cá nhân.</li>
  <li><span style="color: #000000; font-weight: bold; font-size: 13pt; margin-right: 6px;">&#9745;</span> Đã chạy thử nghiệm thực tế và toàn bộ 103 bài test tự động JUnit 5 đều đạt 100% xanh (5/5 lượt đa luồng).</li>
  <li><span style="color: #000000; font-weight: bold; font-size: 13pt; margin-right: 6px;">&#9745;</span> Toàn bộ mã nguồn được lưu trữ công khai trên kho GitHub (<a href="https://github.com/datpro903-dau-24ct1/project-tro-choi-doan-so-nhieu-nguoi">https://github.com/datpro903-dau-24ct1/project-tro-choi-doan-so-nhieu-nguoi</a>), lịch sử commit minh chứng tiến độ đều đặn qua các nhánh tính năng.</li>
  <li><span style="color: #000000; font-weight: bold; font-size: 13pt; margin-right: 6px;">&#9745;</span> Mọi sơ đồ kiến trúc, bảng biểu, công thức toán học và khối mã nguồn đều có tiêu đề, nhãn số và đoạn mô tả giải thích tổng quát trong thân bài.</li>
  <li><span style="color: #000000; font-weight: bold; font-size: 13pt; margin-right: 6px;">&#9745;</span> Khai báo minh bạch việc sử dụng công cụ AI hỗ trợ và trích dẫn tài liệu tham khảo xác thực theo từng chức năng.</li>
  <li><span style="color: #000000; font-weight: bold; font-size: 13pt; margin-right: 6px;">&#9745;</span> Đã rà soát cấu trúc 5 chương (số lẻ), đầy đủ Mục lục, Danh mục hình ảnh, Danh mục bảng và xóa bỏ toàn bộ văn bản mẫu.</li>
</ul>

<h2>C. Nhận xét của giảng viên hướng dẫn</h2>
<div style="border: 1px dashed #666666; border-radius: 4px; padding: 18px; min-height: 170px; margin-top: 12px; page-break-inside: avoid;">
  <p class="no-indent" style="color: #555555; font-style: italic;">
    (Phần dành cho giảng viên hướng dẫn ghi nhận xét và đánh giá kết quả bài tập lớn)
  </p>
  <div style="margin-top: 105px; display: flex; justify-content: space-between;">
    <div>
      <strong>Điểm số:</strong> .....................................<br>
      <strong>Bằng chữ:</strong> .....................................
    </div>
    <div style="text-align: center; width: 250px;">
      <em>Đà Nẵng, ngày ..... tháng ..... năm 2026</em><br>
      <strong>Giảng viên hướng dẫn</strong><br><br><br><br>
      <strong>TS. Đỗ Phúc Hảo</strong>
    </div>
  </div>
</div>

</div>
</body>
</html>
"""

html_path = os.path.join(DOCS_DIR, "BaoCao_AJP20101_DeTai30.html")
pdf_path = os.path.join(DOCS_DIR, "BaoCao_BaiTapLon_AJP20101_Nhom_Binh_Dat.pdf")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Đã tạo file HTML báo cáo tại: {html_path}")

edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(edge_exe):
    edge_exe = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"


def render_html_to_pdf(src_html_path, out_pdf_path):
    file_url = "file:///" + src_html_path.replace("\\", "/")
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--run-all-compositor-stages-before-draw",
        "--no-pdf-header-footer",
        f"--print-to-pdf={out_pdf_path}",
        file_url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if not os.path.exists(out_pdf_path):
        raise RuntimeError(f"Lỗi biên dịch PDF {out_pdf_path}: {res.stderr}")


def merge_pdf_files(input_paths, output_path):
    """Ghép các tệp PDF 1.4 thuần (do Chromium/Edge tạo) mà không cần thư viện ngoài."""
    all_objects = []  # list of (new_id, body_bytes)
    all_page_ids = []
    # ID 1 = Catalog, ID 2 = Root Pages
    next_id = 3

    for p in input_paths:
        data = open(p, "rb").read()
        raw_objs = re.findall(rb"(\d+)\s+0\s+obj\b(.*?)\bendobj", data, re.S)
        id_map = {}
        parsed = []
        for num_b, body in raw_objs:
            old_id = int(num_b)
            # Bỏ Catalog và Pages cũ của từng file con; giữ mọi Page và tài nguyên
            if re.search(rb"/Type\s*/Catalog\b", body) or re.search(rb"/Type\s*/Pages\b", body):
                continue
            id_map[old_id] = next_id
            parsed.append((old_id, next_id, body))
            next_id += 1

        def remap_refs(segment):
            return re.sub(
                rb"(\d+)\s+0\s+R\b",
                lambda m: (f"{id_map[int(m.group(1))]} 0 R").encode()
                if int(m.group(1)) in id_map
                else m.group(0),
                segment,
            )

        for old_id, new_id, body in parsed:
            # Chỉ remap tham chiếu ở ngoài stream...endstream để bảo toàn dữ liệu nhị phân
            sm = re.search(rb"(\bstream\r?\n.*?\r?\nendstream)", body, re.S)
            if sm:
                before = remap_refs(body[: sm.start()])
                after = remap_refs(body[sm.end() :])
                new_body = before + sm.group(1) + after
            else:
                new_body = remap_refs(body)

            if re.search(rb"/Type\s*/Page\b(?!s)", new_body):
                new_body = re.sub(rb"/Parent\s+\d+\s+0\s+R", b"/Parent 2 0 R", new_body)
                all_page_ids.append(new_id)

            all_objects.append((new_id, new_body))

    kids_str = " ".join(f"{pid} 0 R" for pid in all_page_ids).encode()
    catalog_body = b"\n<< /Type /Catalog /Pages 2 0 R >>\n"
    pages_body = b"\n<< /Type /Pages /Kids [ " + kids_str + b" ] /Count " + str(len(all_page_ids)).encode() + b" >>\n"

    final_objs = [(1, catalog_body), (2, pages_body)] + all_objects
    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0] * (len(final_objs) + 1)

    for obj_id, body in final_objs:
        offsets[obj_id] = len(out)
        out.extend(f"{obj_id} 0 obj".encode())
        out.extend(body)
        if not body.endswith(b"\n"):
            out.extend(b"\n")
        out.extend(b"endobj\n")

    xref_pos = len(out)
    out.extend(f"xref\n0 {len(final_objs) + 1}\n".encode())
    out.extend(b"0000000000 65535 f \n")
    for obj_id in range(1, len(final_objs) + 1):
        out.extend(f"{offsets[obj_id]:010d} 00000 n \n".encode())

    out.extend(
        f"trailer\n<< /Size {len(final_objs) + 1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode()
    )
    with open(output_path, "wb") as f:
        f.write(out)


# Tách 3 phần để đánh số trang chuẩn: Bìa (không số) | Phần đầu (i..vii) | Chương 1..Phụ lục (1..26)
head_end = html_content.index("</head>") + len("</head>")
head_html = html_content[:head_end]

cover_start = html_content.index("<!-- TRANG BÌA -->")
front_start = html_content.index('<div class="front-section">')
main_start = html_content.index('<div class="main-section">')
body_end = html_content.index("</body>")

cover_part = html_content[cover_start:front_start].replace("page-break-after: always;", "")
front_part = html_content[front_start:main_start]
main_part = html_content[main_start:body_end]

cover_css = "<style>@page { margin: 18mm 18mm 18mm 22mm; @bottom-left { content: none; } @bottom-right { content: none; } } .cover-page { page-break-after: auto; }</style>"
front_css = "<style>@page { margin: 22mm 18mm 22mm 26mm; @bottom-left { content: 'Trần Thanh Bình · Huỳnh Tiến Đạt'; font-family: 'Times New Roman', Times, serif; font-size: 9.5pt; font-style: italic; color: #444444; } @bottom-right { content: counter(page, lower-roman); font-family: 'Times New Roman', Times, serif; font-size: 9.5pt; color: #222222; } } @page :first { margin: 22mm 18mm 22mm 26mm; @bottom-left { content: 'Trần Thanh Bình · Huỳnh Tiến Đạt'; font-family: 'Times New Roman', Times, serif; font-size: 9.5pt; font-style: italic; color: #444444; } @bottom-right { content: counter(page, lower-roman); font-family: 'Times New Roman', Times, serif; font-size: 9.5pt; color: #222222; } }</style>"
main_css = "<style>@page { margin: 22mm 18mm 22mm 26mm; @bottom-left { content: 'Trần Thanh Bình · Huỳnh Tiến Đạt'; font-family: 'Times New Roman', Times, serif; font-size: 9.5pt; font-style: italic; color: #444444; } @bottom-right { content: counter(page); font-family: 'Times New Roman', Times, serif; font-size: 9.5pt; color: #222222; } } @page :first { margin: 22mm 18mm 22mm 26mm; @bottom-left { content: 'Trần Thanh Bình · Huỳnh Tiến Đạt'; font-family: 'Times New Roman', Times, serif; font-size: 9.5pt; font-style: italic; color: #444444; } @bottom-right { content: counter(page); font-family: 'Times New Roman', Times, serif; font-size: 9.5pt; color: #222222; } }</style>"

tmp_files = []
part_pdfs = []
for name, extra_css, body_frag in [
    ("cover", cover_css, cover_part),
    ("front", front_css, front_part),
    ("main", main_css, main_part),
]:
    h_p = os.path.join(DOCS_DIR, f"_tmp_{name}.html")
    p_p = os.path.join(DOCS_DIR, f"_tmp_{name}.pdf")
    with open(h_p, "w", encoding="utf-8") as f:
        f.write(head_html.replace("</head>", extra_css + "\n</head>") + "\n<body>\n" + body_frag + "\n</body>\n</html>")
    render_html_to_pdf(h_p, p_p)
    tmp_files.extend([h_p, p_p])
    part_pdfs.append(p_p)

print("Đang ghép 3 phần PDF (Bìa + Phần đầu i..vii + Chương 1 bắt đầu từ trang 1)...")
merge_pdf_files(part_pdfs, pdf_path)

for tf in tmp_files:
    if os.path.exists(tf):
        os.remove(tf)

if os.path.exists(pdf_path):
    size = os.path.getsize(pdf_path)
    print(f"BIÊN DỊCH PDF THÀNH CÔNG! Kích thước file: {size} bytes")
    print(f"Đường dẫn file PDF: {pdf_path}")
