"""Tạo ảnh chia sẻ 1200x630 cho các trang Phương pháp (VI, EN). Chạy: python3 _src/og_methods.py"""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, '_src', 'fonts')
BC = ImageFont.truetype(os.path.join(F, 'bc800.ttf'), 96)
BCs = ImageFont.truetype(os.path.join(F, 'bc800.ttf'), 150)
B7 = ImageFont.truetype(os.path.join(F, 'bvp700.ttf'), 34)
B5 = ImageFont.truetype(os.path.join(F, 'bvp500.ttf'), 27)
BG, INK, AC, MUTE = (245, 244, 242), (20, 17, 16), (212, 56, 15), (87, 81, 78)
PAGES = {
 'hub': ('7·4·2', ('Phương pháp', 'Methods'), ('7 framework, 4 SOP|và 2 dự án ngoài', '7 frameworks, 4 SOPs|and 2 external projects'),
         ('Mỗi khung ghi rõ nơi áp dụng và kết quả', 'Each shows where it ran and what happened')),
 'strategy': ('01–02', ('Framework', 'Framework'), ('Chiến lược|và kế hoạch', 'Strategy|and planning'),
              ('Tái cấu trúc 10 bước · Kế hoạch 3 đầu vào', '10-step restructuring · 3-input planning')),
 'growth': ('03–05', ('Framework', 'Framework'), ('Tăng trưởng|và đo lường', 'Growth and|measurement'),
            ('Phễu tính ngược · Trần chi phí · Hai cửa vào', 'Reverse funnel · Cost ceilings · Two doors')),
 'patient': ('06–07', ('Framework', 'Framework'), ('Tâm lý khách|và nội dung', 'Patient psychology|and content'),
             ('Tư vấn theo đánh giá y khoa · Rào cản khách', 'Assessment-led consults · Patient barriers')),
 'ops': ('SOP', ('SOP vận hành', 'Operating SOPs'), ('Ai làm gì,|kiểm ở đâu', 'Who does what,|checked where'),
         ('Hành trình 4 chặng · Chăm sóc · Tiếp nhận · Duyệt nội dung', '4-stage journey · Care · Intake · Content review')),
 'funnel': ('f(x)', ('Công cụ miễn phí', 'Free tool'), ('Tính phễu|chuyển đổi', 'Funnel|calculator'),
            ('Từ doanh số ra số cần ở 6 tầng phễu', 'From revenue to the numbers at 6 funnel levels')),
 'ceiling': ('max', ('Công cụ miễn phí', 'Free tool'), ('Trần chi phí|quảng cáo', 'Ad cost|ceiling'),
             ('Tối đa bao nhiêu cho 1 khách tiềm năng', 'The most you can pay per lead')),
 'breakeven': ('=0', ('Công cụ miễn phí', 'Free tool'), ('Hòa vốn|quảng cáo', 'Ad|break-even'),
               ('Mỗi đơn được chi bao nhiêu mà chưa lỗ', 'How much per order before you lose money')),
 'leak': ('%', ('Công cụ miễn phí', 'Free tool'), ('Tìm tầng|rơi khách', 'Find the|leaking stage'),
          ('Sửa tầng nào trước thì thêm nhiều ca nhất', 'Which fix brings the most extra cases')),
 'askdoc': ('?', ('Công cụ miễn phí', 'Free tool'), ('Câu hỏi trước|thủ thuật', 'Questions before|a procedure'),
            ('Hỏi đủ, hỏi đúng trước khi quyết định', 'Ask the right questions before you decide')),
 'projects': ('2', ('Dự án ngoài', 'External projects'), ('Hai kế hoạch mẫu|tư vấn độc lập', 'Two sample plans|from advisory'),
              ('Viện thẩm mỹ · Chuỗi nha khoa tại TP.HCM', 'Aesthetic institute · Dental chain in HCMC')),
}
def draw(key, li):
    num, kick, title, sub = PAGES[key]
    im = Image.new('RGB', (1200, 630), BG); d = ImageDraw.Draw(im)
    x = 70
    d.text((x, 70), 'Trần Xuân Hiếu', font=B7, fill=INK)
    w = d.textlength('Trần Xuân Hiếu', font=B7); d.text((x + w + 2, 70), '.', font=B7, fill=AC)
    d.text((x, 122), kick[li], font=B5, fill=AC)
    y = 196
    for line in title[li].split('|'):
        d.text((x, y), line, font=BC, fill=INK); y += 104
    d.text((x, 540), sub[li], font=B5, fill=MUTE)
    d.rectangle((830, 150, 1130, 500), fill=AC)
    f = BCs
    while d.textlength(num, font=f) > 260:
        f = ImageFont.truetype(os.path.join(F, 'bc800.ttf'), f.size - 8)
    tw = d.textlength(num, font=f); bb = d.textbbox((0, 0), num, font=f)
    d.text((980 - tw / 2, 325 - (bb[1] + bb[3]) / 2), num, font=f, fill=(255, 255, 255))
    d.rectangle((800, 470, 860, 530), fill=INK)
    out = os.path.join(ROOT, 'og', '%s-%s.jpg' % (key, 'vi' if li == 0 else 'en'))
    im.save(out, quality=86, optimize=True)
    return out
if __name__ == '__main__':
    for k in PAGES:
        for li in (0, 1):
            print(draw(k, li))
