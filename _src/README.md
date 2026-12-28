# Mã nguồn txhieu.com

Sửa ở thư mục `_src/` rồi build. Không sửa tay các file ở gốc, `en/`, `cach-lam/`, `cong-cu/`, `site.css`, `llms.txt`, `sitemap.xml`, `robots.txt`, `404.html`: build tạo lại toàn bộ.

```
python _src/build.py          # dựng 24 trang VI + EN và các file đi kèm
python _src/og_methods.py     # chỉ khi đổi tiêu đề trang Phương pháp/Công cụ: vẽ lại ảnh chia sẻ og/
```

## Muốn sửa gì thì mở file nào

| Muốn sửa | File | Ảnh hưởng |
| --- | --- | --- |
| Màn đầu (tiêu đề, chân dung, cột doanh thu) | `home/01-mo-dau.html` | Chỉ trang chủ |
| Dải 5 số liệu dưới màn đầu | `home/02-so-lieu.html` | Chỉ trang chủ |
| Case study: Á Âu, Sante đầy đủ, Speclife thẻ ngắn | `home/03-case-study.html` | Trang chủ + pop-up trên trang Phương pháp |
| Kết quả trước đó, ảnh hội thảo | `home/04-ket-qua.html` | Trang chủ + pop-up trên trang Phương pháp |
| Hành trình người bệnh | `methods/khach-hang.src.html` (`#nguoi-benh`) | Trang Tâm lý khách và nội dung |
| Cách tôi làm (tab, Tính thử nhanh) | `methods/hub.src.html` (`#cach-lam`, `#tinh-nhanh`) | Trang Tổng quan phương pháp |
| Năng lực | `home/07-nang-luc.html` | Chỉ trang chủ |
| Hành trình nghề, học vấn | `home/08-hanh-trinh.html` | Chỉ trang chủ |
| Kênh cá nhân | `methods/du-an.src.html` (`#kenh`) | Trang Dự án ngoài |
| Thùng nước, Bài toán thường gặp, ba mức nhận việc | `methods/hub.src.html` (`#nhan-viec`) | Trang Tổng quan phương pháp |
| Câu hỏi thường gặp trang chủ (tự sinh FAQPage, vào llms.txt) | `home/10b-hoi-dap.html` | Trang chủ |
| Khối liên hệ | `home/11-lien-he.html` | Chỉ trang chủ |
| Thanh liên hệ nổi (Gọi, Zalo, Email) | `home/12-dock.html` | Chỉ trang chủ |
| Menu trên cùng, menu Phương pháp và Công cụ | `shared/nav.html` | Mọi trang |
| Chân trang | `shared/footer.html` | Mọi trang |
| Màu, chữ, nút, chế độ tối | `shared/base.css` | Mọi trang |
| Font (file trong `/fonts`, font dự phòng) | `shared/fonts.css` | Mọi trang |
| Ảnh, GA4, form, dock trang chủ | `shared/site.js` | Trang chủ |
| Số liệu kết quả dùng ở nhiều nơi | `data/ket-qua.json` (trong nguồn viết `[[khóa]]`) | Mọi nơi dùng khóa đó |
| Một trang Phương pháp | `methods/hub, chien-luoc, tang-truong, khach-hang, van-hanh, du-an .src.html` | Chỉ trang đó (VI + EN) |
| Một công cụ | `methods/tinh-pheu, tran-chi-phi, hoa-von, tang-roi-khach, cau-hoi-thu-thuat .src.html` | Chỉ trang đó (VI + EN) |
| Kiểu riêng của trang Phương pháp, Công cụ | `methods/methods.css` | Các trang đó (gộp vào `site.css`) |

**Lưu ý tên lớp:** CSS của mọi khối trang chủ và chân trang được gộp vào `site.css` cho cả trang Phương pháp và Công cụ. Lớp mới phải có tên riêng hoặc gắn phạm vi (`#id .lop`); một quy tắc trần như `.ft{...}` sẽ đè lên phần tử cùng tên ở module khác (lỗi thanh biểu đồ Tính phễu 19-20/12). Bộ kiểm tra `layout.py` soát việc này.
| Phép tính của công cụ, tab "Cách tôi làm", Tính thử nhanh, lưu số trên link | `methods/methods.js` | Các trang Phương pháp, Công cụ |
| Khung chung trang Phương pháp, Công cụ | `methods/shell.html` | Các trang đó |
| Sơ đồ quyết định "Trần chi phí" | `flows/tran_chi_phi.py` → chạy ra `.html`, chèn bằng `<!--@FLOW:tran_chi_phi-->` | Trang Tăng trưởng |
| Tiêu đề, mô tả SEO từng trang | `build.py`: `META` (trang chủ), `META_P` (trang con) | Thẻ head, JSON-LD, ảnh og |
| Tên trang, đường dẫn, thứ tự menu con | `build.py`: `PAGES`, `MSRC`, `SUBNAV`, `TOOLS` | Toàn bộ |
| Khung head trang chủ, cấu hình GA4, Google Form | `index.src.html` | Trang chủ (cấu hình chép sang mọi trang) |

## Quy ước

- **Song ngữ:** trang chủ viết `<span class="vi">…</span><span class="en">…</span>`. Trang Phương pháp, Công cụ viết `{{tiếng Việt||English}}`, dùng được cả trong thuộc tính (`aria-label`, `placeholder`).
- **Link giữa các trang:** `@m:khóa` (vd. `@m:funnel`, `@m:strategy#tai-cau-truc`) để build tự trỏ đúng ngôn ngữ, đúng độ sâu. `@h:id` để mở một khối trang chủ dạng pop-up.
- **Link cũ tới khối đã rời trang chủ** (`/#nguoi-benh`, `#cach-lam`, `#tinh-nhanh`, `#nhan-viec`, `#kenh`, `#cong-cu`): tự chuyển sang trang mới, khai báo ở `MOVED` trong `build.py`. Chuyển thêm khối thì thêm một dòng ở đó.
- **Câu hỏi thường gặp** trên trang công cụ và trang Tổng quan phương pháp: tiêu đề `<h2 class="tl-h">Câu hỏi thường gặp</h2>` rồi các `<details class="x">`. Build tự sinh dữ liệu FAQPage.
- **Tên miền:** file `CNAME` ở gốc repo quyết định địa chỉ tuyệt đối (canonical, sitemap, robots, og). Xóa file thì quay về địa chỉ github.io.
- **Thêm một công cụ mới:** tạo `methods/<ten>.src.html` (theo mẫu một công cụ có sẵn), thêm khóa vào `PAGES`, `MSRC`, `TOOLS`, `META_P` trong `build.py`, thêm mục vào `shared/nav.html`, `shared/footer.html`, thêm phép tính vào `methods/methods.js` (trước dòng `})();` cuối), chạy `og_methods.py`.
- Thư viện: `beautifulsoup4`, `soupsieve` dưới bản 3, `Pillow`.
