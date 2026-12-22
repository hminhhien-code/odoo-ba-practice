# Gom 7 khóa "Ôn thi lý thuyết lái xe hạng ..." (do dung_khoa_lai_xe.py dựng) thành
# một khóa "Ôn thi lý thuyết lái xe" có 7 lộ trình (hạng), mặc định hạng B. Cần
# module website_slides_track.
#
# Mỗi hạng giữ nguyên các bài của khóa cũ (hướng dẫn, luyện tập, ôn câu sai, thi thử)
# và dùng lại đúng các bài thi trong Surveys, chỉ gắn thêm hạng cho từng bài. Các khóa
# cũ được gỡ khỏi website (không xóa), để còn đối chiếu và giữ kết quả làm bài cũ.
#
# Chạy từ thư mục "OdooCE20" (xem 05-source-code/scripts/README.md). Chạy lại khi khóa gộp đã có
# thì dừng, không dựng thêm.

DB_CHO_PHEP = 'streamline_elearning'
TEN_KHOA = 'Ôn thi lý thuyết lái xe'
HANG_MAC_DINH = 'B'

# (mã hạng, tên khóa cũ, tên hạng, mô tả loại xe theo Điều 57 Luật Trật tự, an toàn
# giao thông đường bộ 2024)
CAC_HANG = [
    ('A1', 'Ôn thi lý thuyết lái xe hạng A1', 'A1',
     'Xe mô tô hai bánh đến 125 cm³ hoặc động cơ điện đến 11 kW'),
    ('A', 'Ôn thi lý thuyết lái xe hạng A', 'A',
     'Xe mô tô hai bánh trên 125 cm³ hoặc động cơ điện trên 11 kW'),
    ('B1', 'Ôn thi lý thuyết lái xe hạng B1', 'B1', 'Xe mô tô ba bánh'),
    ('B', 'Ôn thi lý thuyết lái xe hạng B', 'B',
     'Ô tô chở người đến 8 chỗ, ô tô tải đến 3.500 kg'),
    ('C1', 'Ôn thi lý thuyết lái xe hạng C1', 'C1', 'Ô tô tải trên 3.500 kg đến 7.500 kg'),
    ('C', 'Ôn thi lý thuyết lái xe hạng C', 'C', 'Ô tô tải trên 7.500 kg'),
    ('D', 'Ôn thi lý thuyết lái xe hạng D1, D2, D', 'D1, D2, D',
     'Ô tô chở người trên 8 chỗ (D1 đến 16 chỗ, D2 đến 29 chỗ, D trên 29 chỗ)'),
]
TRUONG_CHEP = ('name', 'is_category', 'slide_category', 'html_content', 'survey_id', 'is_preview', 'description')


def chay(env):
    if env.cr.dbname != DB_CHO_PHEP:
        raise SystemExit(f'Dừng lại: script chỉ chạy trên {DB_CHO_PHEP}, không phải {env.cr.dbname}.')
    if 'track_ids' not in env['slide.channel']._fields:
        raise SystemExit('Dừng lại: chưa cài module website_slides_track.')
    env = env(context=dict(env.context, lang='vi_VN', tracking_disable=True))
    Khoa = env['slide.channel'].with_context(active_test=False)
    if Khoa.search([('name', '=', TEN_KHOA)]):
        raise SystemExit(f'Dừng lại: khóa "{TEN_KHOA}" đã có.')

    khoa_cu = {}
    for ma, ten_cu, *_ in CAC_HANG:
        khoa_cu[ma] = Khoa.search([('name', '=', ten_cu)], limit=1)
        if not khoa_cu[ma]:
            raise SystemExit(f'Dừng lại: không thấy khóa "{ten_cu}". Chạy dung_khoa_lai_xe.py trước.')

    khoa = env['slide.channel'].create({
        'name': TEN_KHOA,
        'channel_type': 'training',
        'enroll': 'public',
        'visibility': 'public',
        'is_published': True,
        'image_1920': khoa_cu[HANG_MAC_DINH].image_1920,
        'description': '<p>Chọn hạng bằng lái bạn cần thi, rồi luyện bộ câu hỏi và thi thử '
                       'theo đúng cấu trúc đề của hạng đó. Có thể đổi hạng bất cứ lúc nào.</p>',
        'track_label': 'Hạng',
        'track_ids': [
            (0, 0, {'name': ten_hang, 'description': mo_ta, 'sequence': thu_tu})
            for thu_tu, (_ma, _ten_cu, ten_hang, mo_ta) in enumerate(CAC_HANG, start=1)
        ],
    })
    lo_trinh = dict(zip((ma for ma, *_ in CAC_HANG), khoa.track_ids.sorted('sequence')))
    khoa.default_track_id = lo_trinh[HANG_MAC_DINH]

    thu_tu = 0
    for ma, *_ in CAC_HANG:
        gia_tri = []
        for bai in khoa_cu[ma].slide_ids.sorted(lambda bai: (bai.sequence, bai.id)):
            thu_tu += 1
            gia_tri.append({
                **{truong: bai[truong] for truong in TRUONG_CHEP},
                'survey_id': bai.survey_id.id,
                'channel_id': khoa.id,
                'sequence': thu_tu,
                'is_published': bai.is_published,
                'track_ids': [(6, 0, lo_trinh[ma].ids)],
            })
        bai_moi = env['slide.slide'].create(gia_tri)
        so_bai = len(bai_moi.filtered(lambda bai: not bai.is_category))
        print(f'[{ma}] Đã chép {so_bai} bài, {len(bai_moi) - so_bai} mục từ khóa cũ.')

    for cu in khoa_cu.values():
        cu.is_published = False
    print(f'Đã dựng "{TEN_KHOA}" (id {khoa.id}) với {len(khoa.track_ids)} hạng, mặc định hạng '
          f'{khoa.default_track_id.name}. Đã gỡ {len(khoa_cu)} khóa cũ khỏi website.')
    env.cr.commit()


chay(env)  # noqa: F821  (env do odoo-bin shell cung cấp)
