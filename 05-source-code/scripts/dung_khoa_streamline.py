# Dựng khóa "Streamline English Departures" bằng eLearning, Surveys và module
# survey_answer_review.
#
# Nội dung chia thành các khối 10 unit, mỗi khối một file noi-dung-uAA-BB.json. Mỗi unit
# là một bài học dạng bài viết gồm lời bài, bài nghe, ảnh trang sách và phần trắc nghiệm
# của eLearning ở cuối bài. Học viên phải trả lời đúng hết thì bài mới được tính là đã
# học. Sau mỗi khối có phần ôn tập: luyện tập tổng hợp, ôn câu sai và bài kiểm tra rút
# ngẫu nhiên 2 câu mỗi unit.
#
# Chỉ dùng nội bộ: sách và bài nghe thuộc bản quyền Oxford University Press. Khóa chỉ
# hiện với học viên được mời (tài khoản HOC_VIEN_THU).
#
# Chạy từ thư mục "OdooCE20" (xem lệnh trong 05-source-code/scripts/README.md). Script chỉ chạy
# trên DB_CHO_PHEP. Chạy lại thì chỉ thêm các khối chưa có vào cuối khóa; khối đã có
# (theo tên phần "Unit AA–BB") không bị đụng tới, nên tiến độ của học viên được giữ.
import json
import random
from html import escape
from pathlib import Path

DB_CHO_PHEP = 'streamline_elearning'
NGUON = Path('../00-input/sources/1st_Steamline english Departures')
ANH_WEB = Path('../00-input/sources/STREAMLINE-ENGLISH/img')
TEN_KHOA = 'Streamline English Departures (bản thử nội bộ)'
TEN_KHOA_CU = 'Streamline English Departures: unit 1–10 (bản thử)'
MO_TA_KHOA = ('<p>Bản thử nội bộ giáo trình Streamline English Departures, gồm bài nghe, lời bài, ngữ pháp '
              'và trắc nghiệm từng unit, ôn tập và kiểm tra sau mỗi 10 unit. Câu hỏi do AI soạn nháp, '
              'chưa được giáo viên duyệt.</p>')
CAU_MOI_UNIT = 2
MUC_DAT = 70.0
PHUT_KIEM_TRA = 20
HOC_VIEN_THU = 'hocvien'


def ma_cau(unit, so_thu_tu):
    return f'SED-U{unit["so"]:02}-Q{so_thu_tu:02}'


def vi_tri_dap_an_dung(unit):
    """Vị trí (từ 0) của đáp án đúng cho từng câu của unit, rải đều trong unit để học
    viên không đoán được theo vị trí. Cố định theo số unit: chạy lại cho cùng kết quả."""
    vi_tri = [k % 3 for k in range(len(unit['cau_hoi']))]
    random.Random(f'SED-U{unit["so"]}').shuffle(vi_tri)
    return [p % len(cau['dap_an']) for p, cau in zip(vi_tri, unit['cau_hoi'])]


def dap_an_xao_tron(cau, ma, vi_tri_dung):
    """Trả về [(chữ, đúng?)]: đáp án sai xáo theo mã câu, đáp án đúng đặt ở vi_tri_dung."""
    sai = [chu for i, chu in enumerate(cau['dap_an']) if i != cau['dung']]
    random.Random(ma).shuffle(sai)
    dap_an = [(chu, False) for chu in sai]
    dap_an.insert(vi_tri_dung, (cau['dap_an'][cau['dung']], True))
    return dap_an


def tao_dinh_kem(env, duong_dan, bai, kieu='content'):
    """Gắn file vào bài học và trả về đường dẫn có access token. Học viên (người dùng
    portal) không đọc được file chỉ nhờ quyền xem bài học, nên cần token; file không
    để public, chỉ ai xem được bài học mới thấy đường dẫn."""
    dinh_kem = env['ir.attachment'].create({
        'name': duong_dan.name,
        'raw': duong_dan.read_bytes(),
        'res_model': 'slide.slide',
        'res_id': bai.id,
    })
    return f'/web/{kieu}/{dinh_kem.id}?access_token={dinh_kem.generate_access_token()[0]}'


def html_bai_hoc(env, unit, bai):
    phan = [f'<section class="container py-3"><h2>Unit {unit["so"]}: {escape(unit["ten"])}</h2>']

    file_nghe = NGUON / f'{unit["so"]:02}.mp3'
    if file_nghe.exists():
        nghe = tao_dinh_kem(env, file_nghe, bai)
        phan.append(
            '<h3>Nghe</h3>'
            f'<p><audio controls preload="metadata" src="{escape(nghe)}" style="width:100%"></audio></p>')
    else:
        phan.append('<p class="alert alert-info">Unit này không có bài nghe trong bộ băng hiện có.</p>')

    for ten_anh in unit['anh_web']:
        anh = tao_dinh_kem(env, ANH_WEB / ten_anh, bai, 'image')
        phan.append(f'<p class="text-center"><img src="{escape(anh)}" class="img-fluid" '
                    f'alt="Tranh unit {unit["so"]}"/></p>')

    phan.append('<h3>Lời bài</h3><div class="mb-3">')
    doan = []
    for dong in unit['loi'] + [None]:
        if dong is None:
            if doan:
                phan.append('<p>' + '<br/>'.join(doan) + '</p>')
                doan = []
            continue
        nguoi_noi, chu = dong
        doan.append((f'<b>{escape(nguoi_noi)}</b> ' if nguoi_noi else '') + escape(chu))
    phan.append('</div>')

    phan.append(f'<h3>Ngữ pháp</h3><p>{escape(unit["ngu_phap"])}</p>')

    phan.append('<h3>Trang sách</h3>')
    for trang in unit['trang']:
        anh = tao_dinh_kem(env, NGUON / 'trang-scan' / f'page{trang:02}.jpg', bai, 'image')
        phan.append(f'<p class="text-center"><img src="{escape(anh)}" class="img-fluid border" '
                    f'alt="Trang {trang} của sách"/></p>')

    phan.append(nut_trac_nghiem(unit, bai) + '</section>')
    return ''.join(phan)


def nut_trac_nghiem(unit, bai):
    """Nút mở thẳng phần trắc nghiệm của bài. Ở chế độ toàn màn hình (mặc định của khóa
    loại training), Odoo để trắc nghiệm thành một mục riêng sau bài học, không hiện ngay
    dưới nội dung, nên học viên dễ bỏ sót."""
    return (
        '<div class="o_sed_nut_trac_nghiem alert alert-warning text-center mt-4">'
        f'<p class="mb-2"><b>Làm trắc nghiệm unit {unit["so"]}</b> ({len(unit["cau_hoi"])} câu). '
        'Bài được tính là đã học khi bạn trả lời đúng tất cả các câu.</p>'
        f'<a class="btn btn-primary btn-lg" href="{bai.website_url}?fullscreen=1&amp;quiz=1">'
        f'Làm trắc nghiệm unit {unit["so"]}</a>'
        '<p class="mb-0 mt-2"><small>Hoặc bấm mục <b>Quiz</b> ngay dưới tên bài ở thanh bên trái, '
        'hay nút <b>Tiếp theo</b>.</small></p></div>')


def tao_bai_unit(env, khoa, unit, thu_tu):
    bai = env['slide.slide'].create({
        'name': f'Unit {unit["so"]}: {unit["ten"]}',
        'channel_id': khoa.id,
        'sequence': thu_tu,
        'slide_category': 'article',
        'is_published': True,
        'is_preview': unit['so'] == 1,
    })
    bai.html_content = html_bai_hoc(env, unit, bai)
    vi_tri = vi_tri_dap_an_dung(unit)
    env['slide.question'].create([{
        'slide_id': bai.id,
        'sequence': i,
        'question': cau['hoi'],
        'answer_ids': [(0, 0, {
            'text_value': chu,
            'is_correct': dung,
            'comment': cau['giai_thich'],
            'sequence': j,
        }) for j, (chu, dung) in enumerate(dap_an_xao_tron(cau, ma_cau(unit, i), vi_tri[i - 1]), start=1)],
    } for i, cau in enumerate(unit['cau_hoi'], start=1)])
    return bai


def tao_cau_hoi_survey(env, bai_thi, units):
    vals_list = []
    for unit in units:
        vals_list.append({
            'survey_id': bai_thi.id,
            'title': f'Unit {unit["so"]}: {unit["ten"]}',
            'is_page': True,
            'question_type': False,
            'random_questions_count': CAU_MOI_UNIT,
            'sequence': len(vals_list) + 1,
        })
        vi_tri = vi_tri_dap_an_dung(unit)
        for i, cau in enumerate(unit['cau_hoi'], start=1):
            ma = ma_cau(unit, i)
            vals_list.append({
                'survey_id': bai_thi.id,
                'title': f'Unit {unit["so"]} · {cau["hoi"]}',
                'question_type': 'simple_choice',
                'sequence': len(vals_list) + 1,
                'reference': ma,
                'explanation': cau['giai_thich'],
                'suggested_answer_ids': [(0, 0, {
                    'value': chu,
                    'is_correct': dung,
                    'answer_score': 1 if dung else 0,
                    'sequence': j,
                }) for j, (chu, dung) in enumerate(dap_an_xao_tron(cau, ma, vi_tri[i - 1]), start=1)],
            })
    env['survey.question'].create(vals_list)


def nhan_khoi(units):
    return f'{units[0]["so"]}–{units[-1]["so"]}'


def tao_bai_on_tap(env, units):
    so_cau = CAU_MOI_UNIT * len(units)
    khoi = nhan_khoi(units)
    chung = {
        'questions_selection': 'random',
        'questions_layout': 'page_per_question',
        'progression_mode': 'number',
        'access_mode': 'public',
        'users_login_required': True,
    }
    luyen_tap = env['survey.survey'].create({
        **chung,
        'title': f'Streamline Departures: luyện tập unit {khoi}',
        'description': (f'<p>Mỗi lượt gồm {so_cau} câu, {CAU_MOI_UNIT} câu mỗi unit, không giới hạn thời gian. '
                        'Đáp án đúng và lời giải thích hiện ngay sau từng câu.</p>'),
        'scoring_type': 'scoring_with_answers_after_page',
        'users_can_go_back': False,
    })
    kiem_tra = env['survey.survey'].create({
        **chung,
        'title': f'Streamline Departures: kiểm tra unit {khoi}',
        'description': (f'<p>Đề gồm <b>{so_cau} câu</b>, {CAU_MOI_UNIT} câu mỗi unit, làm trong '
                        f'<b>{PHUT_KIEM_TRA} phút</b>. Đạt khi đúng từ {MUC_DAT:.0f}%.</p>'
                        '<p>Bạn có thể quay lại câu trước để sửa. Câu bỏ trống tính là sai.</p>'),
        'scoring_type': 'scoring_with_answers',
        'scoring_success_min': MUC_DAT,
        'users_can_go_back': True,
        'is_time_limited': True,
        'time_limit': PHUT_KIEM_TRA,
        'certification': True,
        'certification_mail_template_id': False,
    })
    for bai_thi in (luyen_tap, kiem_tra):
        tao_cau_hoi_survey(env, bai_thi, units)
    luyen_tap.review_survey_id = luyen_tap
    kiem_tra.review_survey_id = luyen_tap
    return luyen_tap, kiem_tra


def doc_cac_khoi():
    """Các khối nội dung theo thứ tự unit, mỗi file noi-dung-uAA-BB.json là một khối."""
    khoi = []
    for duong_dan in sorted(NGUON.glob('noi-dung-u*.json')):
        units = json.loads(duong_dan.read_text(encoding='utf-8'))['units']
        for unit in units:
            assert all(0 <= cau['dung'] < len(cau['dap_an']) for cau in unit['cau_hoi']), unit['so']
            assert len(unit['cau_hoi']) >= CAU_MOI_UNIT, unit['so']
            for trang in unit['trang']:
                assert (NGUON / 'trang-scan' / f'page{trang:02}.jpg').exists(), (unit['so'], trang)
            for ten_anh in unit['anh_web']:
                assert (ANH_WEB / ten_anh).exists(), (unit['so'], ten_anh)
        khoi.append(units)
    so_unit = [unit['so'] for units in khoi for unit in units]
    assert so_unit == list(range(1, len(so_unit) + 1)), 'các unit phải liền nhau, bắt đầu từ 1'
    return khoi


def lay_hoac_tao_khoa(env):
    Khoa = env['slide.channel'].with_context(active_test=False)
    khoa = Khoa.search([('name', '=', TEN_KHOA)]) or Khoa.search([('name', '=', TEN_KHOA_CU)])
    if len(khoa) > 1:
        raise SystemExit(f'Dừng lại: có {len(khoa)} khóa trùng tên, cần giữ lại một khóa.')
    if khoa:
        khoa.write({'name': TEN_KHOA, 'description': MO_TA_KHOA})
        # bản thử đầu tiên chỉ có một khối, phần ôn tập chưa ghi số unit
        cu = env['slide.slide'].search([('channel_id', '=', khoa.id), ('name', 'in', ('Ôn tập', 'Ôn lại câu sai'))])
        for bai in cu:
            bai.name = f'{bai.name} unit 1–10'
        return khoa
    return Khoa.create({
        'name': TEN_KHOA,
        'channel_type': 'training',
        'enroll': 'invite',
        'visibility': 'members',
        'is_published': True,
        'description': MO_TA_KHOA,
    })


def them_khoi(env, khoa, units, thu_tu):
    """Thêm phần "Unit AA–BB" với các bài unit, rồi phần ôn tập của khối, từ vị trí thu_tu."""
    khoi = nhan_khoi(units)
    env['slide.slide'].create({'name': f'Unit {khoi}', 'channel_id': khoa.id, 'is_category': True,
                               'sequence': thu_tu, 'is_published': True})
    for unit in units:
        thu_tu += 1
        tao_bai_unit(env, khoa, unit, thu_tu)

    luyen_tap, kiem_tra = tao_bai_on_tap(env, units)
    so_cau = CAU_MOI_UNIT * len(units)
    bai_on_tap = [
        {'name': f'Ôn tập unit {khoi}', 'is_category': True},
        {'name': f'Luyện tập tổng hợp unit {khoi}', 'slide_category': 'article', 'html_content': f'''
<section class="container py-4 text-center">
<h2>Luyện tập tổng hợp unit {khoi}</h2>
<p>Mỗi lượt là {so_cau} câu mới, {CAU_MOI_UNIT} câu mỗi unit. Bạn biết ngay đáp án đúng sau từng câu
và làm lại bao nhiêu lần cũng được.</p>
<p><a class="btn btn-primary btn-lg" target="_blank" href="/survey/start/{luyen_tap.access_token}">Bắt đầu luyện tập</a></p>
</section>'''},
        {'name': f'Ôn lại câu sai unit {khoi}', 'slide_category': 'article', 'html_content': f'''
<section class="container py-4 text-center">
<h2>Ôn lại câu sai unit {khoi}</h2>
<p>Gồm mọi câu bạn làm sai ở phần Luyện tập tổng hợp và Kiểm tra unit {khoi}. Trả lời đúng câu nào thì
câu đó được bỏ khỏi danh sách, sai lại thì câu đó quay lại.</p>
<p><a class="btn btn-primary btn-lg" target="_blank" href="/survey/review/{luyen_tap.access_token}">Ôn câu sai của tôi</a></p>
</section>'''},
        {'name': f'Kiểm tra unit {khoi}', 'slide_category': 'certification', 'survey_id': kiem_tra.id},
    ]
    env['slide.slide'].create([
        {**vals, 'channel_id': khoa.id, 'sequence': thu_tu + i, 'is_published': True}
        for i, vals in enumerate(bai_on_tap, start=1)
    ])
    return thu_tu + len(bai_on_tap) + 1


def chay(env):
    if env.cr.dbname != DB_CHO_PHEP:
        raise SystemExit(f'Dừng lại: script chỉ chạy trên {DB_CHO_PHEP}, không phải {env.cr.dbname}.')
    if 'review_survey_id' not in env['survey.survey']._fields:
        raise SystemExit('Dừng lại: chưa cài module survey_answer_review.')
    env = env(context=dict(env.context, lang='vi_VN', tracking_disable=True))
    hoc_vien = env['res.users'].search([('login', '=', HOC_VIEN_THU)])
    if not hoc_vien:
        raise SystemExit(f'Dừng lại: không có tài khoản học viên thử "{HOC_VIEN_THU}".')

    cac_khoi = doc_cac_khoi()
    khoa = lay_hoac_tao_khoa(env)
    bai_cua_khoa = env['slide.slide'].with_context(active_test=False).search([('channel_id', '=', khoa.id)])
    phan_da_co = set(bai_cua_khoa.filtered('is_category').mapped('name'))
    thu_tu = max(bai_cua_khoa.mapped('sequence'), default=0) + 1

    da_them = []
    for units in cac_khoi:
        khoi = nhan_khoi(units)
        if f'Unit {khoi}' in phan_da_co:
            continue
        ten_survey = [f'Streamline Departures: luyện tập unit {khoi}', f'Streamline Departures: kiểm tra unit {khoi}']
        if env['survey.survey'].with_context(active_test=False).search_count([('title', 'in', ten_survey)]):
            raise SystemExit(f'Dừng lại: đã có bài Khảo sát của unit {khoi} nhưng khóa chưa có phần này. '
                             'Xóa hoặc đổi tên các bài Khảo sát đó rồi chạy lại.')
        thu_tu = them_khoi(env, khoa, units, thu_tu)
        da_them.append(khoi)

    if hoc_vien.partner_id not in khoa.partner_ids:
        khoa._action_add_members(hoc_vien.partner_id)

    so_unit = sum(len(units) for units in cac_khoi)
    print(f'Khóa "{khoa.name}" (id {khoa.id}): {so_unit} unit trong {len(cac_khoi)} khối. '
          + (f'Đã thêm khối: unit {", ".join(da_them)}.' if da_them else 'Không có khối mới.'))
    env.cr.commit()


chay(env)  # noqa: F821  (env do odoo-bin shell cung cấp)
