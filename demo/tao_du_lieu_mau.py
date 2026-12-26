# Tạo khóa học mẫu, sản phẩm bán khóa học và tài khoản demo.
# setup.sh chạy file này bằng odoo-bin shell trên cơ sở dữ liệu mới.
#
# Nội dung khóa học được viết riêng cho bản demo, không lấy từ sách hay bộ câu hỏi
# có bản quyền. Giá, mức đạt và thời gian làm bài là số mẫu, không phải quy định thật.
import os
import secrets
from pathlib import Path

from odoo.fields import Command
from odoo.modules.module import get_module_path
from odoo.tools.binary import BinaryBytes

TEN_KHOA = 'Nhập môn phân tích nghiệp vụ (khóa mẫu)'
GIA_MAU = 499000
MUC_DAT_MAU = 70
PHUT_MAU = 10

# (mã, câu hỏi, các phương án, vị trí phương án đúng, giải thích)
CAU_HOI = [
    ('BA-01', 'Việc nào thuộc về phân tích nghiệp vụ?',
     ['Tìm hiểu nhu cầu và mô tả yêu cầu', 'Viết mã nguồn', 'Lắp đặt máy chủ'], 0,
     'Phân tích nghiệp vụ tìm hiểu nhu cầu của tổ chức và mô tả yêu cầu để chọn giải pháp phù hợp.'),
    ('BA-02', 'Ai là bên liên quan của một dự án bán khóa học trực tuyến?',
     ['Chỉ người trả tiền cho dự án', 'Mọi người chịu ảnh hưởng hoặc có ảnh hưởng tới dự án', 'Chỉ đội phát triển'], 1,
     'Bên liên quan gồm cả người chịu ảnh hưởng, ví dụ học viên, kế toán và người hỗ trợ khách hàng.'),
    ('BA-03', 'Phần nào của user story nói lên lý do cần tính năng?',
     ['"Là một..."', '"Tôi muốn..."', '"Để..."'], 2,
     'Phần "Để..." nêu lợi ích. Biết lý do thì đội phát triển mới chọn được cách làm phù hợp.'),
    ('BA-04', 'Tiêu chí chấp nhận nào kiểm tra được?',
     ['Trang web phải thân thiện', 'Sau khi thanh toán, học viên mở được khóa học',
      'Hệ thống chạy thật nhanh'], 1,
     'Tiêu chí tốt có kết quả rõ ràng để trả lời đạt hay không đạt. "Thân thiện" và "nhanh" chưa đo được.'),
    ('BA-05', 'Câu hỏi mở phù hợp để làm gì?',
     ['Để người được hỏi kể về cách làm hiện tại', 'Để xác nhận một con số', 'Để kết thúc buổi phỏng vấn'], 0,
     'Câu hỏi mở giúp người được hỏi kể chi tiết. Câu hỏi đóng hợp với việc xác nhận lại.'),
    ('BA-06', 'Khi một quy tắc nghiệp vụ chưa rõ, nên làm gì?',
     ['Tự đoán để kịp tiến độ', 'Bỏ quy tắc đó đi', 'Ghi thành câu hỏi mở và hỏi người có thẩm quyền'], 2,
     'Đoán quy tắc dễ gây sai lệch. Ghi lại câu hỏi mở giúp mọi người biết điều gì chưa được chốt.'),
]


def trang(tieu_de, noi_dung):
    return f'<section class="container py-4"><h2>{tieu_de}</h2>{noi_dung}</section>'


def trac_nghiem(*ma_cau):
    """Câu trắc nghiệm nhỏ ở cuối bài học (khác với bài khảo sát)."""
    return [
        Command.create({
            'sequence': thu_tu,
            'question': cau_hoi,
            'answer_ids': [Command.create({
                'sequence': i,
                'text_value': phuong_an,
                'is_correct': i == dung,
                'comment': giai_thich if i != dung else False,
            }) for i, phuong_an in enumerate(cac_phuong_an)],
        })
        for thu_tu, (ma, cau_hoi, cac_phuong_an, dung, giai_thich) in enumerate(CAU_HOI, start=1)
        if ma in ma_cau
    ]


def tao_bai_khao_sat(env, tieu_de, mo_ta, **vals):
    return env['survey.survey'].create({
        'title': tieu_de,
        'description': f'<p>{mo_ta}</p>',
        'access_mode': 'public',
        'users_login_required': True,
        'questions_selection': 'random',
        'questions_layout': 'page_per_question',
        'progression_mode': 'number',
        'scoring_success_min': MUC_DAT_MAU,
        'question_and_page_ids': [
            Command.create({
                'title': 'Câu hỏi', 'is_page': True, 'question_type': False,
                'sequence': 0, 'random_questions_count': len(CAU_HOI),
            }),
            *(Command.create({
                'title': cau_hoi,
                'reference': ma,
                'explanation': giai_thich,
                'question_type': 'simple_choice',
                'sequence': thu_tu,
                'suggested_answer_ids': [Command.create({
                    'sequence': i,
                    'value': phuong_an,
                    'is_correct': i == dung,
                    'answer_score': 1 if i == dung else 0,
                }) for i, phuong_an in enumerate(cac_phuong_an)],
            }) for thu_tu, (ma, cau_hoi, cac_phuong_an, dung, giai_thich) in enumerate(CAU_HOI, start=1)),
        ],
        **vals,
    })


def tao_khoa_hoc(env, anh):
    luyen_tap = tao_bai_khao_sat(
        env, 'Luyện tập (khóa mẫu)', 'Đáp án và lời giải thích hiện ngay sau từng câu.',
        scoring_type='scoring_with_answers_after_page')
    luyen_tap.review_survey_id = luyen_tap
    kiem_tra = tao_bai_khao_sat(
        env, 'Kiểm tra cuối khóa (khóa mẫu)',
        f'{len(CAU_HOI)} câu, làm trong {PHUT_MAU} phút, đạt từ {MUC_DAT_MAU}%.',
        scoring_type='scoring_with_answers', certification=True, certification_mail_template_id=False,
        users_can_go_back=True, is_time_limited=True, time_limit=PHUT_MAU, review_survey_id=luyen_tap.id)

    san_pham = env['product.product'].create({
        'name': TEN_KHOA,
        'type': 'service',
        'service_tracking': 'course',
        'invoice_policy': 'order',
        'list_price': GIA_MAU,
        'taxes_id': [Command.clear()],
        'description_ecommerce': '<p>Khóa học mẫu dùng để demo. Giá là số mẫu.</p>',
        'image_1920': anh,
        'is_published': True,
    })
    khoa = env['slide.channel'].create({
        'name': TEN_KHOA,
        'user_id': env.ref('base.user_admin').id,
        'channel_type': 'training',
        'enroll': 'payment',
        'product_id': san_pham.id,
        'visibility': 'public',
        'is_published': True,
        'image_1920': anh,
        'description': '<p>Tìm hiểu nhu cầu, viết user story và tiêu chí chấp nhận qua các bài học ngắn.</p>',
        'track_label': 'Lộ trình',
        'track_ids': [
            Command.create({'name': 'Người mới', 'sequence': 1, 'description': 'Chưa từng làm dự án phần mềm'}),
            Command.create({'name': 'Tester chuyển sang BA', 'sequence': 2, 'description': 'Đã quen với kiểm thử'}),
        ],
    })
    nguoi_moi, tester = khoa.track_ids.sorted('sequence')
    khoa.default_track_id = nguoi_moi

    nut = '<p><a class="btn btn-primary btn-lg" target="_blank" href="{}">{}</a></p>'
    bai_hoc = [
        {'name': 'Bắt đầu', 'is_category': True},
        {'name': 'Phân tích nghiệp vụ là gì?', 'slide_category': 'article', 'is_preview': True,
         'html_content': trang('Phân tích nghiệp vụ là gì?', '''
<p>Phân tích nghiệp vụ là việc tìm hiểu nhu cầu của tổ chức, rồi mô tả yêu cầu để chọn ra giải pháp phù hợp.</p>
<p>Ví dụ: chủ cửa hàng nói "tôi cần một trang web". Người phân tích hỏi tiếp để hiểu nhu cầu thật là
bán được khóa học mà không phải xử lý từng đơn bằng tay.</p>
<ul><li>Bắt đầu từ vấn đề, không bắt đầu từ tính năng.</li>
<li>Ghi lại yêu cầu bằng ngôn ngữ mà cả người kinh doanh và lập trình viên đều hiểu.</li>
<li>Kiểm tra lại với người đưa ra nhu cầu.</li></ul>''')},
        {'name': 'Xác định các bên liên quan', 'slide_category': 'article',
         'html_content': trang('Xác định các bên liên quan', '''
<p>Bên liên quan là người chịu ảnh hưởng hoặc có ảnh hưởng tới dự án.</p>
<table class="table"><thead><tr><th>Bên liên quan</th><th>Họ quan tâm điều gì</th></tr></thead><tbody>
<tr><td>Học viên</td><td>Mua nhanh, vào học được ngay</td></tr>
<tr><td>Người soạn khóa học</td><td>Dễ đăng và sửa bài</td></tr>
<tr><td>Kế toán</td><td>Đơn hàng khớp với tiền nhận được</td></tr></tbody></table>'''),
         'question_ids': trac_nghiem('BA-01', 'BA-02')},
        {'name': 'Viết yêu cầu', 'is_category': True},
        {'name': 'User story và tiêu chí chấp nhận', 'slide_category': 'article',
         'html_content': trang('User story và tiêu chí chấp nhận', '''
<p>User story mô tả nhu cầu theo mẫu:</p>
<blockquote class="blockquote">Là một <b>học viên</b>, tôi muốn <b>vào học ngay sau khi thanh toán</b>,
để <b>không phải chờ người bán duyệt</b>.</blockquote>
<p>Tiêu chí chấp nhận cho biết khi nào story được xem là xong:</p>
<ul><li>Khi thanh toán thành công thì học viên mở được mọi bài học.</li>
<li>Khi chưa thanh toán thì chỉ xem được bài học thử.</li></ul>'''),
         'question_ids': trac_nghiem('BA-03', 'BA-04')},
        {'name': 'Đặt câu hỏi khi phỏng vấn', 'slide_category': 'article',
         'track_ids': [Command.set(nguoi_moi.ids)],
         'html_content': trang('Đặt câu hỏi khi phỏng vấn', '''
<p>Mở đầu bằng câu hỏi mở: "Anh/chị kể giúp một đơn hàng gần đây được xử lý thế nào?"</p>
<p>Sau đó dùng câu hỏi đóng để xác nhận: "Vậy đơn chỉ được duyệt sau khi nhận đủ tiền, đúng không?"</p>
<p>Điều gì chưa rõ thì ghi thành câu hỏi mở, không tự đoán.</p>''')},
        {'name': 'Từ test case đến tiêu chí chấp nhận', 'slide_category': 'article',
         'track_ids': [Command.set(tester.ids)],
         'html_content': trang('Từ test case đến tiêu chí chấp nhận', '''
<p>Test case mô tả từng bước và dữ liệu cụ thể. Tiêu chí chấp nhận mô tả kết quả cần đạt, không nói cách bấm.</p>
<table class="table"><tbody>
<tr><th>Test case</th><td>Mở giỏ hàng, bấm Thanh toán, chọn thẻ, kiểm tra trang xác nhận</td></tr>
<tr><th>Tiêu chí chấp nhận</th><td>Khi thanh toán thành công thì học viên mở được khóa học</td></tr></tbody></table>''')},
        {'name': 'Luyện tập và kiểm tra', 'is_category': True},
        {'name': 'Luyện tập', 'slide_category': 'article',
         'html_content': trang('Luyện tập', '<p>Bạn xem được đáp án và lời giải thích ngay sau từng câu.</p>'
                               + nut.format(f'/survey/start/{luyen_tap.access_token}', 'Bắt đầu luyện tập'))},
        {'name': 'Ôn lại câu sai', 'slide_category': 'article',
         'html_content': trang('Ôn lại câu sai', '<p>Chỉ gồm những câu bạn trả lời sai ở phần Luyện tập và '
                               'Kiểm tra. Trả lời đúng câu nào thì câu đó được bỏ khỏi danh sách.</p>'
                               + nut.format(f'/survey/review/{luyen_tap.access_token}', 'Ôn câu sai của tôi'))},
        {'name': 'Kiểm tra cuối khóa', 'slide_category': 'certification', 'survey_id': kiem_tra.id},
    ]
    env['slide.slide'].create([
        {**vals, 'channel_id': khoa.id, 'sequence': i, 'is_published': True}
        for i, vals in enumerate(bai_hoc, start=1)
    ])
    return khoa


def tao_tai_khoan(env):
    """Mật khẩu ngẫu nhiên, vì địa chỉ demo có thể được chia sẻ công khai."""
    mat_khau_admin = secrets.token_urlsafe(12)
    mat_khau_hoc_vien = secrets.token_urlsafe(9)
    env.ref('base.user_admin').write({'password': mat_khau_admin, 'lang': 'vi_VN'})
    hoc_vien = env['res.users'].with_context(no_reset_password=True).create({
        'name': 'Học viên Demo',
        'login': 'hocvien',
        'password': mat_khau_hoc_vien,
        'lang': 'vi_VN',
        # Có điểm sẵn thì trang Khóa học không hiện thông báo yêu cầu xác minh email.
        'karma': 3,
        'group_ids': [Command.set(env.ref('base.group_portal').ids)],
    })
    # Điền sẵn địa chỉ mẫu để lúc demo không phải nhập ở bước thanh toán.
    hoc_vien.partner_id.write({
        'email': 'hocvien@example.com',
        'phone': '0900000000',
        'street': 'Địa chỉ mẫu',
        'city': 'Thành phố Hồ Chí Minh',
        'state_id': env.ref('base.state_vn_VN-SG').id,
        'zip': '700000',
        'country_id': env.ref('base.vn').id,
    })
    Path(os.environ['DEMO_ACCOUNTS_FILE']).write_text(
        'Vai trò | Đăng nhập | Mật khẩu\n'
        f'Quản trị | admin | {mat_khau_admin}\n'
        f'Học viên | hocvien | {mat_khau_hoc_vien}\n', encoding='utf-8')


def chay(env):
    if env.cr.dbname != 'streamline_demo':
        raise SystemExit(f'Dừng lại: script chỉ chạy trên streamline_demo, không phải {env.cr.dbname}.')
    env = env(context=dict(env.context, lang='vi_VN', tracking_disable=True))

    vi = env['res.lang']._activate_lang('vi_VN')
    website = env['website'].search([], limit=1)
    website.write({'name': 'Streamline Store (demo)', 'language_ids': [Command.link(vi.id)], 'default_lang_id': vi.id})
    env['website.menu'].search([('url', '=', '/slides')]).write({'name': 'Khóa học'})
    # Sản phẩm "Course Access" có sẵn của Odoo không gắn với khóa nào.
    env.ref('website_sale_slides.default_product_course').is_published = False

    anh = BinaryBytes(
        (Path(get_module_path('streamline_ecommerce_theme')) / 'static/src/img/story_laptop_desk.jpg').read_bytes())
    khoa = tao_khoa_hoc(env, anh)
    tao_tai_khoan(env)
    # Tạo sẵn JS và CSS để lần mở trang đầu tiên trong buổi demo không phải chờ.
    env['ir.qweb']._pregenerate_assets_bundles()
    env.cr.commit()
    print(f'Đã tạo khóa "{khoa.name}": {khoa.total_slides} bài, {len(khoa.track_ids)} lộ trình.')


chay(env)  # noqa: F821  (env do odoo-bin shell cung cấp)
