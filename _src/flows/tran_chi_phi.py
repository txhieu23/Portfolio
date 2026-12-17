"""Sơ đồ quyết định khung Trần chi phí. Chỉ vẽ logic, không ghi ngưỡng số.
Chạy: python3 _src/flows/tran_chi_phi.py  → ghi _src/flows/tran_chi_phi.html (được chèn vào trang khi build)."""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tran_chi_phi.html')
NODES = {  # id: (x, y, w, h, class, vi_lines, en_lines)
 'n1': (20, 70, 160, 64, 'st', ['Giá trị ca'], ['Case value']),
 'n2': (230, 70, 160, 64, '', ['Tính trần chi phí', 'mỗi số điện thoại'], ['Set the cost', 'ceiling per phone']),
 'n3': (440, 70, 160, 64, '', ['Chạy quảng cáo'], ['Run the ads']),
 'n4': (650, 70, 160, 64, '', ['Đo theo ngày'], ['Measure daily']),
 'n5': (900, 218, 190, 64, 'ok', ['Giữ nhịp, tăng dần', 'khi đủ điều kiện'], ['Hold, then scale', 'when conditions hold']),
 'n6': (640, 352, 180, 64, 'warn', ['Giảm ngân sách nhóm đó,', 'rà soát nguyên nhân'], ['Cut that ad set,', 'find the cause']),
 'n7': (160, 352, 170, 64, '', ['Đổi nội dung', 'hoặc đổi tệp'], ['Change the creative', 'or the audience']),
 'n8': (380, 474, 180, 64, 'stop', ['Dừng nhóm,', 'chuyển ngân sách'], ['Stop the set,', 'move the budget']),
}
DIAS = {  # id: (cx, cy, hw, hh, vi, en)
 'd1': (730, 250, 100, 58, ['Chạm ngưỡng', 'dừng?'], ['Threshold', 'hit?']),
 'd2': (470, 384, 90, 54, ['Sửa được?'], ['Fixable?']),
}
def txt(cx, cy, lines, cls, size=14):
    lh = size * 1.3; y0 = cy - (len(lines) - 1) * lh / 2
    t = ''.join('<tspan x="%.1f" y="%.1f">%s</tspan>' % (cx, y0 + i * lh, l) for i, l in enumerate(lines))
    return '<text class="%s" text-anchor="middle" dominant-baseline="middle">%s</text>' % (cls, t)
def both(cx, cy, vi, en, size=14):
    return txt(cx, cy, vi, 'vi', size) + txt(cx, cy, en, 'en', size)
def label(x, y, vi, en, cls):
    return ('<text class="vi fl %s" x="%s" y="%s" text-anchor="middle" dominant-baseline="middle">%s</text>'
            '<text class="en fl %s" x="%s" y="%s" text-anchor="middle" dominant-baseline="middle">%s</text>') % (cls, x, y, vi, cls, x, y, en)
o = ['<figure class="dflow"><div class="dflow-d"><svg viewBox="0 0 1120 550" xmlns="http://www.w3.org/2000/svg" role="img" '
     'aria-label="Sơ đồ quyết định trần chi phí"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ahd"/></marker></defs>']
P = lambda d, c='': '<path class="ln %s" d="%s" marker-end="url(#ah)"/>' % (c, d)
# luồng chính
o += [P('M180,102 H226'), P('M390,102 H436'), P('M600,102 H646'),
      '<path class="ln dot" d="M730,134 V190"/>',
      P('M830,250 H896', 'g'), P('M730,308 V348', 'r'),
      P('M640,384 H562', 'r'), P('M380,384 H334', 'g'), P('M470,438 V470', 'r'),
      P('M995,218 V40 H560 V66', 'g'),                  # giữ nhịp → chạy tiếp
      P('M245,352 V170 H480 V138', 'g'),                # sửa → chạy lại
      P('M1090,250 H1106 V14 H100 V66', 'm')]           # cập nhật hằng tháng
for k, (x, y, w, h, c, vi, en) in NODES.items():
    o.append('<rect class="nd %s" x="%d" y="%d" width="%d" height="%d" rx="8"/>' % (c, x, y, w, h) + both(x + w / 2, y + h / 2, vi, en))
for k, (cx, cy, hw, hh, vi, en) in DIAS.items():
    o.append('<path class="dm" d="M%d,%d L%d,%d L%d,%d L%d,%d Z"/>' % (cx, cy - hh, cx + hw, cy, cx, cy + hh, cx - hw, cy) + both(cx, cy, vi, en))
o += [label(862, 236, 'Không', 'No', 'g'), label(752, 330, 'Có', 'Yes', 'r'), label(355, 370, 'Có', 'Yes', 'g'),
      label(498, 456, 'Không', 'No', 'r'),
      label(775, 40, 'Tiếp tục chạy', 'Keep running', 'g bgl'), label(362, 170, 'Chạy lại', 'Run again', 'g bgl'),
      label(560, 14, 'Mỗi tháng: cập nhật tỷ lệ thành ca thực tế', 'Monthly: update the real phone-to-case rate', 'm bgl')]
o.append('</svg></div>')
# bản dọc cho điện thoại
o.append('''<ol class="dflow-m">
<li class="st">{{Giá trị ca||Case value}}</li>
<li>{{Tính trần chi phí mỗi số điện thoại||Set the cost ceiling per phone}}</li>
<li id="fm-run">{{Chạy quảng cáo||Run the ads}}</li>
<li>{{Đo theo ngày||Measure daily}}</li>
<li class="dm">{{Chạm ngưỡng dừng?||Threshold hit?}}
  <div class="br"><p class="g"><b>{{Không||No}}</b>{{Giữ nhịp, tăng dần khi đủ điều kiện||Hold, then scale when conditions hold}}<i>↺ {{Chạy quảng cáo||Run the ads}}</i></p>
  <p class="r"><b>{{Có||Yes}}</b>{{Giảm ngân sách nhóm đó, rà soát nguyên nhân||Cut that ad set, find the cause}}</p></div></li>
<li class="dm">{{Sửa được?||Fixable?}}
  <div class="br"><p class="g"><b>{{Có||Yes}}</b>{{Đổi nội dung hoặc đổi tệp||Change the creative or the audience}}<i>↺ {{Chạy quảng cáo||Run the ads}}</i></p>
  <p class="r"><b>{{Không||No}}</b>{{Dừng nhóm, chuyển ngân sách||Stop the set, move the budget}}</p></div></li>
<li class="mo">↺ {{Mỗi tháng: cập nhật tỷ lệ thành ca thực tế, tính lại từ bước đầu||Monthly: update the real phone-to-case rate and start again from step one}}</li>
</ol>''')
o.append('<figcaption>{{Tiền chỉ đi tiếp khi số còn trong ngưỡng. Chạm ngưỡng thì giảm và tìm nguyên nhân trước, chỉ dừng hẳn khi không sửa được.||Money only moves on while the numbers stay inside the ceiling. At a threshold, cut and find the cause first; stop only when it cannot be fixed.}}<span class="fnote">{{Đây là ví dụ trực quan mẫu. File, SOP và framework chi tiết sẽ được trao đổi trong quá trình làm việc.||This is a sample visual. Detailed files, SOPs and frameworks are shared once we work together.}}</span></figcaption></figure>')
open(OUT, 'w', encoding='utf-8').write('\n'.join(o))
print(OUT)
