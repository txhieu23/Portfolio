#!/usr/bin/env python3
"""Tạo trang tiếng Việt (/), tiếng Anh (/en/), trang Phương pháp (/cach-lam/, /en/cach-lam/),
llms.txt và sitemap.xml từ các file nguồn song ngữ trong _src/.

Chạy từ thư mục gốc repo:  python3 _src/build.py
Sửa nội dung ở _src/index.src.html, không sửa trực tiếp index.html hay en/index.html.
"""
import datetime, hashlib, json, os, re
from bs4 import BeautifulSoup, Comment

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_src', 'index.src.html')
MDIR = os.path.join(ROOT, '_src', 'methods')
PAGES = {'home': '', 'hub': 'cach-lam/', 'strategy': 'cach-lam/chien-luoc/', 'growth': 'cach-lam/tang-truong/',
         'patient': 'cach-lam/khach-hang/', 'ops': 'cach-lam/van-hanh/', 'projects': 'cach-lam/du-an/',
         'funnel': 'cong-cu/tinh-pheu/', 'ceiling': 'cong-cu/tran-chi-phi/',
         'breakeven': 'cong-cu/hoa-von/', 'leak': 'cong-cu/tang-roi-khach/', 'askdoc': 'cong-cu/cau-hoi-thu-thuat/'}
MSRC = {'hub': 'hub', 'strategy': 'chien-luoc', 'growth': 'tang-truong', 'patient': 'khach-hang', 'ops': 'van-hanh',
        'projects': 'du-an', 'funnel': 'tinh-pheu', 'ceiling': 'tran-chi-phi',
        'breakeven': 'hoa-von', 'leak': 'tang-roi-khach', 'askdoc': 'cau-hoi-thu-thuat'}
TOOLS = {'funnel', 'ceiling', 'breakeven', 'leak', 'askdoc'}   # trang công cụ: dùng khung trang Phương pháp, không có thanh điều hướng con
SUBNAV = [('hub', '', 'Tổng quan', 'Overview'), ('strategy', '01–02', 'Chiến lược', 'Strategy'),
          ('growth', '03–05', 'Tăng trưởng', 'Growth'), ('patient', '06–07', 'Tâm lý khách', 'Patient psychology'),
          ('ops', 'SOP', 'Vận hành', 'Operations'), ('projects', '', 'Dự án ngoài', 'External projects')]
BASE = 'https://txhieu23.github.io/Portfolio/'
# Tên miền riêng: khi gốc repo có file CNAME (vd. txhieu.com), mọi link tuyệt đối, sitemap, robots chuyển sang tên miền đó
_cname = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'CNAME')
if os.path.exists(_cname):
    BASE = 'https://' + open(_cname, encoding='utf-8').read().strip().strip('/') + '/'
TODAY = datetime.date.today().isoformat()
STAMP = TODAY + 'T00:00:00+07:00'  # ngày giờ đầy đủ kèm múi giờ, đúng chuẩn Google cho dateModified

META = {
    'vi': dict(
        title='Trần Xuân Hiếu · Trưởng phòng Marketing y tế và thẩm mỹ',
        desc='Trưởng phòng Marketing y tế và thẩm mỹ, 10 năm. Doanh thu tháng 1,8 lên 9,1 tỷ sau 4 tháng tại Bệnh viện Á Âu, dẫn dắt đội 20 người. Case study, SOP, công cụ.',
        og_title='Trần Xuân Hiếu · Trưởng phòng Marketing y tế và thẩm mỹ',
        og_desc='Doanh thu tháng 1,8 lên 9,1 tỷ sau 4 tháng. Quản lý đội marketing 20 người. Case study, hành trình người bệnh, quy trình 10 bước.',
        og_image='og-cover.jpg', locale='vi_VN', url=BASE),
    'en': dict(
        title='Tran Xuan Hieu · Head of Marketing, Healthcare & Aesthetics',
        desc='Head of Marketing in healthcare and aesthetics, 10 years. Monthly revenue from VND 1.8B to 9.1B in 4 months at Á Âu Hospital, leading a team of 20.',
        og_title='Tran Xuan Hieu · Head of Marketing, Healthcare & Aesthetics',
        og_desc='Monthly revenue from VND 1.8B to 9.1B in 4 months. Led a 20-person marketing team. Case studies, patient journey and a 10-step process.',
        og_image='og-cover-en.jpg', locale='en_US', url=BASE + 'en/'),
}

# Khối từng nằm trên trang chủ, nay ở trang con: mã neo cũ -> (trang, mã neo mới)
MOVED = {'nguoi-benh': ('patient', 'nguoi-benh'), 'cach-lam': ('hub', 'cach-lam'), 'tinh-nhanh': ('hub', 'tinh-nhanh'),
         'nhan-viec': ('hub', 'nhan-viec'), 'kenh': ('projects', 'kenh'), 'cong-cu': ('funnel', '')}

ALT = {
    'anh-chan-dung.jpg': ('Chân dung Trần Xuân Hiếu, Trưởng phòng Marketing y tế và thẩm mỹ',
                          'Portrait of Tran Xuan Hieu, Head of Marketing in healthcare and aesthetics'),
    'anh-chan-dung-tach.webp': ('Chân dung Trần Xuân Hiếu, Trưởng phòng Marketing y tế và thẩm mỹ',
                                'Portrait of Tran Xuan Hieu, Head of Marketing in healthcare and aesthetics'),
    'case-speclife.webp': ('Bọt vệ sinh nam giới S1 For Men của Speclife',
                          'Speclife S1 For Men hygiene foam'),
    'hoi-thao.webp': ('Hội thảo ra mắt công nghệ mới', 'Launch seminar for a new technology'),
    'doi-ngu.webp': ('Hoạt động cùng đội ngũ marketing', 'Activity with the marketing team'),
}
ARIA_EN = {'Số liệu chính': 'Key figures', 'Cách tôi làm': 'How I work',
           'Chu trình quản lý ngân sách': 'Budget management cycle', 'Ngôn ngữ / Language': 'Language',
           'Lịch sử khung': 'Framework history', 'Phương pháp': 'Methods', 'Chế độ sáng tối': 'Light or dark mode', 'Trần Xuân Hiếu, trang chủ': 'Tran Xuan Hieu, home', 'Khung': 'Frameworks', 'Hành trình dịch vụ': 'Service journey', 'Đóng': 'Close'}
CV = {'vi': 'CV-Tran-Xuan-Hieu.pdf', 'en': 'CV-Tran-Xuan-Hieu-EN.pdf'}
META_P = {
    'hub': {'vi': ('Phương pháp marketing y tế, thẩm mỹ · Trần Xuân Hiếu',
            '7 framework và 4 SOP marketing y tế, thẩm mỹ: tái cấu trúc 10 bước, phễu tính ngược, trần chi phí, tư vấn theo đánh giá y khoa. Ghi rõ nơi áp dụng, kết quả.'),
        'en': ('Healthcare marketing methods: 7 frameworks · Tran Xuan Hieu',
            '7 frameworks and 4 SOPs for healthcare and aesthetic marketing: 10-step restructuring, a reverse funnel, cost ceilings, assessment-led consults, with results.')},
    'strategy': {'vi': ('Tái cấu trúc marketing 10 bước · Trần Xuân Hiếu',
            'Tái cấu trúc marketing 10 bước trên 4 lớp, kết quả tại Bệnh viện Á Âu, Dr. Đắc Quang, Bệnh viện Sante; lập kế hoạch 3 đầu vào, 5 cấp độ sâu, 2 vòng duyệt.'),
        'en': ('10-step marketing restructuring · Tran Xuan Hieu',
            '10-step restructuring on 4 layers, with results at Á Âu Hospital, Dr. Đắc Quang and Sante Hospital; 3-input planning with 5 depth levels and 2 review rounds.')},
    'ops': {'vi': ('SOP vận hành marketing y tế · Trần Xuân Hiếu',
            'Hành trình dịch vụ 4 chặng, 5 điểm kiểm soát, nhịp chăm sóc theo dịch vụ, phân luồng bệnh lý và thẩm mỹ, duyệt nội dung y tế 4 vòng, bàn giao 12 hạng mục.'),
        'en': ('Operating SOPs in healthcare marketing · Tran Xuan Hieu',
            'A 4-stage service journey with 5 control points, care cadence per service, medical vs aesthetic intake, a 4-round medical content review, a 12-item handover.')},
    'growth': {'vi': ('Phễu tính ngược và trần chi phí quảng cáo · Trần Xuân Hiếu',
            'Phễu 6 tầng đo bằng số chất lượng, tính ngược từ doanh số; trần chi phí theo giá trị ca, 4 điều kiện dừng chi và mô hình hai cửa vào cho phòng khám.'),
        'en': ('Reverse funnel and ad cost ceilings · Tran Xuan Hieu',
            'A 6-level funnel counted in quality numbers and worked back from revenue; cost ceilings by case value, 4 stop rules and a two-door model for clinics.')},
    'patient': {'vi': ('Tâm lý khách trong marketing thẩm mỹ · Trần Xuân Hiếu',
            'Tư vấn dựa trên đánh giá y khoa với 4 tầng giá theo cấp độ, kết quả tại Bệnh viện Á Âu; xử lý 4 rào cản của khách theo thứ tự và khung video 45 giây.'),
        'en': ('Patient psychology in aesthetic marketing · Tran Xuan Hieu',
            'Assessment-led consults with 4 price tiers by level, results at Á Âu Hospital; patient barriers handled in order, price fourth; a 45-second video frame.')},
    'funnel': {'vi': ('Công cụ tính phễu chuyển đổi phòng khám · Trần Xuân Hiếu',
            'Công cụ miễn phí: từ doanh thu mục tiêu hoặc ngân sách ra số tin nhắn, số điện thoại chất lượng, booking, người đến cửa và chi phí từng tầng của phễu 6 tầng.'),
        'en': ('Clinic conversion funnel calculator · Tran Xuan Hieu',
            'Free tool: from a revenue target or ad budget to the messages, quality phone numbers, bookings, check-ins and cost at each level of a 6-level funnel.')},
    'ceiling': {'vi': ('Công cụ tính trần chi phí quảng cáo · Trần Xuân Hiếu',
            'Công cụ miễn phí: chi phí quảng cáo tối đa cho 1 khách tiềm năng và 1 khách chốt, theo giá trị đơn, tỷ lệ chốt, ROAS hoặc lợi nhuận muốn giữ, nhiều dịch vụ.'),
        'en': ('Ad cost ceiling calculator per lead · Tran Xuan Hieu',
            'Free tool: the most you can pay in ads per lead and per customer, from order value, close rate and target ROAS or profit to keep, for several services.')},
    'breakeven': {'vi': ('Công cụ tính ROAS hòa vốn cho shop online · Trần Xuân Hiếu',
            'Công cụ miễn phí: chi phí quảng cáo tối đa cho 1 đơn, ROAS hòa vốn, ROAS để giữ lãi, tính cả phí sàn, ship, đơn hoàn. Biết quảng cáo đang lãi hay lỗ.'),
        'en': ('Break-even ROAS calculator for online shops · Tran Xuan Hieu',
            'Free tool: max ad cost per order, break-even ROAS and the ROAS that keeps your profit, after platform fees, shipping and returns. See if your ads make money.')},
    'leak': {'vi': ('Công cụ tìm tầng phễu rơi khách · Trần Xuân Hiếu',
            'Công cụ miễn phí cho phòng khám, spa: nhập số khách từng tầng, biết tầng rơi nhiều nhất, sửa xong thêm bao nhiêu ca, doanh thu, kèm câu hỏi kiểm tra.'),
        'en': ('Funnel leak finder for clinics and spas · Tran Xuan Hieu',
            'Free tool: enter customers at each stage from enquiry to purchase, find the stage losing the most, and the extra cases and revenue a fix would bring.')},
    'askdoc': {'vi': ('Câu hỏi nên hỏi trước khi làm thủ thuật · Trần Xuân Hiếu',
            'Danh sách câu hỏi miễn phí cho người sắp khám, làm thẩm mỹ và người nhà: người thực hiện, rủi ro, chi phí, chăm sóc sau. Không phải lời khuyên y khoa.'),
        'en': ('Questions to ask before a procedure · Tran Xuan Hieu',
            'Free checklist for patients and families: what to ask about who does it, the risks, the cost and aftercare before a medical or aesthetic procedure.')},
    'projects': {'vi': ('Dự án: viện thẩm mỹ và chuỗi nha khoa · Trần Xuân Hiếu',
            'Hai kế hoạch tư vấn độc lập, ẩn danh: viện thẩm mỹ tại TP.HCM (6 tháng qua Tết, sửa phễu trước khi tăng ads) và chuỗi nha khoa mở cơ sở mới tại TP.HCM.'),
        'en': ('Projects: aesthetic institute, dental chain · Tran Xuan Hieu',
            'Two anonymized advisory plans: an aesthetic institute in HCMC (6 months through Tết, funnel fixed before more spend) and a dental chain opening in HCMC.')},
}
AUTO_NOTE = ' Tệp này được tạo tự động từ _src/index.src.html bằng _src/build.py. Sửa nội dung ở file nguồn, không sửa trực tiếp tệp này. '


def img_size(name):
    from PIL import Image
    with Image.open(os.path.join(ROOT, name)) as im:
        return im.size


def person(lang):
    vi = lang == 'vi'
    return {
        '@type': 'Person', '@id': BASE + '#person',
        'name': 'Trần Xuân Hiếu' if vi else 'Tran Xuan Hieu',
        'alternateName': ['Tran Xuan Hieu' if vi else 'Trần Xuân Hiếu', 'txhieu'],
        'jobTitle': 'Trưởng phòng Marketing' if vi else 'Head of Marketing',
        'description': META[lang]['desc'],
        'disambiguatingDescription': ('Chuyên gia marketing y tế và thẩm mỹ, không phải bác sĩ. Trưởng phòng marketing bệnh viện thẩm mỹ, '
                                      'tư vấn marketing độc lập tại TP.HCM, trang cá nhân txhieu.com.') if vi else
                                     ('Healthcare and aesthetics marketing specialist, not a physician. Head of marketing at aesthetic hospitals, '
                                      'independent marketing advisor in Ho Chi Minh City, personal site txhieu.com.'),
        'url': META[lang]['url'], 'image': BASE + 'anh-chan-dung.jpg',
        'email': 'mailto:txhieu23@gmail.com', 'telephone': '+84936323699',
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Thành phố Hồ Chí Minh' if vi else 'Ho Chi Minh City', 'addressCountry': 'VN'},
        'hasOccupation': {'@type': 'Occupation',
                          'name': 'Trưởng phòng Marketing y tế và thẩm mỹ' if vi else 'Head of Marketing, healthcare and aesthetics',
                          'occupationLocation': {'@type': 'City', 'name': 'Thành phố Hồ Chí Minh' if vi else 'Ho Chi Minh City'},
                          'skills': 'Medical marketing, HCP branding, GEO, conversion funnels, marketing P&L, CRM, HIS'},
        'knowsAbout': ['Healthcare marketing', 'Medical marketing', 'Aesthetic clinic marketing', 'HCP branding',
                       'Generative Engine Optimization (GEO)', 'Conversion funnel optimization', 'Marketing P&L', 'CRM and HIS'],
        'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'Trường Đại học Mở Hà Nội' if vi else 'Hanoi Open University',
                      'alternateName': 'Viện Đại học Mở Hà Nội'},
                     {'@type': 'CollegeOrUniversity',
                      'name': 'Trường Đại học Khoa học Xã hội và Nhân văn, ĐHQG TP.HCM' if vi else
                              'University of Social Sciences and Humanities, VNU-HCM'}],
        'sameAs': ['https://www.linkedin.com/in/txhieu', 'https://www.tiktok.com/@tranxuanhieu.1993'],
    }


def jsonld(lang):
    data = {'@context': 'https://schema.org', '@type': 'ProfilePage', 'url': META[lang]['url'],
            'inLanguage': lang, 'dateModified': STAMP, 'name': META[lang]['title'], 'mainEntity': person(lang),
            'primaryImageOfPage': {'@type': 'ImageObject', 'url': BASE + 'anh-chan-dung.jpg', 'width': 900, 'height': 1125,
                                   'caption': 'Trần Xuân Hiếu, Trưởng phòng Marketing y tế và thẩm mỹ' if lang == 'vi' else
                                              'Tran Xuan Hieu, Head of Marketing, healthcare and aesthetics'}}
    return json.dumps(data, ensure_ascii=False, indent=1)


def jsonld_m(lang, page):
    title, desc = META_P[page][lang]
    root = META[lang]['url']
    url = root + PAGES[page]
    crumbs = [('Trần Xuân Hiếu' if lang == 'vi' else 'Tran Xuan Hieu', root)]
    if page not in TOOLS:
        crumbs.append(('Phương pháp' if lang == 'vi' else 'Methods', root + PAGES['hub']))
    if page != 'hub':
        crumbs.append((title.split(' · ')[0].split(':')[0], url))
    data = {'@context': 'https://schema.org', '@type': 'CollectionPage' if page == 'hub' else 'WebPage',
            'url': url, 'name': title, 'description': desc, 'inLanguage': lang, 'dateModified': STAMP,
            'isPartOf': {'@type': 'WebSite', 'url': BASE},
            'author': {'@type': 'Person', '@id': BASE + '#person', 'name': person(lang)['name']},
            'breadcrumb': {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs)]}}
    if page == 'hub':
        data['hasPart'] = [{'@type': 'WebPage', 'name': META_P[k][lang][0], 'url': root + PAGES[k]} for k in MSRC if k != 'hub' and k not in TOOLS]
    if page == 'projects':
        data['mentions'] = {'@type': 'SoftwareApplication', 'name': 'VidNorm', 'url': 'https://vidnorm.com',
                            'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any',
                            'creator': {'@id': BASE + '#person'}}
    if page in TOOLS:
        data['mainEntity'] = {'@type': 'WebApplication', 'name': title.split(' · ')[0], 'url': url, 'description': desc,
                              'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any', 'inLanguage': lang,
                              'isAccessibleForFree': True, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'VND'},
                              'author': {'@id': BASE + '#person'}}
    return json.dumps(data, ensure_ascii=False, indent=1)


def bi(vi, en):
    return '<span class="vi">%s</span><span class="en">%s</span>' % (vi, en)


def css_fix(s):
    """Các chỉnh CSS chung: bỏ CSS song ngữ, nút ngôn ngữ thành link, font dự phòng cùng kích thước."""
    s = s.replace('html:not([data-lang=en]) .en,html[data-lang=en] .vi{display:none!important}\n', '')
    s = s.replace('.lang button{', '.lang a{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;')
    s = s.replace('.lang button[aria-pressed=true]{', '.lang a[aria-current=page]{')
    return re.sub(r'"Barlow Condensed"\s*,', '"Barlow Condensed","BC fb",', s).replace('"Be Vietnam Pro",', '"Be Vietnam Pro","BVP fb",')


_SITE_CSS = []


def site_css():
    """CSS dùng chung cho trang Phương pháp và Công cụ, ghi ra site.css ở gốc để trình duyệt lưu đệm.
    Trả về (nội dung, mã phiên bản)."""
    if not _SITE_CSS:
        src = read_src()
        home = '\n'.join(re.sub(r'^<style>\n?|</style>$', '', b) for b in re.findall(r'<style>.*?</style>', src, re.S))
        css = css_fix(home + '\n' + open(os.path.join(MDIR, 'methods.css'), encoding='utf-8').read())
        _SITE_CSS.extend([css, hashlib.md5(css.encode('utf-8')).hexdigest()[:8]])
    return _SITE_CSS


def assemble_methods(page):
    src = read_src()
    m = open(os.path.join(MDIR, 'shell.html'), encoding='utf-8').read()
    body = open(os.path.join(MDIR, MSRC[page] + '.src.html'), encoding='utf-8').read()
    fonts = '\n'.join(l for l in src.split('\n') if 'as="font"' in l)
    style = '<link rel="stylesheet" href="site.css?v=%s">' % site_css()[1]
    nav =re.search(r'<nav id="nav">.*?</nav>\n<script>[^<]*</script>', src, re.S).group(0)
    conf = re.search(r'<!-- ===== CẤU HÌNH.*?HẾT PHẦN CẤU HÌNH ===== -->', src, re.S).group(0)
    sub = '<div class="subnav" role="navigation" aria-label="Phương pháp">' + ''.join(
        '<a href="@m:%s"%s>%s%s</a>' % (k, ' aria-current="page"' if k == page else '', ('<i>%s</i>' % n) if n else '', bi(v, e))
        for k, n, v, e in SUBNAV) + '</div>'
    order = [k for k, *_ in SUBNAV]
    nx = ''
    if page != 'hub' and page in order:
        i = order.index(page)
        prv = SUBNAV[i - 1] if i > 1 else None
        nxt = SUBNAV[i + 1] if i + 1 < len(SUBNAV) else SUBNAV[0]
        nx = '<div class="nextp">'
        if prv:
            nx += '<a href="@m:%s"><span>%s</span><b>%s</b></a>' % (prv[0], bi('← Trước', '← Previous'), bi(prv[2], prv[3]))
        nx += '<a class="nx" href="@m:%s"><span>%s</span><b>%s</b></a></div>' % (
            nxt[0], bi('Tiếp →', 'Next →') if nxt[0] != 'hub' else bi('Về tổng quan →', 'Back to overview →'), bi('Tổng quan phương pháp', 'Methods overview') if nxt[0] == 'hub' else bi(nxt[2], nxt[3]))
    cta = ('<div class="endcta"><a class="btn pri" href="CV-Tran-Xuan-Hieu.pdf" target="_blank" rel="noopener" data-ev="cv_download" data-place="methods">'
           + bi('Tải CV (PDF)', 'Download CV (PDF)') + '</a><a class="btn alt js-form" href="mailto:txhieu23@gmail.com" target="_blank" rel="noopener" '
           'data-ev="contact_form_open" data-place="methods">' + bi('Liên hệ hợp tác', 'Get in touch') + '</a></div>')
    body = data_tokens(body, 'bi')
    body = re.sub(r'<!--@FLOW:(\w+)-->', lambda mm: open(os.path.join(ROOT, '_src', 'flows', mm.group(1) + '.html'), encoding='utf-8').read(), body)
    body = body.replace('<!--@SUBNAV-->', sub).replace('<!--@NEXTP-->', nx).replace('<!--@ENDCTA-->', cta)
    # {{vi||en}} trong thuộc tính (value, aria-label, placeholder): đánh dấu, chọn ngôn ngữ ở build()
    body = re.sub(r'="([^"<>]*\{\{[^"<>]*)"', lambda mm: '="' + re.sub(r'\{\{(.*?)\|\|(.*?)\}\}', '\u27ea\\1\u27eb\u27ea\\2\u27eb', mm.group(1)) + '"', body)
    body = re.sub(r'\{\{(.*?)\|\|(.*?)\}\}', lambda mm: bi(mm.group(1), mm.group(2)), body, flags=re.S)
    assert '{{' not in body and '||' not in body, 'build: còn {{ }}'
    mcss = ''  # đã nằm trong site.css
    mjs =open(os.path.join(MDIR, 'methods.js'), encoding='utf-8').read()
    foot = re.sub(r'<style>.*?</style>\n?', '', open(os.path.join(ROOT, '_src', 'shared', 'footer.html'), encoding='utf-8').read(), flags=re.S)
    for k, v in (('<!--@FOOTER-->', foot), ('<!--@FONTS-->', fonts), ('<!--@STYLE-->', style), ('<!--@NAV-->', nav), ('<!--@CONFIG-->', conf),
                 ('<!--@MAIN-->', body), ('/*@MSTYLE*/', mcss), ('<!--@MJS-->', mjs), ('@PAGE', page)):
        assert k in m, k
        m = m.replace(k, v)
    return m


CACHE = {}
POP_VIS = '.layers, .legs, .stg, .route, .pipe, .bars, .doors, .ladder, .bar4, .ok4, .cad'


def add_pops(soup, lang, page):
    """Chip framework và dòng 'Xem dự án' mở pop-up tóm tắt thay vì chuyển trang."""
    tpl = soup.find(string=lambda t: isinstance(t, Comment) and '@TPL' in t)
    seen = {}
    for a in soup.select('a[href^="@h:"]'):
        h = a['href'][4:]
        hs = CACHE.get((lang, 'home'))
        src = hs.find(id=h) if hs is not None else None
        if src is None:
            continue
        tid = 't-home-' + h
        if tid not in seen:
            t = BeautifulSoup('<template id="%s"><div class="pop-home"></div></template>' % tid, 'html.parser')
            box = t.find('div')
            if h.startswith('case-'):
                wrapc = BeautifulSoup('<article class="case"></article>', 'html.parser')
                for x in ('.ci', '.diff'):
                    el = src.select_one(x)
                    if el is not None:
                        wrapc.article.append(BeautifulSoup(str(el), 'html.parser'))
                box.append(wrapc)
            else:
                ttl = src.select_one('h2'); more = src.select_one('.more')
                for el in (ttl, more):
                    if el is not None:
                        box.append(BeautifulSoup(str(el), 'html.parser'))
            for el in box.select('details, figure'):
                el.decompose()
            for el in box.find_all(True):
                for at in ('id', 'data-ev'):
                    if el.has_attr(at):
                        del el[at]
            full = t.new_tag('a', href='@h:#' + h)
            full['class'] = 'pop-full'
            full.string = 'Xem đầy đủ trên trang chủ →' if lang == 'vi' else 'Open on the main page →'
            box.append(full)
            seen[tid] = t
        a['class'] = (a.get('class') or []) + ['pop']
        a['data-tpl'] = tid
    for a in soup.select('a[href^="@m:"]'):
        k, _, h = a['href'][3:].partition('#')
        if not h or k == page or (lang, k) not in CACHE:
            continue
        art = CACHE[(lang, k)].find('article', id=h)
        if art is None:
            continue
        tid = 't-%s-%s' % (k, h)
        if tid not in seen:
            t = BeautifulSoup('<template id="%s"><div class="fw"></div></template>' % tid, 'html.parser')
            box = t.find('div')
            keep = [art.select_one(x) for x in ('.kk', 'h2', '.status', '.tldr', '.bt', '.pj3')]
            vis = art.select_one(POP_VIS) if k != 'projects' else art.select_one('.kp4')
            keep += [vis, art.select_one('.res')]
            for el in keep:
                if el is not None:
                    box.append(BeautifulSoup(str(el), 'html.parser'))
            for el in box.find_all(True):
                for at in ('id', 'data-ev'):
                    if el.has_attr(at):
                        del el[at]
            full = t.new_tag('a', href='@m:%s#%s' % (k, h))
            full['class'] = 'pop-full'
            full.string = 'Xem đầy đủ →' if lang == 'vi' else 'Open in full →'
            box.append(full)
            seen[tid] = t
        a['class'] = (a.get('class') or []) + ['pop']
        a['data-tpl'] = tid
    if tpl is not None:
        for t in seen.values():
            tpl.insert_before(t)
        tpl.extract()


INC = re.compile(r'<!--@inc ([\w./-]+)-->')


TOK = re.compile(r'\[\[([\w.-]+)\]\]')


def data_tokens(text, mode):
    """Thay [[khóa]] bằng số liệu trong _src/data/ket-qua.json (mode span: trang chủ, bi: nguồn {{vi||en}})."""
    data = json.load(open(os.path.join(ROOT, '_src', 'data', 'ket-qua.json'), encoding='utf-8'))
    def one(m):
        assert m.group(1) in data, 'build: thiếu số liệu ' + m.group(1)
        v = data[m.group(1)]
        return bi(v['vi'], v['en']) if mode == 'span' else '{{%s||%s}}' % (v['vi'], v['en'])
    return TOK.sub(one, text)


def read_src(path=None):
    """Đọc nguồn trang chủ, ghép các module <!--@inc đường-dẫn--> (tính từ _src/)."""
    base = os.path.join(ROOT, '_src')
    def expand(text, depth=0):
        assert depth < 5, 'build: include lồng quá sâu'
        def one(m):
            p = os.path.normpath(os.path.join(base, m.group(1)))
            assert p.startswith(base), 'build: include ra ngoài _src'
            return expand(open(p, encoding='utf-8').read().rstrip('\n'), depth + 1)
        return INC.sub(one, text)
    return data_tokens(expand(open(path or SRC, encoding='utf-8').read()), 'span')


def is_rel(u):
    return u and not re.match(r'^(#|https?:|mailto:|tel:|data:|//|javascript:)', u)


def build(lang, page='home'):
    other = 'en' if lang == 'vi' else 'vi'
    home_rel = '../' * PAGES[page].count('/')
    depth = (1 if lang == 'en' else 0) + PAGES[page].count('/')
    pre = '../' * depth
    html_src = read_src() if page == 'home' else assemble_methods(page)
    soup = BeautifulSoup(html_src, 'html.parser')
    m = dict(META[lang])
    if page != 'home':
        t, d = META_P[page][lang]
        m.update(title=t, desc=d, og_title=t, og_desc=d, url=META[lang]['url'] + PAGES[page], og_image='og/%s-%s.jpg' % (page, lang))

    # 1. Chỉ giữ một ngôn ngữ
    for el in soup.find_all(class_=other):
        el.decompose()
    for el in soup.find_all(class_=lang):
        cls = [c for c in el.get('class', []) if c != lang]
        if el.name == 'span' and not cls and len(el.attrs) == 1:
            el.unwrap()
        elif cls:
            el['class'] = cls
        else:
            del el['class']
    soup.html['lang'] = lang
    ATTR_BI = re.compile('\u27ea(.*?)\u27eb\u27ea(.*?)\u27eb')
    for el in soup.find_all(True):
        for k, v in list(el.attrs.items()):
            if isinstance(v, str) and '\u27ea' in v:
                el[k] = ATTR_BI.sub(lambda mm: mm.group(1) if lang == 'vi' else mm.group(2), v)

    # 2. Ghi chú: báo tệp được tạo tự động
    for c in soup.find_all(string=lambda t: isinstance(t, Comment)):
        if 'Commit changes' in c:
            c.replace_with(Comment(AUTO_NOTE))

    if lang == 'en':
        for el in soup.select('[data-s]'):
            el['data-s'] = el['data-s'].replace('Chặng', 'Stage')
    # 3. Nhãn hỗ trợ đọc màn hình
    if lang == 'en':
        for el in soup.select('[aria-label]'):
            el['aria-label'] = ARIA_EN.get(el['aria-label'], el['aria-label'])
    else:
        for el in soup.select('[aria-label="Ngôn ngữ / Language"]'):
            el['aria-label'] = 'Ngôn ngữ'

    # 4. Ảnh viết sẵn trong HTML, có mô tả và kích thước
    for f in soup.select('.ph[data-src]'):
        name = f['data-src']
        w, h = img_size(name)
        img = soup.new_tag('img', src=name, alt=ALT.get(name, (f.get('data-alt', ''),) * 2)[0 if lang == 'vi' else 1],
                           width=str(w), height=str(h), decoding='async')
        if name.startswith('anh-chan-dung'):
            img['fetchpriority'] = 'high'
        else:
            img['loading'] = 'lazy'
        img['data-pos'] = name.lower()
        f.insert(0, img)
        del f['data-src']
        if f.has_attr('data-alt'):
            del f['data-alt']

    # 5. Đường dẫn tương đối cho bản /en/
    for el in soup.find_all(True):
        for at in ('src', 'href'):
            v = el.get(at)
            if is_rel(v) and not v.startswith(('@m:', '@h:')) and not (page == 'home' and v in PAGES.values()):
                if v == CV['vi']:
                    v = CV[lang]
                el[at] = pre + v

    # 5b. Trang Phương pháp: link mục trong menu trỏ về trang chủ cùng ngôn ngữ
    if page == 'home':
        for a in soup.select('a[data-home]'):
            del a['data-home']
    if page != 'home':
        for a in soup.select('#nav a[href^="#"], a[data-home]'):
            a['href'] = home_rel + (a['href'] if a['href'].startswith('#') else '')
            if a.has_attr('data-home'):
                del a['data-home']
        add_pops(soup, lang, page)
        for a in soup.select('a[href^="@h:"]'):
            a['href'] = home_rel + a['href'][3:]
    # 5c. Link giữa các trang: mọi link nội bộ mở cùng tab (tab mới chỉ cho PDF và link ra ngoài)
    for a in soup.select('a[href^="@m:"]'):
        k, _, h = a['href'][3:].partition('#')
        a['href'] = ('./' if k == page else home_rel + PAGES[k]) + ('#' + h if h else '')
        if k == page and not h:
            a['aria-current'] = 'page'

    # 6. Nút đổi ngôn ngữ thành link thật
    sw = soup.select_one('.lang')
    sw.clear()
    for code in ('vi', 'en'):
        href = './' if code == lang else pre + ('en/' if code == 'en' else '') + PAGES[page]
        a = soup.new_tag('a', href=href, hreflang=code, lang=code)
        a['data-ev'] = 'language_change'
        a['data-place'] = code
        if code == lang:
            a['aria-current'] = 'page'
        a.string = code.upper()
        sw.append(a)
    del sw['role']
    fl = soup.select_one('a.ft-lang')
    if fl is not None:
        fl['href'] = pre + ('' if lang == 'en' else 'en/') + PAGES[page]
        fl['hreflang'] = fl['lang'] = other

    # 7. Thẻ head theo ngôn ngữ
    head = soup.head
    head.title.string = m['title']
    def meta(attr, key, val):
        t = head.find('meta', attrs={attr: key})
        if t is None:
            t = soup.new_tag('meta', attrs={attr: key}); head.append(t)
        t['content'] = val
    meta('name', 'description', m['desc'])
    meta('property', 'og:url', m['url'])
    meta('property', 'og:title', m['og_title'])
    meta('property', 'og:description', m['og_desc'])
    meta('property', 'og:image', BASE + m['og_image'])
    meta('property', 'og:locale', m['locale'])
    meta('property', 'og:image:width', '1200')
    meta('property', 'og:image:height', '630')
    meta('name', 'twitter:card', 'summary_large_image')
    # Cho Google dùng ảnh lớn và đoạn trích đầy đủ ở kết quả tìm kiếm, Discover
    meta('name', 'robots', 'index, follow, max-image-preview:large, max-snippet:-1')
    anchor = head.find('meta', attrs={'name': 'description'})
    tags = [soup.new_tag('link', rel='canonical', href=m['url'])]
    for code, url in (('vi', BASE), ('en', BASE + 'en/'), ('x-default', BASE)):
        tags.append(soup.new_tag('link', rel='alternate', hreflang=code, href=url + PAGES[page]))
    ld = soup.new_tag('script', type='application/ld+json'); ld.string = jsonld(lang) if page == 'home' else jsonld_m(lang, page)
    tags.append(ld)
    # Câu hỏi thường gặp trên trang công cụ: thêm dữ liệu FAQPage cho Google và công cụ AI
    fh = soup.find('h2', class_='tl-h', string=lambda s: s and s.strip() in ('Câu hỏi thường gặp', 'Common questions'))
    if fh is not None:
        qa = []
        for d in fh.find_next_siblings('details'):
            # Bỏ đoạn chỉ chứa một link dẫn (vd. "Xem case…", "Mở công cụ…") khỏi câu trả lời
            ans = ' '.join(text_of(x) for x in d.select_one('.body').find_all(['p', 'li', 'ul', 'ol'], recursive=False)
                           if not (x.name == 'p' and x.a is not None and text_of(x) == text_of(x.a)))
            qa.append({'@type': 'Question', 'name': text_of(d.summary),
                       'acceptedAnswer': {'@type': 'Answer', 'text': ans or text_of(d.select_one('.body'))}})
        if qa:
            fq = soup.new_tag('script', type='application/ld+json')
            fq.string = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang, 'mainEntity': qa}, ensure_ascii=False, indent=1)
            tags.append(fq)
    for t in reversed(tags):
        anchor.insert_after(t)
    if lang == 'vi' and page == 'home':
        r = soup.new_tag('script'); r.string = "if(location.hash==='#en')location.replace('en/');"
        head.find('meta', attrs={'charset': True}).insert_after(r)
    if page == 'home':  # link cũ tới khối đã chuyển sang trang con (VI và EN dùng chung đường dẫn tương đối)
        r = soup.new_tag('script')
        r.string = ('(function(){var o=%s;function f(){var h=location.hash.slice(1);if(typeof o[h]==="string")location.replace(o[h])}'
                    'f();addEventListener("hashchange",f)})();') % json.dumps(
                        {k: PAGES[p] + ('#' + h if h else '') for k, (p, h) in MOVED.items()})
        head.find('meta', attrs={'charset': True}).insert_after(r)

    if lang == 'en':
        for a in soup.select('a.js-form'):
            # data-subj-en: tiêu đề thư riêng cho bản EN; không có thì dùng tiêu đề chung
            a['href'] = 'mailto:txhieu23@gmail.com?subject=' + a.get('data-subj-en', 'Partnership%20inquiry')
    for a in soup.select('a[data-subj-en]'):
        del a['data-subj-en']
    html = str(soup)
    # 8. Bỏ CSS và JS chỉ dùng cho chế độ song ngữ
    html = html.replace('html:not([data-lang=en]) .en,html[data-lang=en] .vi{display:none!important}\n', '')
    drop = ('const setLang=', "let saved='vi'", "if(location.hash==='#en')saved", "setLang(saved", "document.querySelector('.lang').addEventListener")
    html = '\n'.join(l for l in html.split('\n') if not l.lstrip().startswith(drop))
    html = html.replace(
        "document.querySelectorAll('.ph[data-src]').forEach(f=>{const img=new Image();img.alt=f.dataset.alt||'';img.style.objectPosition=pos[f.dataset.src.toLowerCase()]||'center center';img.onload=()=>f.prepend(img);img.src=f.dataset.src;});",
        "document.querySelectorAll('.ph img[data-pos]').forEach(i=>{const p=pos[i.dataset.pos];if(p)i.style.objectPosition=p});")
    html = html.replace('.lang button{', '.lang a{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;')
    html = html.replace('.lang button[aria-pressed=true]{', '.lang a[aria-current=page]{')
    html = html.replace('@YEAR', TODAY[:4]).replace('@UPD', TODAY[5:7] + '/' + TODAY[:4])
    # 9. Font tự lưu: đường dẫn theo độ sâu trang, thêm font dự phòng cùng kích thước
    html = html.replace('url(fonts/', 'url(' + pre + 'fonts/')
    html = re.sub(r'"Barlow Condensed"\s*,', '"Barlow Condensed","BC fb",', html).replace('"Be Vietnam Pro",', '"Be Vietnam Pro","BVP fb",')
    if lang == 'en':  # chữ Anh hẹp hơn: font dự phòng tiêu đề cần to hơn để xuống dòng giống font thật
        html = html.replace('size-adjust:67.5%;ascent-override:148.1%;descent-override:29.6%', 'size-adjust:71%;ascent-override:140.8%;descent-override:28.2%')
    assert 'fonts.googleapis' not in html, 'build: còn Google Fonts'
    assert 'setLang' not in html and "data-src" not in html, 'build: còn mã song ngữ'
    return html, soup


def text_of(el):
    if not el:
        return ''
    t = re.sub(r'\s+', ' ', el.get_text()).strip()
    return re.sub(r'\( ', '(', re.sub(r' ([,.;:)])', r'\1', t))


def moved_lines(ms):
    """Khối chuyển từ trang chủ sang trang con (MOVED): mỗi mục một dòng cho llms.txt."""
    out = []
    for sec in ms.select('#nguoi-benh, #cach-lam, #nhan-viec, #kenh'):
        out += ['', '### ' + text_of(sec.select_one('h2')), text_of(sec.select_one('.lead'))]
        for el in sec.select('.jr > li, .bx, .flow > li, .ph3 details, .cp > div, .pb > li, .scope > li, .note, .chn > div, .adv'):
            kids = [k for k in el.find_all(['p', 'h3', 'h4', 'b', 'span', 'small', 'summary', 'div'], recursive=False) if text_of(k)]
            whole = len(kids) < 2 or el.name == 'li' and el.parent.get('class') in (['scope'], ['flow'])
            if whole and el.name == 'li':
                out.append('- ' + ': '.join(x.strip() for x in el.find_all(string=True) if x.strip()))
            else:
                out.append('- ' + (text_of(el) if whole else ' · '.join(text_of(k) for k in kids)))
    # "Bước 1Đánh giá", "gì.Đầu ra", "10 phútPhản hồi": thêm khoảng trắng giữa hai thẻ nằm sát nhau
    return [re.sub(r'([0-9+.]|phút)(?=[A-ZĐ][a-zà-ỹ])', r'\1 ', x) for x in out]


def faq_lines(ms):
    return ['- ' + text_of(d.select_one('summary')) + ' ' + text_of(d.select_one('.body > p')) for d in ms.select('h2.tl-h ~ details.x')]


def llms(soup, msoups=None):
    out = ['# Trần Xuân Hiếu (Tran Xuan Hieu) · Trưởng phòng Marketing y tế và thẩm mỹ', '']
    hero = soup.select_one('#top') or soup.select_one('header')
    if hero:
        role, h1, proof, slogan = (text_of(hero.select_one(s)) for s in ('.role', 'h1', '.proof', '.slogan'))
        out.append('> ' + role.rstrip('.') + '.')
        out.append('> ' + h1 + ': ' + proof)
        if slogan:
            out.append('> ' + slogan)
        out.append('')
    out += ['- Bản tiếng Việt: ' + BASE, '- English version: ' + BASE + 'en/',
            '- CV (PDF): ' + BASE + CV['vi'], '- Liên hệ: txhieu23@gmail.com · +84 936 323 699 · Zalo 0936 323 699', '',
            '## Ghi chú về hồ sơ',
            '- Trần Xuân Hiếu của txhieu.com là chuyên gia marketing y tế và thẩm mỹ, không phải bác sĩ. Các hồ sơ bác sĩ, cơ sở thẩm mỹ hoặc doanh nghiệp khác cùng tên là người khác. (Tran Xuan Hieu of txhieu.com is a healthcare marketing specialist, not a physician; doctors, clinics or companies with the same name are different people.)',
            '- Trang trình bày phương pháp và các kết quả đã được phép công bố. Số liệu nội bộ, tài liệu gốc và chi tiết từng quy trình được trao đổi trực tiếp khi làm việc hoặc phỏng vấn.',
            '- Ưu tiên vị trí Trưởng phòng Marketing toàn thời gian tại bệnh viện tư nhân; tư vấn chiến lược khi phù hợp.',
            '- Mỗi đơn vị cần một phần khác nhau (nguyên tắc thùng nước: nước chỉ đầy tới thanh gỗ ngắn nhất). Phạm vi xử lý: sửa một điểm nghẽn bằng đội và ngân sách sẵn có, nâng một mảng liên quan, hoặc tái cấu trúc toàn bộ ở vai trò trưởng phòng hay tư vấn dài hạn. Chi tiết: ' + BASE + PAGES['hub'] + '#nhan-viec',
            '- Kết quả gắn ở từng framework là kết quả của cả đơn vị trong giai đoạn áp dụng. Framework chưa có số liệu kết quả thì không gắn kết quả.', '']
    figs = soup.select_one('.figs')
    if figs:
        out.append('## Số liệu chính')
        for d in figs.select('.wrap > div'):
            out.append('- ' + ': '.join(text_of(c) for c in d.find_all(True, recursive=False)))
        out.append('')
    out.append('## Case study')
    for art in soup.select('article.case'):
        out += ['', '### ' + text_of(art.select_one('h3')), text_of(art.select_one('.meta')), '']
        for row in art.select('.row'):
            lab = text_of(row.select_one('.lab > span')); em = text_of(row.select_one('.lab em'))
            vals = [text_of(b) for b in row.select('.track > div, .val')]
            out.append('- ' + lab + ': ' + em + ((' (' + ' → '.join(vals) + ')') if vals else ''))
        for li in art.select('.dn li'):
            out.append('- Ghi chú: ' + text_of(li))
        out.append('- ' + text_of(art.select_one('.diff')))
        for d in art.select('details.x'):
            if d.select_one('details'):  # khối bọc ngoài: các khối bên trong được ghi riêng
                continue
            out.append('- ' + text_of(d.select_one('summary')) + ': ' + '; '.join(text_of(x) for x in d.select('.body li, .body > p')))
    for sid, title in (('ket-qua', 'Kết quả trước đó'), ('hanh-trinh', 'Hành trình nghề nghiệp')):
        sec = soup.select_one('#' + sid)
        if sec:
            out += ['', '## ' + title]
            for a in sec.select('.more > article'):
                out.append('- ' + ' · '.join(text_of(k) for k in a.find_all(True, recursive=False)))
            for li in sec.select('li'):
                box = li.find_parent(class_='more-g')
                if box is not None:
                    out.append('- ' + text_of(li.find_parent('div').select_one('.grp')) + ': ' + text_of(li))
                    continue
                kids = [k for k in li.find_all(True, recursive=False) if text_of(k)]
                out.append('- ' + (' · '.join(text_of(k) for k in kids) if len(kids) > 1 else text_of(li)))
    faq = soup.select('#hoi-dap details.x')
    if faq:
        out += ['', '## Câu hỏi thường gặp']
        for d in faq:
            out.append('- ' + text_of(d.select_one('summary')) + ' ' + text_of(d.select_one('.body > p')))
    for key, ms in (msoups or {}).items():
        if key == 'hub':
            out += ['', '## Phương pháp: Cách làm và phạm vi xử lý (' + BASE + PAGES[key] + ')'] + moved_lines(ms) + faq_lines(ms)
            continue
        if key in TOOLS:
            out += ['', '## Công cụ: ' + text_of(ms.select_one('h1')) + ' (' + BASE + PAGES[key] + ')', text_of(ms.select_one('.lead'))]
            out += ['- ' + text_of(x) for x in ms.select('.tl-how li')] + faq_lines(ms)
            continue
        out += ['', '## Phương pháp: ' + text_of(ms.select_one('h1')) + ' (' + BASE + PAGES[key] + ')'] + moved_lines(ms)
        for art in ms.select('article.fw'):
            out += ['', '### ' + text_of(art.select_one('h2'))] + ['- ' + text_of(d.select_one('.th')) + ': ' + text_of(d)[len(text_of(d.select_one('.th'))):].strip() for d in art.select('.tldr > div')] + ([text_of(art.select_one('.bt'))] if art.select_one('.bt') else [])
            for el in art.select('.pipe li, .stg > div, .route .box, .form9 span, .ru li, .stop li, .ok4 li, .bars .r, .doors > div, '
                                 '.sortpt, .outs > div, .ladder div, .bar4 > div, .fromto > div, .vt > div, .cad-row, .fml, .loopbar, table.mt tbody tr, '
                                 '.layers > div, .ins > div, .ins-out, .res, .status, .pj3 > div, .kp4 > div, .steps li, .hbars > div, .mix > div, .vbars, .ramp'):
                t = ' | '.join(text_of(td) for td in el.find_all(['td', 'th'])) if el.name == 'tr' else text_of(el)
                if t:
                    out.append('- ' + t)
            ch = art.select_one('.mchips')
            if ch:
                out.append('- ' + ' · '.join(text_of(x) for x in ch.find_all(['b', 'span'], recursive=False)))
    out += ['', 'Cập nhật: ' + TODAY, '']
    return '\n'.join(out)


def sitemap():
    alt = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>\n' % (c, u)
                  for c, u in (('vi', BASE), ('en', BASE + 'en/'), ('x-default', BASE)))
    urls = ''
    for pth in PAGES.values():
        alt = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>\n' % (c, u + pth)
                      for c, u in (('vi', BASE), ('en', BASE + 'en/'), ('x-default', BASE)))
        for u in (BASE + pth, BASE + 'en/' + pth):
            urls += '  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n%s  </url>\n' % (u, TODAY, alt)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')



def page404():
    """Trang 404 song ngữ, tự chứa (GitHub Pages trả trang này cho mọi đường dẫn sai, ở mọi độ sâu)."""
    tools = [(k, META_P[k]['vi'][0].split(' · ')[0], META_P[k]['en'][0].split(' · ')[0]) for k in ('funnel', 'ceiling', 'breakeven', 'leak', 'askdoc')]
    li = lambda pre, i: ''.join('<li><a href="%s%s">%s</a></li>' % (BASE + pre, PAGES[k], n[i]) for k, *n in tools)
    return ('''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>Không tìm thấy trang · Page not found · Trần Xuân Hiếu</title>
<link rel="icon" href="%(b)sfavicon.svg" type="image/svg+xml">
<style>
:root{--bg:#faf7f1;--ink:#231812;--mute:#5f5248;--line:#e3dacb;--act:#a83a10;--acf:#b93f12}
@media(prefers-color-scheme:dark){:root{--bg:#17110d;--ink:#f6ece2;--mute:#c4b3a4;--line:#3c2e25;--act:#ff9466}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Be Vietnam Pro",system-ui,Arial,sans-serif}
main{max-width:880px;margin:0 auto;padding:56px max(5vw,16px) 64px}
.n{font:800 clamp(72px,14vw,140px)/1 "Barlow Condensed","Arial Narrow",Arial,sans-serif;color:var(--act);margin:0}
h1{font-size:clamp(24px,3.4vw,32px);line-height:1.2;margin:12px 0 8px}
p{margin:0 0 16px;color:var(--mute)}
.g{display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:32px;padding-top:24px;border-top:1px solid var(--line)}
h2{font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--mute);margin:0 0 8px}
ul{list-style:none;margin:0;padding:0}li a{display:inline-block;padding:6px 0;color:var(--ink)}li a:hover{color:var(--act)}
.btn{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;margin:4px 8px 4px 0;background:var(--acf);color:#fff;font-weight:700;text-decoration:none}
.btn.alt{background:none;color:var(--ink);border:2px solid var(--ink)}
@media(max-width:620px){.g{grid-template-columns:1fr}}
</style>
</head>
<body>
<main>
<p class="n">404</p>
<h1>Không tìm thấy trang này</h1>
<p>Đường dẫn có thể đã đổi hoặc gõ nhầm. <span lang="en">This page does not exist: the link may have changed or has a typo.</span></p>
<a class="btn" href="%(b)s">Về trang chủ</a><a class="btn alt" href="%(b)sen/" lang="en">English home</a>
<div class="g">
<section><h2>Công cụ miễn phí</h2><ul>%(vi)s</ul></section>
<section lang="en"><h2>Free tools</h2><ul>%(en)s</ul></section>
</div>
</main>
</body>
</html>
''' % {'b': BASE, 'vi': li('', 0), 'en': li('en/', 1)})


if __name__ == '__main__':
    vi_html, vi_soup = build('vi')
    en_html, en_soup = build('en')
    CACHE[('vi', 'home')], CACHE[('en', 'home')] = vi_soup, en_soup
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(vi_html)
    os.makedirs(os.path.join(ROOT, 'en'), exist_ok=True)
    open(os.path.join(ROOT, 'en', 'index.html'), 'w', encoding='utf-8').write(en_html)
    msoups = {}
    for page in MSRC:
        for lang in ('vi', 'en'):
            CACHE[(lang, page)] = build(lang, page)[1]
    for page in MSRC:
        for lang in ('vi', 'en'):
            h, sp = build(lang, page)
            d = os.path.join(ROOT, ('en/' if lang == 'en' else '') + PAGES[page])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(h)
            if lang == 'vi':
                msoups[page] = sp
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write(llms(vi_soup, msoups))
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap())
    open(os.path.join(ROOT, 'site.css'), 'w', encoding='utf-8').write(site_css()[0])
    open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8').write('User-agent: *\nAllow: /\n\nSitemap: ' + BASE + 'sitemap.xml\n')
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(page404())
    print('built', TODAY, len(vi_html), len(en_html))
