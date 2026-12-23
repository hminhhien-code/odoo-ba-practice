# Dựng các khóa "Ôn thi lý thuyết lái xe" bằng eLearning, Surveys và module
# survey_answer_review (giải thích đáp án, ôn câu sai). Mỗi hạng một khóa, gồm một
# bài thi thử có chấm đạt/trượt và một bài luyện tập.
#
# Chạy từ thư mục "OdooCE20" (xem lệnh trong 05-source-code/scripts/README.md). Script chỉ
# chạy trên cơ sở dữ liệu ghi ở DB_CHO_PHEP. Chạy lại trên khóa đã có thì chỉ bổ
# sung phần còn thiếu, không đụng tới kết quả làm bài hay nội dung đã sửa tay.
#
# Muốn dựng một vài hạng, đặt biến môi trường HANG_CAN_DUNG, ví dụ "A1,B1".
# Bỏ trống thì dựng mọi hạng trong HANG.
import hashlib
import json
import os
import re
from pathlib import Path

DB_CHO_PHEP = 'streamline_elearning'
NGUON = Path('../00-input/sources/sathachlaixe')
TEN_ON_CAU_SAI = 'Ôn lại câu sai'

# Danh sách câu điểm liệt theo phụ lục Công văn 2262/CSGT-P5 ngày 07/5/2025.
# Không lấy theo app sathachlaixe: danh sách của app cho hạng A1, A, B1 bị sai.
LIET_A = (19, 20, 21, 22, 24, 26, 27, 28, 30, 47, 48, 52, 53, 63, 64, 65, 68, 70, 71, 72)
LIET_B1 = LIET_A + (73, 74, 87, 89, 90, 91, 92, 215, 254, 255)
LIET_60 = (
    *range(19, 29), 30, 32, 34, 35, 47, 48, 52, 53, 55, 58, *range(63, 69), *range(70, 75),
    *range(85, 94), 97, 98, 102, 117, 163, 165, 167, 197, 198, 206, 215, 226, 234, 245, 246,
    *range(252, 256), 260,
)

# Bộ 250 câu của hạng A1, A và bộ 300 câu của hạng B1, chép từ các mảng A_ALL và B1_ALL
# trong sathachlaixe/js/pools.js (bản commit da65a76), để script không phải đọc mã JS
# của app. Hạng B trở lên dùng cả 600 câu.
BO_CAU_A = (
    *range(1, 14), *range(19, 23), 24, *range(26, 42), *range(43, 50), *range(51, 55), 56, 57,
    59, *range(63, 78), 80, 81, 87, 88, *range(90, 95), *range(96, 101), 102, 103, 107, 109,
    110, 111, 119, *range(123, 127), 137, 138, 140, 141, 142, 145, 146, 151, 155, 163, 167,
    178, 182, 185, 187, 189, *range(191, 196), 200, 206, 215, 219, 232, 233, 240, 241, 242,
    254, 255, *range(257, 262), *range(303, 308), 313, 314, 315, 317, 318, *range(322, 327),
    329, 330, 335, *range(345, 352), 354, 360, 362, 364, *range(366, 378), 380, 381, 382, 386,
    387, 389, 390, 391, 393, 394, 395, 397, 398, 400, 401, 411, 412, 413, 415, 419, 422,
    427, *range(430, 436), *range(437, 443), 445, 450, 451, 452, 454, 455, *range(457, 462),
    474, 475, 476, 478, 486, 487, 490, 492, 495, 499, 500, 503, 504, 505, 507, 508, 509,
    517, 520, 525, 527, 528, 529, 538, 539, 540, 543, 548, 553, 556, 559, 560, 562, 565,
    567, 568, 583, 592, 600,
)
BO_CAU_B1 = (
    *range(1, 14), *range(19, 23), 24, *range(26, 42), *range(43, 50), *range(51, 58), 59,
    *range(63, 79), 80, 81, 82, *range(87, 95), *range(96, 101), 102, 103, *range(107, 112),
    119, *range(123, 127), *range(137, 143), 145, 146, 151, 155, 157, 162, 163, 165, 166, 167,
    178, 182, 185, 187, 189, *range(191, 196), 200, 206, 215, 219, 232, 233, 240, 241, 242,
    254, 255, *range(257, 262), 266, 285, *range(303, 308), 313, 314, 315, 317, 318,
    *range(322, 327), 329, 330, *range(332, 336), *range(344, 352), 354, 355, 360, 361, 362,
    364, *range(366, 378), *range(380, 399), 400, 401, 402, *range(405, 414), 415, 416,
    *range(418, 428), *range(430, 444), 445, 446, 450, 451, 452, *range(454, 462),
    *range(474, 484), 485, 486, 487, 490, 492, 495, 499, 500, 503, 504, 505, 507, 508, 509,
    517, 520, 525, 527, 528, 529, 538, 539, 540, 543, 548, 553, 556, 559, 560, 562, 565,
    567, 568, 583, 592, 600,
)

# Các phần của một đề: (tên phần, các chương trong questions.json hoặc 'liet', số câu).
# Chương: 1 quy định chung, 2 văn hóa, 3 kỹ thuật lái xe, 4 cấu tạo sửa chữa,
# 5 báo hiệu, 6 sa hình. Câu điểm liệt chỉ nằm ở phần 'liet'.
QUY_DINH = 'Quy định chung và quy tắc giao thông'
LIET = 'Tình huống mất an toàn giao thông nghiêm trọng'
VAN_HOA = 'Văn hóa giao thông, đạo đức người lái xe, PCCC và cứu hộ'
BAO_HIEU = 'Báo hiệu đường bộ'
SA_HINH = 'Giải thế sa hình và xử lý tình huống'

# Hạng A1, A, B1: một câu "kỹ thuật lái xe hoặc cấu tạo sửa chữa" nên gộp hai chương.
CAU_TRUC_XE_MAY = [
    (QUY_DINH, (1,), 8),
    (LIET, 'liet', 1),
    (VAN_HOA, (2,), 1),
    ('Kỹ thuật lái xe hoặc cấu tạo và sửa chữa', (3, 4), 1),
    (BAO_HIEU, (5,), 8),
    (SA_HINH, (6,), 6),
]


def cau_truc_o_to(quy_dinh, ky_thuat, bao_hieu, sa_hinh):
    return [
        (QUY_DINH, (1,), quy_dinh),
        (LIET, 'liet', 1),
        (VAN_HOA, (2,), 1),
        ('Kỹ thuật lái xe', (3,), ky_thuat),
        ('Cấu tạo và sửa chữa', (4,), 1),
        (BAO_HIEU, (5,), bao_hieu),
        (SA_HINH, (6,), sa_hinh),
    ]


# Cấu trúc đề áp dụng đến hết 28/2/2027. bo_cau: None là cả 600 câu, còn lại là số
# thứ tự các câu của bộ riêng (BO_CAU_A, BO_CAU_B1).
HANG = {
    'A1': {'ten': 'hạng A1', 'bo_cau': BO_CAU_A, 'liet': LIET_A,
           'so_cau_dat': 21, 'phut': 19, 'cau_truc': CAU_TRUC_XE_MAY},
    'A': {'ten': 'hạng A', 'bo_cau': BO_CAU_A, 'liet': LIET_A,
          'so_cau_dat': 23, 'phut': 19, 'cau_truc': CAU_TRUC_XE_MAY},
    'B1': {'ten': 'hạng B1', 'bo_cau': BO_CAU_B1, 'liet': LIET_B1,
           'so_cau_dat': 23, 'phut': 19, 'cau_truc': CAU_TRUC_XE_MAY},
    'B': {'ten': 'hạng B', 'bo_cau': None, 'liet': LIET_60,
          'so_cau_dat': 27, 'phut': 20, 'cau_truc': cau_truc_o_to(8, 1, 9, 9)},
    'C1': {'ten': 'hạng C1', 'bo_cau': None, 'liet': LIET_60,
           'so_cau_dat': 32, 'phut': 22, 'cau_truc': cau_truc_o_to(10, 2, 10, 10)},
    'C': {'ten': 'hạng C', 'bo_cau': None, 'liet': LIET_60,
          'so_cau_dat': 36, 'phut': 24, 'cau_truc': cau_truc_o_to(10, 2, 14, 11)},
    # D1, D2 và D có cùng đề thi nên dùng chung một khóa.
    'D': {'ten': 'hạng D1, D2, D', 'bo_cau': None, 'liet': LIET_60,
          'so_cau_dat': 41, 'phut': 26, 'cau_truc': cau_truc_o_to(10, 2, 16, 14)},
}


class Hang:
    """Cấu hình một hạng, kèm điểm câu điểm liệt và mức đạt tính từ cấu trúc đề."""

    def __init__(self, ma, cau_hinh, tat_ca_cau):
        self.ma = ma
        self.ten = cau_hinh['ten']
        self.so_cau_dat = cau_hinh['so_cau_dat']
        self.phut = cau_hinh['phut']
        self.cau_truc = cau_hinh['cau_truc']
        self.liet = set(cau_hinh['liet'])
        bo_cau = cau_hinh['bo_cau']
        so_bo = set(bo_cau) if bo_cau else {cau['id'] for cau in tat_ca_cau}
        self.cau_hoi = [cau for cau in tat_ca_cau if cau['id'] in so_bo]
        assert self.liet <= so_bo, f'{ma}: bộ câu thiếu câu điểm liệt {sorted(self.liet - so_bo)}'

        self.tong_so_cau = sum(so_cau for _ten, _ma, so_cau in self.cau_truc)
        self.so_cau_duoc_sai = self.tong_so_cau - self.so_cau_dat
        # Câu điểm liệt nặng hơn tổng số câu được phép sai, nên sai câu này là không
        # thể đủ điểm đạt. Cách này chỉ đúng khi mỗi đề có đúng một câu điểm liệt.
        self.diem_cau_liet = self.so_cau_duoc_sai + 1
        self.tong_diem = self.tong_so_cau - 1 + self.diem_cau_liet
        self.ty_le_dat = (self.tong_diem - self.so_cau_duoc_sai) / self.tong_diem * 100
        # Trừ 0,05 để phần làm tròn của Odoo không làm trượt bài vừa đủ điểm.
        self.muc_dat = round(self.ty_le_dat - 0.05, 2)

        self.ten_khoa = f'Ôn thi lý thuyết lái xe {self.ten}'
        self.ten_thi_thu = f'Thi thử lý thuyết {self.ten}'
        self.ten_luyen_tap = f'Luyện tập {self.ten}'

    def cau_cua_phan(self, ma_phan):
        if ma_phan == 'liet':
            return [cau for cau in self.cau_hoi if cau['id'] in self.liet]
        return [cau for cau in self.cau_hoi if cau['id'] not in self.liet and cau['type'] in ma_phan]


def lay_anh(env, ten, kho_anh):
    """Trả về id đính kèm của ảnh, dùng lại ảnh đã nạp (kể cả ở lần chạy trước)."""
    if ten not in kho_anh:
        du_lieu = (NGUON / 'imgs' / 'questions' / ten).read_bytes()
        co_san = env['ir.attachment'].search([
            ('checksum', '=', hashlib.sha1(du_lieu).hexdigest()),
            ('public', '=', True),
            ('res_model', '=', False),
        ], limit=1)
        kho_anh[ten] = co_san.id or env['ir.attachment'].create({
            'name': ten, 'raw': du_lieu, 'public': True}).id
    return kho_anh[ten]


def tao_cau_hoi(env, hang, bai_thi, kho_anh):
    vals_list = []
    for ten, ma_phan, so_cau in hang.cau_truc:
        cau_cua_phan = hang.cau_cua_phan(ma_phan)
        assert len(cau_cua_phan) >= so_cau, f'{hang.ma}: phần "{ten}" chỉ có {len(cau_cua_phan)} câu'
        vals_list.append({
            'survey_id': bai_thi.id,
            'title': ten,
            'is_page': True,
            'question_type': False,
            'random_questions_count': so_cau,
            'sequence': len(vals_list) + 1,
        })
        for cau in cau_cua_phan:
            mo_ta = False
            if cau['image']:
                mo_ta = (f'<p class="text-center"><img src="/web/image/{lay_anh(env, cau["image"], kho_anh)}" '
                         f'class="img-fluid" alt="Hình minh họa câu {cau["id"]}"/></p>')
            diem = hang.diem_cau_liet if ma_phan == 'liet' else 1
            vals_list.append({
                'survey_id': bai_thi.id,
                'title': cau['content'].strip(),
                'description': mo_ta,
                'question_type': 'simple_choice',
                'sequence': len(vals_list) + 1,
                'suggested_answer_ids': [(0, 0, {
                    'value': cau[f'option{i}'].strip(),
                    'is_correct': i == cau['answer'],
                    'answer_score': diem if i == cau['answer'] else 0,
                    'sequence': i,
                }) for i in range(1, 5) if cau[f'option{i}'].strip()],
            })
    env['survey.question'].create(vals_list)


def dung_khoa(env, hang, kho_anh):
    so_cau_bo = len(hang.cau_hoi)
    chung = {
        'questions_selection': 'random',
        'questions_layout': 'page_per_question',
        'progression_mode': 'number',
        'access_mode': 'public',
        'users_login_required': True,
        'scoring_success_min': hang.muc_dat,
    }
    thi_thu = env['survey.survey'].create({
        **chung,
        'title': hang.ten_thi_thu,
        'description': (
            f'<p>Đề gồm <b>{hang.tong_so_cau} câu</b>, làm trong <b>{hang.phut} phút</b>. '
            f'Cần đúng ít nhất <b>{hang.so_cau_dat} câu</b> và không được sai câu điểm liệt.</p>'
            '<p>Bạn có thể quay lại câu trước để sửa. Câu bỏ trống tính là sai.</p>'),
        'scoring_type': 'scoring_with_answers',
        'users_can_go_back': True,
        'is_time_limited': True,
        'time_limit': hang.phut,
        'certification': True,
        'certification_mail_template_id': False,
    })
    luyen_tap = env['survey.survey'].create({
        **chung,
        'title': hang.ten_luyen_tap,
        'description': (
            f'<p>Mỗi lượt gồm {hang.tong_so_cau} câu bốc ngẫu nhiên, không giới hạn thời gian. '
            'Đáp án đúng hiện ngay sau khi bạn trả lời từng câu.</p>'),
        'scoring_type': 'scoring_with_answers_after_page',
        'users_can_go_back': False,
    })
    for bai_thi in (thi_thu, luyen_tap):
        tao_cau_hoi(env, hang, bai_thi, kho_anh)

    dong_cau_truc = ''.join(
        f'<tr><td>{ten}</td><td class="text-end">{so_cau}</td></tr>' for ten, _ma, so_cau in hang.cau_truc)
    huong_dan = f'''
<section class="container py-4">
<h2>Bài thi lý thuyết {hang.ten}</h2>
<ul>
<li>{hang.tong_so_cau} câu, làm trong {hang.phut} phút.</li>
<li>Đạt khi đúng từ {hang.so_cau_dat} câu và không sai câu điểm liệt.</li>
<li>Mỗi đề có một câu điểm liệt. Sai câu này là trượt, dù các câu khác đều đúng.</li>
<li>Câu hỏi lấy từ bộ {so_cau_bo} câu, trong đó có {len(hang.liet)} câu điểm liệt.</li>
</ul>
<table class="table"><thead><tr><th>Nội dung</th><th class="text-end">Số câu</th></tr></thead>
<tbody>{dong_cau_truc}</tbody></table>
<h3>Cách hiểu điểm trong khóa này</h3>
<p>Câu điểm liệt được tính {hang.diem_cau_liet} điểm, các câu còn lại 1 điểm. Vì vậy phần trăm hiển thị
không bằng tỉ lệ số câu đúng: đúng {hang.so_cau_dat}/{hang.tong_so_cau} câu, gồm cả câu điểm liệt,
là {hang.ty_le_dat:.2f}% và đã đạt.</p>
<p class="alert alert-warning">Cấu trúc đề này áp dụng đến hết ngày 28/2/2027. Từ 1/3/2027 số câu và
thời gian thi sẽ thay đổi.</p>
</section>'''
    trang_luyen_tap = f'''
<section class="container py-4 text-center">
<h2>Luyện tập không giới hạn</h2>
<p>Mỗi lượt là {hang.tong_so_cau} câu mới từ bộ {so_cau_bo} câu. Bạn biết ngay đáp án đúng sau từng câu
và làm lại bao nhiêu lần cũng được.</p>
<p><a class="btn btn-primary btn-lg" target="_blank" href="/survey/start/{luyen_tap.access_token}">Bắt đầu luyện tập</a></p>
</section>'''

    khoa = env['slide.channel'].create({
        'name': hang.ten_khoa,
        'channel_type': 'training',
        'enroll': 'public',
        'visibility': 'public',
        'is_published': True,
        'description': f'<p>Luyện bộ {so_cau_bo} câu hỏi và thi thử theo cấu trúc đề {hang.ten}.</p>',
    })
    bai_hoc = [
        {'name': 'Bắt đầu', 'is_category': True},
        {'name': 'Cấu trúc đề thi và cách tính điểm', 'slide_category': 'article',
         'html_content': huong_dan, 'is_preview': True},
        {'name': 'Luyện tập', 'is_category': True},
        {'name': f'Luyện tập {so_cau_bo} câu hỏi', 'slide_category': 'article', 'html_content': trang_luyen_tap},
        {'name': 'Thi thử', 'is_category': True},
        {'name': f'Thi thử {hang.ten}', 'slide_category': 'certification', 'survey_id': thi_thu.id},
    ]
    env['slide.slide'].create([
        {**vals, 'channel_id': khoa.id, 'sequence': i, 'is_published': True}
        for i, vals in enumerate(bai_hoc, start=1)
    ])
    print(f'[{hang.ma}] Đã dựng khóa: mỗi bài {thi_thu.question_count} câu, '
          f'mức đạt {hang.muc_dat}%, điểm câu liệt {hang.diem_cau_liet}')
    return khoa


def khoa_nhan_dang(noi_dung, phuong_an, ma_anh):
    return noi_dung.strip(), tuple(pa.strip() for pa in phuong_an), ma_anh


def ma_anh_nguon(ten):
    if not ten:
        return ''
    return hashlib.sha1((NGUON / 'imgs' / 'questions' / ten).read_bytes()).hexdigest()


def bo_sung_on_tap(env, hang, khoa, tat_ca_cau):
    """Gán mã và lời giải thích cho câu hỏi, thêm bài ôn lại câu sai."""
    # Nhiều câu trùng cả chữ lẫn phương án, chỉ khác ảnh, nên phải so cả ảnh. So theo
    # nội dung ảnh (checksum), không theo tên: vài tệp ảnh khác tên nhưng giống hệt
    # nhau, và lay_anh dùng lại ảnh có cùng nội dung.
    nguon = {
        khoa_nhan_dang(
            cau['content'],
            [cau[f'option{i}'] for i in range(1, 5) if cau[f'option{i}'].strip()],
            ma_anh_nguon(cau['image'])): cau
        for cau in tat_ca_cau
    }
    assert len(nguon) == len(tat_ca_cau)

    bai_hoc = khoa.slide_ids
    thi_thu = bai_hoc.survey_id
    luyen_tap = env['survey.survey'].search([('title', '=', hang.ten_luyen_tap)])
    thi_thu.ensure_one()
    luyen_tap.ensure_one()

    chua_khop = []
    for cau in (thi_thu | luyen_tap).question_ids.filtered(lambda cau: not cau.reference):
        id_anh = re.search(r'/web/image/(\d+)', cau.description or '')
        ma_anh = env['ir.attachment'].browse(int(id_anh[1])).checksum if id_anh else ''
        goc = nguon.get(khoa_nhan_dang(cau.title, cau.suggested_answer_ids.mapped('value'), ma_anh))
        if not goc:
            chua_khop.append(cau.title)
            continue
        giai_thich = re.sub(r'\s*<br\s*/?>\s*', '\n', goc['explanation']).strip()
        cau.write({
            'reference': f'GPLX-{goc["id"]:03}',
            'explanation': cau.explanation or giai_thich,
        })

    if not luyen_tap.review_survey_id:
        luyen_tap.review_survey_id = luyen_tap
    if not thi_thu.review_survey_id:
        thi_thu.review_survey_id = luyen_tap

    if TEN_ON_CAU_SAI not in bai_hoc.mapped('name'):
        bai_luyen_tap = bai_hoc.filtered(lambda bai: luyen_tap.access_token in (bai.html_content or ''))
        # Đẩy các bài phía sau xuống một bậc để chèn bài mới ngay sau bài luyện tập.
        for bai in bai_hoc.filtered(lambda bai: bai.sequence > bai_luyen_tap.sequence):
            bai.sequence += 1
        env['slide.slide'].create({
            'name': TEN_ON_CAU_SAI,
            'channel_id': khoa.id,
            'sequence': bai_luyen_tap.sequence + 1,
            'slide_category': 'article',
            'is_published': True,
            'html_content': f'''
<section class="container py-4 text-center">
<h2>Ôn lại câu sai</h2>
<p>Gồm mọi câu bạn làm sai ở phần Luyện tập và Thi thử. Trả lời đúng câu nào thì câu đó
được bỏ khỏi danh sách, sai lại thì câu đó quay lại.</p>
<p><a class="btn btn-primary btn-lg" target="_blank" href="/survey/review/{luyen_tap.access_token}">Ôn câu sai của tôi</a></p>
</section>''',
        })

    cau = (thi_thu | luyen_tap).question_ids
    print(f'[{hang.ma}] Đã bổ sung ôn tập: {len(cau.filtered("reference"))}/{len(cau)} câu có mã, '
          f'{len(cau.filtered("explanation"))} câu có giải thích, {len(chua_khop)} câu không khớp nguồn')
    for tieu_de in chua_khop:
        print('  Không khớp:', tieu_de)


def chay(env):
    if env.cr.dbname != DB_CHO_PHEP:
        raise SystemExit(f'Dừng lại: script chỉ chạy trên {DB_CHO_PHEP}, không phải {env.cr.dbname}.')
    if 'review_survey_id' not in env['survey.survey']._fields:
        raise SystemExit('Dừng lại: chưa cài module survey_answer_review.')
    can_dung = [ma.strip() for ma in os.environ.get('HANG_CAN_DUNG', '').split(',') if ma.strip()] or list(HANG)
    la = set(can_dung) - set(HANG)
    if la:
        raise SystemExit(f'Dừng lại: không có hạng {", ".join(sorted(la))}. Các hạng có: {", ".join(HANG)}.')

    env = env(context=dict(env.context, lang='vi_VN', tracking_disable=True))
    tat_ca_cau = json.loads((NGUON / 'data' / 'questions.json').read_text(encoding='utf-8'))
    kho_anh = {}
    for ma in can_dung:
        hang = Hang(ma, HANG[ma], tat_ca_cau)
        khoa = env['slide.channel'].with_context(active_test=False).search(
            [('name', '=', hang.ten_khoa)], limit=1)
        if khoa:
            print(f'[{ma}] Khóa đã có sẵn, chỉ bổ sung phần còn thiếu.')
        else:
            khoa = dung_khoa(env, hang, kho_anh)
        bo_sung_on_tap(env, hang, khoa, tat_ca_cau)
        # Lưu sau từng hạng, để lỗi ở hạng sau không làm mất các hạng đã dựng.
        env.cr.commit()


chay(env)  # noqa: F821  (env do odoo-bin shell cung cấp)
