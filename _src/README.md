# Mã nguồn portfolio

Sửa ở thư mục này rồi chạy `python3 _src/build.py`. Không sửa trực tiếp các file `index.html` ở gốc, `en/` hay `cach-lam/`: chúng được dựng lại mỗi lần build.

## Cấu trúc

| Đường dẫn | Việc |
| --- | --- |
| `index.src.html` | Khung trang chủ: phần head, cấu hình GA4 và Google Form, rồi ghép các module bằng `<!--@inc đường-dẫn-->` |
| `shared/base.css` | CSS chung: màu (biến `--bg`, `--ink`, `--ac`…), chữ, nút, chế độ tối |
| `shared/nav.html` | Menu trên cùng, nút ngôn ngữ, nút sáng tối, menu Phương pháp (dùng chung cho mọi trang) |
| `shared/site.js` | JS chung của trang chủ: ảnh, tab, GA4, form, dock |
| `home/01-mo-dau.html` … `home/12-dock.html` | Mỗi section trang chủ một file, kèm CSS riêng của section đó |
| `data/ket-qua.json` | Số liệu kết quả dùng chung. Trong nguồn viết `[[khóa]]`, ví dụ `[[aau.dt]]` |
| `methods/*.src.html` | 6 trang Phương pháp, viết song ngữ `{{tiếng Việt||English}}` |
| `methods/methods.css`, `methods.js`, `shell.html` | Kiểu, tương tác và khung chung của các trang Phương pháp |
| `flows/` | Sơ đồ quyết định; chạy file `.py` để tạo lại `.html`, chèn vào trang bằng `<!--@FLOW:tên-->` |
| `og_methods.py`, `fonts/` | Tạo ảnh chia sẻ cho trang Phương pháp, ra thư mục `og/` |
| `build.py` | Dựng 14 trang VI và EN, SEO, JSON-LD, `llms.txt`, `sitemap.xml` |

## Quy tắc

- Mỗi đoạn chữ có đủ tiếng Việt và tiếng Anh.
- Số liệu kết quả xuất hiện ở nhiều nơi thì đưa vào `data/ket-qua.json`, không gõ lại tay.
- Đơn vị tư vấn độc lập luôn ẩn danh. Không đăng giá dịch vụ, tên bệnh nhân, mã tài khoản.
- Màu, chữ và thành phần theo hệ thiết kế "Trần Xuân Hiếu" (bản Design System trên Claude).
