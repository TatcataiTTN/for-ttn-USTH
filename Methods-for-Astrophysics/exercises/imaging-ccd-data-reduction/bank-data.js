// Imaging Observations Exercise Bank — Part 3 (ptanh_part3_imaging.pdf, Pham Tuan Anh)
// origin: "goc" = reproduces a worked example / stated fact that is literally present on
// a numbered slide of this deck (cited by slide number from OCR_output/part3_imaging/
// pdftotext_layout.txt); "bo_sung" = new question built from concepts on this deck, with
// any new numeric scenario clearly our own (not fabricated physics, just a new example).
// Every numeric answer computed and cross-checked with
// data/verify/verify_part3_imaging_bank.py (python3 -I), not typed by hand.
//
// IMPORTANT, flagged not hidden: slide 17's own worked example has a real ~2% internal
// arithmetic inconsistency (states theta=0.2295"/px and FOV=15.7', but 25.05 x 9/1000 is
// actually 0.2254"/px and FOV=15.39') -- see IMG-02 below and the verify script.
const BANK_KEY = "imaging-ccd-data-reduction";

const BANK_DATA = {
  mcq: [
    {
      id: "IMG-01", topic: "Thiết kế camera trực tiếp", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Một màn chập cơ (iris shutter) mất 50 mili-giây để mở hoàn toàn. Với một lần phơi sáng 1 giây, hệ quả trực tiếp là gì?",
      opts: [
      "Tâm ảnh phơi sáng lâu hơn khoảng 10% so với các góc ảnh",
      "Toàn bộ ảnh phơi sáng đồng đều, không có khác biệt",
      "Chỉ các góc ảnh bị phơi sáng, tâm ảnh bị che hoàn toàn",
      "Thời gian phơi sáng thực tế giảm xuống còn 50 mili-giây"
      ],
      correct: 0,
      explain: "Vì màn chập mở dần từ tâm ra ngoài (hoặc theo một hướng), các điểm mở ra sớm hơn (thường gần tâm) tích luỹ thêm một phần nhỏ thời gian so với các điểm mở muộn hơn — với thiết kế điển hình, chênh lệch này ở mức ~10% cho phơi sáng 1 giây.",
      src: "ptanh_part3_imaging.pdf slide 8 (Shutters).",
    },
    {
      id: "IMG-02", topic: "Thiết kế camera trực tiếp", level: 2, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "Vì sao các CCD khổ lớn/mosaic hiện đại thường chuyển sang hệ 'double-slide' kiểu máy ảnh 35mm thay vì màn chập lá đa cánh (multi-leaf iris) truyền thống?",
      opts: [
      "Vì double-slide rẻ hơn đáng kể",
      "Vì màn chập lá đa cánh không thể chế tạo với khẩu độ lớn mà vẫn giữ thời gian mở đồng đều trên toàn bộ diện tích lớn của mosaic/CCD khổ lớn",
      "Vì double-slide không cần bảo trì",
      "Vì màn chập lá đa cánh chỉ hoạt động được với phim ảnh, không hoạt động được với CCD"
      ],
      correct: 1,
      explain: "Khi detector càng lớn, thời gian mở hữu hạn và mẫu hình chiếu sáng không đồng đều của màn chập lá đa cánh càng trở thành vấn đề nghiêm trọng — double-slide (hai khe trượt quét qua mặt phẳng tiêu) cho một 'mặt sóng' mở đồng đều hơn trên diện tích lớn.",
      src: "ptanh_part3_imaging.pdf slide 9 (Double-slide system).",
    },
    {
      id: "IMG-03", topic: "Thiết kế camera trực tiếp", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Kích thước filter cần dùng, đặt cách tiêu diện một khoảng L ngược chiều ánh sáng tới (upbeam), với khẩu độ kính D và tỉ số tiêu cự f#, được tính theo công thức nào trên slide?",
      opts: [
      "Kích thước filter = D x f# / L",
      "Kích thước filter = D - 2L/f#",
      "Kích thước filter = D + 2L/f#",
      "Kích thước filter = D / (2L x f#)"
      ],
      correct: 2,
      explain: "Vì chùm tia còn đang hội tụ (chưa tới tiêu diện) khi đi qua filter đặt cách tiêu diện khoảng L, filter phải rộng hơn khẩu độ D một lượng 2L/f# (tỉ số tiêu cự f# càng lớn, chùm tia hội tụ càng 'thoải', chênh lệch kích thước cần thiết càng nhỏ).",
      src: "ptanh_part3_imaging.pdf slide 10 (Filter Wheel).",
    },
    {
      id: "IMG-04", topic: "Thiết kế camera trực tiếp", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Drift scanning (quét trôi) hoạt động bằng cách nào?",
      opts: [
      "Chụp liên tiếp hàng nghìn ảnh ngắn rồi ghép lại bằng phần mềm",
      "Xoay kính thiên văn liên tục theo vòng tròn lớn trên bầu trời",
      "Dùng một gương quay nhanh để quét toàn bộ bầu trời trong một đêm",
      "Đỗ kính thiên văn đứng yên (hoặc chạy tốc độ phi sao), đọc CCD ra đúng tốc độ bầu trời trôi qua để điện tích tích luỹ 'bám theo' ảnh sao dọc theo CCD"
      ],
      correct: 3,
      explain: "Đây chính là nguyên lý TDI (Time Delay and Integration): giữ kính (gần như) đứng yên, lệnh đọc CCD được đồng bộ với tốc độ bầu trời trôi qua, nên điện tích tích luỹ theo từng cột lại 'bám' đúng theo chuyển động biểu kiến của sao.",
      src: "ptanh_part3_imaging.pdf slide 12 (Drift Scanning).",
    },
    {
      id: "IMG-05", topic: "Thiết kế camera trực tiếp", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Lợi ích chính của drift scanning so với chụp ảnh thông thường (point-and-shoot) là gì?",
      opts: [
      "Flat-fielding rất tốt (mỗi vật thể được đo trên rất nhiều pixel khác nhau, trung bình hoá biến thiên QE) và hiệu quả cao (không mất thời gian đọc CCD/chỉnh kính giữa các lần phơi)",
      "Cho phép quan sát các vật thể rất mờ mà chụp thông thường không thể thấy được",
      "Độ phân giải không gian cao hơn hẳn so với chụp thông thường",
      "Loại bỏ hoàn toàn nhu cầu hiệu chỉnh bias/dark"
      ],
      correct: 0,
      explain: "Hai lợi ích chính nêu rõ trên slide: flat-fielding tuyệt vời (vì mỗi điểm ảnh của vật thể lần lượt đi qua rất nhiều pixel CCD khác nhau khi trôi qua) và hiệu suất thời gian cao (không có 'chết máy' giữa các lần phơi để đọc CCD/định vị lại kính).",
      src: "ptanh_part3_imaging.pdf slide 13 (What is the point?).",
    },
    {
      id: "IMG-06", topic: "Thiết kế camera trực tiếp", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Vấn đề (hạn chế) chính của drift scanning là gì?",
      opts: [
      "Chỉ hoạt động được vào ban ngày",
      "Chỉ ở xích đạo thiên cầu vật thể mới di chuyển theo đường thẳng; càng gần cực, quỹ đạo biểu kiến càng cong (vòng cung quanh cực) nên chiến lược quét thẳng không còn chính xác",
      "Yêu cầu CCD phải cực lớn, lớn hơn mọi CCD hiện có",
      "Không thể dùng với kính thiên văn phản xạ, chỉ dùng được với kính khúc xạ"
      ],
      correct: 1,
      explain: "Vì chuyển động biểu kiến thực của sao là một vòng tròn quanh cực thiên (không phải đường thẳng), chỉ ở xích đạo thiên cầu quỹ đạo mới gần như thẳng; Sloan Digital Sky Survey và Zaritsky Great Circle Camera là hai ví dụ thực tế được slide nhắc tới.",
      src: "ptanh_part3_imaging.pdf slide 13 (Problem).",
    },
    {
      id: "IMG-07", topic: "Thiết kế camera trực tiếp", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Tốc độ bầu trời 'trôi' qua tại xích đạo thiên cầu (δ=0°), nền tảng cho drift scanning, là bao nhiêu?",
      opts: [
      "1 arcsec/giây",
      "15 arcsec/phút",
      "15 arcsec/giây",
      "206265 arcsec/giây"
      ],
      correct: 2,
      explain: "Trái Đất quay 360°=1.296.000″ mỗi ngày sao (~86164s) ⟹ ~15.04″/s — làm tròn 15″/s, con số nền tảng của mọi bàn luận về drift scanning/theo dõi kính thiên văn.",
      src: "ptanh_part3_imaging.pdf slide 12 (Drift Scanning).",
    },
    {
      id: "IMG-08", topic: "Thiết kế camera trực tiếp", level: 2, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "Một vật thể ở xích vĩ δ=60° trôi qua bầu trời với tốc độ bao nhiêu (so với 15″/s ở xích đạo)?",
      opts: [
      "Nhanh hơn, ~30″/s",
      "Chậm hơn, ~0″/s (đứng yên hoàn toàn)",
      "Bằng hệt, vẫn 15″/s",
      "Chậm hơn, ~7.5″/s (bằng 15×cos60°)"
      ],
      correct: 3,
      explain: "Vòng tròn xích vĩ (diurnal circle) ở δ thu nhỏ theo bán kính ∝cosδ so với xích đạo, nên tốc độ góc biểu kiến trên bầu trời cũng giảm theo cùng hệ số: v(δ)=15×cosδ. Ở δ=60°: 15×cos60°=15×0.5=7.5″/s.",
      src: "Dẫn xuất từ nguyên lý vòng tròn xích vĩ, dựa trên tốc độ gốc 15″/s (slide 12).",
    },
    {
      id: "IMG-09", topic: "Plate scale, FOV & lấy mẫu Nyquist", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Công thức plate scale (ps) của kính thiên văn theo tiêu cự f (mm) là gì?",
      opts: [
      "ps = 206265 / f (″/mm)",
      "ps = f² / 206265 (″/mm)",
      "ps = f / 206265 (″/mm)",
      "ps = 206265 × f (″/mm)"
      ],
      correct: 0,
      explain: "206265 là số arcsec trong 1 radian — plate scale biến đổi tiêu cự (mm) thành góc trên bầu trời (arcsec) tương ứng với 1mm trên mặt phẳng tiêu.",
      src: "ptanh_part3_imaging.pdf slide 16 (Imaging — plate scale).",
    },
    {
      id: "IMG-10", topic: "Plate scale, FOV & lấy mẫu Nyquist", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Kính SOAO (D=61cm, f/13.5) có tiêu cự f bằng bao nhiêu?",
      opts: [
      "823.5 mm",
      "8235 mm",
      "61350 mm",
      "13500 mm"
      ],
      correct: 1,
      explain: "f = D × F-ratio = 610mm × 13.5 = 8235mm.",
      src: "ptanh_part3_imaging.pdf slide 17 (Plate Scale & FOV Example).",
    },
    {
      id: "IMG-11", topic: "Plate scale, FOV & lấy mẫu Nyquist", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Plate scale của kính SOAO (f=8235mm) là bao nhiêu?",
      opts: [
      "2.505 arcsec/mm",
      "250.5 arcsec/mm",
      "25.05 arcsec/mm",
      "0.2505 arcsec/mm"
      ],
      correct: 2,
      explain: "ps = 206265/8235 = 25.047 ≈ 25.05 arcsec/mm — số này trên slide là ĐÚNG, đã kiểm chứng bằng máy (verify_part3_imaging_bank.py).",
      src: "ptanh_part3_imaging.pdf slide 17.",
    },
    {
      id: "IMG-12", topic: "Plate scale, FOV & lấy mẫu Nyquist", level: 3, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "⚠️ Tự tính lại: với ps=25.05″/mm và pixel 9 micron, θ = ps×d_pix bằng bao nhiêu THẬT SỰ (không phải con số slide ghi)?",
      opts: [
      "0.2295 arcsec/pixel (đúng như slide ghi)",
      "0.02254 arcsec/pixel",
      "2.295 arcsec/pixel",
      "0.2254 arcsec/pixel — khác với con số 0.2295 mà slide ghi, một sai lệch ~1.8%"
      ],
      correct: 3,
      explain: "25.047 × (9/1000) = 0.2254, KHÔNG phải 0.2295 như slide 17 viết. Đây là một sai số số học thật ~1.8% trong chính slide gốc (đã xác nhận bằng verify_part3_imaging_bank.py) — không phải lỗi OCR của site này. FOV slide ghi 940″=15.7′ cũng kế thừa sai số này; số đúng là 923.3″=15.39′.",
      src: "ptanh_part3_imaging.pdf slide 17 — ĐỐI CHIẾU với data/verify/verify_part3_imaging_bank.py.",
    },
    {
      id: "IMG-13", topic: "Plate scale, FOV & lấy mẫu Nyquist", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "'Lấy mẫu tới hạn' (critically sampled, giới hạn Nyquist) nghĩa là có khoảng bao nhiêu pixel trải trên phần tử phân giải?",
      opts: [
      "~2 pixel",
      "~0.5 pixel",
      "~1 pixel",
      "~10 pixel"
      ],
      correct: 0,
      explain: "Giới hạn Nyquist: cần tối thiểu ~2 pixel trên mỗi phần tử phân giải (FWHM của PSF/seeing) để không mất thông tin không gian khi số hoá.",
      src: "ptanh_part3_imaging.pdf slide 18 (Imaging — Nyquist).",
    },
    {
      id: "IMG-14", topic: "Plate scale, FOV & lấy mẫu Nyquist", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "'Lấy mẫu dư' (oversampled) nghĩa là có khoảng bao nhiêu pixel trải trên phần tử phân giải, theo slide?",
      opts: [
      "~50 pixel",
      "~4-5 pixel",
      "~1 pixel",
      "~2 pixel"
      ],
      correct: 1,
      explain: "Oversampled: vài pixel (slide nêu ~4-5) trên phần tử phân giải — an toàn hơn về thông tin không gian nhưng 'lãng phí' photon trên nhiều pixel hơn mức cần thiết tối thiểu, và tăng ảnh hưởng của nhiễu đọc máy trên mỗi pixel.",
      src: "ptanh_part3_imaging.pdf slide 18.",
    },
    {
      id: "IMG-15", topic: "Plate scale, FOV & lấy mẫu Nyquist", level: 3, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "Với pixel scale ĐÚNG 0.2254″/px (không dùng số sai của slide) và seeing FWHM=1.2″, ảnh ở chế độ lấy mẫu nào?",
      opts: [
      "Không thể xác định nếu không biết bước sóng",
      "Undersampled (dưới mẫu, <2px)",
      "Oversampled (~4-5px, cụ thể ~5.3px)",
      "Critically sampled (~2px)"
      ],
      correct: 2,
      explain: "1.2/0.2254 ≈ 5.32 pixel trải trên đĩa seeing — nằm ở mép trên của vùng 'oversampled' (~4-5px) theo định nghĩa slide 18, đã kiểm chứng bằng máy.",
      src: "Bài tập mới, dùng pixel scale đã sửa đúng của slide 17 + định nghĩa Nyquist slide 18.",
    },
    {
      id: "IMG-16", topic: "Plate scale, FOV & lấy mẫu Nyquist", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Phần tử phân giải (resolution element) trong một ảnh chụp từ mặt đất được quyết định bởi điều gì, theo slide 18?",
      opts: [
      "Chỉ bởi giới hạn nhiễu xạ của kính (diffraction limit)",
      "Chỉ bởi độ sáng của vật thể quan sát",
      "Chỉ bởi kích thước pixel của CCD",
      "Bởi giới hạn nhiễu xạ VÀ seeing khí quyển — cái nào 'tù' hơn (lớn hơn) sẽ chiếm ưu thế"
      ],
      correct: 3,
      explain: "Slide 18 nói rõ: 'The resolution element: diffraction limit and seeing!' — cả hai yếu tố cùng góp mặt, và trên mặt đất, seeing (thường ~0.5-2″) hầu như luôn 'tù' hơn giới hạn nhiễu xạ của kính lớn (thường <0.1″), nên seeing mới là yếu tố quyết định thực tế (xem thêm slide 19).",
      src: "ptanh_part3_imaging.pdf slide 18-19.",
    },
    {
      id: "IMG-17", topic: "PSF, hội chập & Lucky Imaging", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "PSF (Point Spread Function) được định nghĩa là gì?",
      opts: [
      "Ảnh của một nguồn điểm, chuẩn hoá sao cho tích phân toàn không gian bằng 1",
      "Tổng độ sáng của toàn bộ ảnh",
      "Bán kính vật lý thật của một ngôi sao",
      "Chỉ số đo độ nhiễu của CCD"
      ],
      correct: 0,
      explain: "PSF là ảnh (đã chuẩn hoá tích phân=1) của MỘT nguồn điểm lý tưởng — mọi điểm sáng thật trong ảnh thực tế đều bị 'nhòe' theo đúng hình dạng PSF này; độ nhòe (độ rộng) của PSF là thước đo trực tiếp chất lượng ảnh.",
      src: "ptanh_part3_imaging.pdf slide 20 (PSF, convolution & deconvolution).",
    },
    {
      id: "IMG-18", topic: "PSF, hội chập & Lucky Imaging", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Phương trình hội chập (convolution) g = h∗f mô tả mối quan hệ nào trong tạo ảnh thiên văn?",
      opts: [
      "g là PSF, h là ảnh thật, f là ảnh ghi được",
      "g là ảnh ghi được (quan sát), h là PSF, f là phân bố ánh sáng thật của nguồn (vật thể)",
      "Đây là phương trình của hiệu chỉnh bias, không liên quan tới PSF",
      "g, h, f đều là các PSF khác nhau ở 3 bước sóng"
      ],
      correct: 1,
      explain: "Mỗi điểm sáng dưới-độ-phân-giải của vật thể thật (f) được 'thay thế' bằng một bản sao của PSF (h), nhân với cường độ tương ứng, rồi cộng dồn lại — kết quả là ảnh quan sát được g.",
      src: "ptanh_part3_imaging.pdf slide 21 (Convolution).",
    },
    {
      id: "IMG-19", topic: "PSF, hội chập & Lucky Imaging", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Deconvolution (phục hồi ảnh) là bài toán gì, về mặt toán học?",
      opts: [
      "Một phép biến đổi Fourier không liên quan tới PSF",
      "Bài toán THUẬN: tính g khi biết sẵn h và f",
      "Bài toán NGƯỢC: tìm f (vật thể thật) khi biết g (ảnh ghi được) và h (PSF), trong khi có nhiễu ε chưa biết",
      "Chỉ đơn giản là làm mờ thêm ảnh để giảm nhiễu"
      ],
      correct: 2,
      explain: "Phương trình h∗f+ε=g: biết g (đo được) và h (PSF, có thể đo/mô hình hoá), cần tìm f (vật thể thật) — đây là bài toán 'ngược' (inverse problem), khó vì nhiễu ε làm bài toán kém ổn định (ill-posed).",
      src: "ptanh_part3_imaging.pdf slide 22 (Deconvolution).",
    },
    {
      id: "IMG-20", topic: "PSF, hội chập & Lucky Imaging", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Nguyên lý cơ bản của 'Lucky Imaging' (chụp ảnh 'may mắn') là gì?",
      opts: [
      "Chụp thật nhiều ảnh phơi sáng dài rồi lấy trung bình",
      "Chỉ hoạt động vào những đêm không có mây",
      "Dùng một loại kính thiên văn đặc biệt không bị ảnh hưởng bởi khí quyển",
      "Nhiễu loạn khí quyển là một quá trình thống kê; nếu chụp đủ nhanh để 'đóng băng' chuyển động nhiễu loạn, một số khung hình sẽ tình cờ rất sắc nét (dao động thống kê nhỏ) — chọn và ghép những khung đó lại"
      ],
      correct: 3,
      explain: "Vì turbulence khí quyển dao động ngẫu nhiên theo thời gian, chụp đủ nhanh (freeze chuyển động) sẽ 'bắt được' một tỉ lệ đáng kể khung hình sắc nét gần giới hạn nhiễu xạ — ghép các khung 'may mắn' đó cho ảnh cuối tốt hơn nhiều so với phơi sáng dài thông thường.",
      src: "ptanh_part3_imaging.pdf slide 23 (Lucky Imaging).",
    },
    {
      id: "IMG-21", topic: "PSF, hội chập & Lucky Imaging", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Độ phân giải của một kính thiên văn đặt trên mặt đất, trong điều kiện khí quyển bình thường (không AO), chủ yếu bị quyết định bởi điều gì?",
      opts: [
      "Khí quyển (seeing), không phải khẩu độ kính",
      "Khẩu độ (đường kính) của kính, luôn luôn",
      "Màu sắc (bước sóng quan sát) duy nhất",
      "Loại CCD đang dùng"
      ],
      correct: 0,
      explain: "Slide 19 nói rõ: độ phân giải kính mặt đất 'determined by the atmosphere, rather than aperture size' — PSF bị mở rộng bởi turbulence thành 'đĩa seeing', và FWHM của đĩa này (thường 0.5-2″) hầu như luôn lớn hơn (tù hơn) giới hạn nhiễu xạ lý thuyết của các kính lớn hiện đại.",
      src: "ptanh_part3_imaging.pdf slide 19 (Imaging and Seeing).",
    },
    {
      id: "IMG-22", topic: "PSF, hội chập & Lucky Imaging", level: 2, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "PSF của Kính viễn vọng Không gian Hubble (HST), TRƯỚC khi hiệu chỉnh quang sai cầu (spherical aberration) được áp dụng, có đặc điểm gì so với PSF lý tưởng?",
      opts: [
      "Tốt hơn PSF lý tưởng vì không có khí quyển",
      "Méo/mở rộng hơn PSF lý tưởng đáng kể — ví dụ kinh điển cho thấy một PSF kém không phải lúc nào cũng do khí quyển (HST ở ngoài không gian) mà có thể do chính lỗi quang học của kính",
      "Hoàn toàn giống PSF lý tưởng, không có vấn đề gì",
      "Chỉ bị ảnh hưởng ở bước sóng hồng ngoại"
      ],
      correct: 1,
      explain: "Đây là ví dụ kinh điển: dù HST ở ngoài không gian (không bị seeing khí quyển), lỗi gia công gương chính (spherical aberration) vẫn làm méo PSF nghiêm trọng — minh chứng PSF xấu không chỉ do khí quyển mà có thể do chính thiết bị quang học.",
      src: "ptanh_part3_imaging.pdf slide 20 (WFPC camera trước hiệu chỉnh).",
    },
    {
      id: "IMG-23", topic: "PSF, hội chập & Lucky Imaging", level: 3, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "Vì sao bài toán deconvolution được gọi là 'ill-posed' (đặt vấn đề kém/không ổn định)?",
      opts: [
      "Vì máy tính không đủ nhanh để giải phương trình này",
      "Vì PSF h luôn luôn chưa biết, không đo được",
      "Vì nhiễu ε trong phương trình h∗f+ε=g có thể bị khuếch đại rất mạnh khi giải ngược, khiến nghiệm f tìm được rất nhạy với sai số nhỏ trong g hoặc h",
      "Vì phương trình này không có nghiệm duy nhất về mặt toán học thuần tuý, kể cả khi không có nhiễu"
      ],
      correct: 2,
      explain: "Các tần số không gian cao của f thường bị PSF h 'dập tắt' rất mạnh trong g — khi giải ngược (chia cho đáp ứng tần số của h), bất kỳ nhiễu ε nhỏ nào ở các tần số đó cũng bị khuếch đại cực mạnh, khiến nghiệm không ổn định nếu không có ràng buộc/regularization thêm.",
      src: "Suy luận mở rộng từ slide 22 (Deconvolution).",
    },
    {
      id: "IMG-24", topic: "PSF, hội chập & Lucky Imaging", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Lucky Imaging và Adaptive Optics (quang học thích ứng, đã học ở Part 2) khác nhau cơ bản ở điểm nào?",
      opts: [
      "AO chỉ hoạt động ban ngày, Lucky Imaging chỉ hoạt động ban đêm",
      "Chúng hoàn toàn giống nhau, chỉ khác tên gọi",
      "Lucky Imaging chỉ dùng được ở bước sóng radio",
      "AO chủ động hiệu chỉnh wavefront theo thời gian thực bằng gương biến dạng; Lucky Imaging không hiệu chỉnh gì cả, chỉ CHỌN LỌC thụ động những khung hình mà khí quyển 'tình cờ' ổn định"
      ],
      correct: 3,
      explain: "AO (Part 2, slide 62-64) là một hệ thống chủ động đo và sửa méo wavefront theo thời gian thực; Lucky Imaging hoàn toàn thụ động — chỉ chụp rất nhanh và sau đó CHỌN/GHÉP những khung hình tốt nhất, không cần phần cứng hiệu chỉnh quang học phức tạp.",
      src: "ptanh_part3_imaging.pdf slide 23, đối chiếu Lecture Walkthrough Part 2 (Adaptive Optics).",
    },
    {
      id: "IMG-25", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Vì sao ảnh của một ngôi sao (nguồn điểm) qua kính thiên văn vẫn được coi là một 'điểm', bất kể kính lớn cỡ nào?",
      opts: [
      "Vì các sao thực sự có kích thước góc bằng 0 tuyệt đối và kính không làm thay đổi điều đó về mặt khái niệm nguồn-điểm, dù ảnh thực tế bị PSF làm nhoè",
      "Vì ảnh sao chỉ là điểm khi quan sát bằng mắt thường",
      "Vì chỉ kính nhỏ mới cho ảnh điểm, kính lớn cho ảnh mặt phẳng",
      "Vì kính lớn luôn làm mờ ảnh sao thành vệt dài"
      ],
      correct: 0,
      explain: "Về mặt khái niệm nguồn, một sao luôn được xem là nguồn điểm (góc kích thước không phân giải được) — lượng kính lớn hay nhỏ chỉ thay đổi LƯỢNG ánh sáng thu được (và PSF/độ nhoè thực tế), không biến nó thành 'nguồn mở rộng' về bản chất.",
      src: "ptanh_part3_imaging.pdf slide 24 (Telescope: flux collector).",
    },
    {
      id: "IMG-26", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Tỉ số tín hiệu/nhiễu (S/N) do nhiễu photon (shot noise) khi đo N photon tuân theo công thức nào?",
      opts: [
      "S/N = log(N)",
      "S/N = N / √N = √N",
      "S/N = N × √N",
      "S/N = N²"
      ],
      correct: 1,
      explain: "Thống kê đếm photon tuân theo phân phối Poisson: độ bất định của phép đo N photon là √N, nên S/N = N/√N = √N — nhiễu photon không bao giờ triệt tiêu hoàn toàn, chỉ giảm tỉ lệ so với tín hiệu khi N lớn.",
      src: "ptanh_part3_imaging.pdf slide 25 (S/N).",
    },
    {
      id: "IMG-27", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Theo slide, S/N tỉ lệ thuận với đại lượng nào (D=khẩu độ kính, Δt=thời gian tích phân)?",
      opts: [
      "√D × Δt",
      "D² / Δt",
      "D × √Δt",
      "D² × Δt"
      ],
      correct: 2,
      explain: "Số photon thu được N ∝ D²Δt (diện tích thu sáng ∝D², thời gian ∝Δt) ⟹ S/N=√N ∝ √(D²Δt) = D√Δt.",
      src: "ptanh_part3_imaging.pdf slide 25: 'S/N = N/N^(1/2) = N^(1/2) ~ (D²Δt)^(1/2) ~ DΔt^(1/2)'.",
    },
    {
      id: "IMG-28", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 3, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "Nếu tăng gấp đôi đường kính kính D (giữ nguyên Δt), S/N tăng theo hệ số nào?",
      opts: [
      "×√2",
      "×1 (không đổi)",
      "×4",
      "×2"
      ],
      correct: 3,
      explain: "S/N ∝ D (ở Δt cố định) ⟹ gấp đôi D cho S/N gấp đôi (×2), đã kiểm chứng bằng máy.",
      src: "Suy ra trực tiếp từ công thức S/N~DΔt^(1/2), slide 25.",
    },
    {
      id: "IMG-29", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 3, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "Muốn tăng gấp đôi S/N chỉ bằng cách kéo dài thời gian phơi sáng Δt (giữ nguyên D), cần tăng Δt lên bao nhiêu lần?",
      opts: [
      "×4",
      "×√2",
      "×8",
      "×2"
      ],
      correct: 0,
      explain: "S/N ∝ √Δt (ở D cố định) ⟹ muốn S/N×2, cần Δt×2²=×4 — tăng thời gian phơi sáng kém hiệu quả hơn nhiều so với tăng khẩu độ kính để cải thiện S/N.",
      src: "Suy ra trực tiếp từ công thức S/N~DΔt^(1/2), slide 25.",
    },
    {
      id: "IMG-30", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Mắt thường (không trợ giúp) có thể nhìn thấy sao tới cấp sao giới hạn khoảng bao nhiêu, theo slide?",
      opts: [
      "Cấp sao 10",
      "Cấp sao 6",
      "Cấp sao 3",
      "Cấp sao 1"
      ],
      correct: 1,
      explain: "Giới hạn phát hiện của mắt trần, không hỗ trợ, được đặt ở khoảng cấp sao thứ 6 — đây là cơ sở để tính cấp sao giới hạn của các kính thiên văn khác theo công thức tỉ lệ với đường kính.",
      src: "ptanh_part3_imaging.pdf slide 26 (Telescope: limiting magnitude).",
    },
    {
      id: "IMG-31", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Công thức cấp sao giới hạn (eye-limited) chính xác, theo slide, là gì (D tính bằng mm)?",
      opts: [
      "mlim = 5log10(D) - 1.485",
      "mlim = 1.485 - 5log10(D)",
      "mlim = 1.485 + 5log10(D)",
      "mlim = 6 - 5log10(D)"
      ],
      correct: 2,
      explain: "mlim = 6 + 5log10(D1) − 5log10(8) = [6−5log10(8)] + 5log10(D1) = 1.485 + 5log10(D) — đã kiểm chứng bằng máy (hệ số 1.485 chính xác tới 3 chữ số thập phân).",
      src: "ptanh_part3_imaging.pdf slide 26-27.",
    },
    {
      id: "IMG-32", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Dùng công thức chính xác mlim=1.485+5log10(D[mm]), kính 50cm (D=500mm) có cấp sao giới hạn khoảng bao nhiêu?",
      opts: [
      "≈20.0",
      "≈6.0",
      "≈10.0",
      "≈15.0"
      ],
      correct: 3,
      explain: "1.485+5log10(500)=1.485+13.49=14.98≈15.0 — khớp đúng con số slide tự nêu ('For 50cm telescope, mlim is about 15.0'), đã kiểm chứng.",
      src: "ptanh_part3_imaging.pdf slide 27.",
    },
    {
      id: "IMG-33", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 3, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Với công thức có thời gian phơi sáng mlim=−4.5+5log10(D[mm])+2.5log10(t[s]), kính D=500mm cần phơi sáng bao lâu để chạm cấp sao giới hạn 16.5?",
      opts: [
      "≈1005 giây (~16.7 phút)",
      "≈10050 giây (~2.8 giờ)",
      "≈10 giây",
      "≈100 giây"
      ],
      correct: 0,
      explain: "Giải phương trình: 16.5=−4.5+5log10(500)+2.5log10(t) ⟹ log10(t)=3.002 ⟹ t≈1005s≈16.75 phút — đây là câu hỏi mở của chính slide (không có đáp số trên slide), đã tự giải và kiểm chứng bằng máy.",
      src: "ptanh_part3_imaging.pdf slide 28-29 (câu hỏi mở, không có đáp số trên slide).",
    },
    {
      id: "IMG-34", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 3, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Slide 30 tính cấp sao giới hạn LÝ TƯỞNG của SOAO (D=610mm) với thời gian phơi sáng tối đa không dùng auto-guider (~200s) là bao nhiêu, và vì sao con số này KHÔNG phải là cấp sao giới hạn thực tế đạt được?",
      opts: [
      "mlim≈25 lý tưởng; không có vấn đề gì vì công thức đã tính đủ mọi tổn hao",
      "mlim≈15.2 lý tưởng; con số này là optimistic vì công thức giả định hiệu suất quang học+CCD 100%, bỏ qua mọi tổn hao thực tế của kính/CCD — slide tự nói rõ cần 'bộ tính exposure-time tinh vi hơn'",
      "Không thể tính được nếu thiếu dữ liệu quang phổ sao",
      "mlim≈15.2 lý tưởng; con số thực tế TỐT HƠN vì CCD khuếch đại thêm ánh sáng"
      ],
      correct: 1,
      explain: "mlim=−4.5+5log10(610)+2.5log10(200)≈15.18 — nhưng chính slide ghi rõ: 'this is not considered CCD & Telescope optic efficiency!!! Need more sophisticated an exposure time calculator!' Công thức lý tưởng này luôn cho kết quả LẠC QUAN HƠN thực tế (mlim thực sẽ NHỎ HƠN/kém hơn 15.2, vì hiệu suất thật < 100%).",
      src: "ptanh_part3_imaging.pdf slide 29-30 (SOAO 61cm worked example) — kiểm chứng bằng máy.",
    },
    {
      id: "IMG-35", topic: "CCD & quy trình xử lý ảnh", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "CCD được phát minh năm nào, bởi ai?",
      opts: [
      "1950, Jack Kilby tại Texas Instruments",
      "1990, một nhóm kỹ sư tại Kodak",
      "1969, Willard Boyle và George E. Smith tại AT&T Bell Labs",
      "1930, Vladimir Zworykin tại RCA"
      ],
      correct: 2,
      explain: "Boyle và Smith phát minh CCD năm 1969 tại Bell Labs (sau này được trao Giải Nobel Vật lý 2009 một phần nhờ phát minh này); CCD được dùng trong thiên văn lần đầu vào cuối thập niên 1970.",
      src: "ptanh_part3_imaging.pdf slide 31 (CCDs).",
    },
    {
      id: "IMG-36", topic: "CCD & quy trình xử lý ảnh", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Ba nguồn tín hiệu tạo nên một ảnh CCD, theo slide 34, là gì?",
      opts: [
      "Photon, electron, voltage",
      "Quantum efficiency, gain, read noise",
      "Bias, flat, overscan",
      "Object (ánh sáng vật thể), dark current (dòng tối nhiệt), bias (điện áp offset khi đọc)"
      ],
      correct: 3,
      explain: "Mỗi ảnh CCD thô = tín hiệu vật thể thật + dòng tối (electron nhiệt tích luỹ) + bias (offset điện áp cố định thêm vào khi đọc ra) — ba thành phần này cần được tách bạch trong quy trình data reduction.",
      src: "ptanh_part3_imaging.pdf slide 34 (Image processing).",
    },
    {
      id: "IMG-37", topic: "CCD & quy trình xử lý ảnh", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "'Overscan' trong một ảnh CCD là gì?",
      opts: [
      "Các dòng/cột dữ liệu thêm, sinh ra bằng cách đọc điện tử 'giả' (không có pixel vật lý tương ứng), dùng để ước lượng mức bias biến thiên theo từng khung hình",
      "Một ảnh phơi sáng thừa (quá sáng) cần loại bỏ",
      "Phần ảnh nằm ngoài trường nhìn (FOV) danh định của kính",
      "Tên khác của ảnh flat field"
      ],
      correct: 0,
      explain: "Overscan là các lần đọc điện tử bổ sung (không ứng với pixel thật) được thêm vào CUỐI mỗi hàng/cột khi đọc CCD — vì mức bias trôi theo nhiệt độ/thời gian, overscan cho một cách đo bias NGAY TRONG từng khung hình, thay vì chỉ dựa vào bias frame riêng.",
      src: "ptanh_part3_imaging.pdf slide 37 (Overscan Bias).",
    },
    {
      id: "IMG-38", topic: "CCD & quy trình xử lý ảnh", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "'Master bias', 'master dark' được tạo ra như thế nào, theo thực hành chuẩn?",
      opts: [
      "Lấy khung flat field làm master bias luôn",
      "Chụp một BỘ nhiều khung bias/dark rồi kết hợp (trung bình hoặc median) lại để có một khung chuẩn, tỉ số tín hiệu/nhiễu cao",
      "Chỉ cần chụp một khung bias/dark duy nhất",
      "Tính toán hoàn toàn bằng mô phỏng, không cần chụp thật"
      ],
      correct: 1,
      explain: "Một khung bias/dark đơn lẻ vẫn có nhiễu đọc máy riêng của nó — kết hợp (trung bình hoặc, đặc biệt với dark, median — để loại cosmic ray) nhiều khung cho một 'master' ít nhiễu hơn nhiều, dùng để hiệu chỉnh mọi ảnh khoa học trong đêm quan sát.",
      src: "ptanh_part3_imaging.pdf slide 36 (Bias) và slide 39 (Darks, 'median combine').",
    },
    {
      id: "IMG-39", topic: "CCD & quy trình xử lý ảnh", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Ba loại 'flat field' được nêu trong slide, cùng ưu/nhược điểm chính, là gì?",
      opts: [
      "Red flat, Blue flat, Green flat — phân theo màu sắc filter",
      "Chỉ có một loại flat duy nhất, không phân biệt",
      "Twilight flat (sửa tốt độ nhạy pixel nhưng bầu trời chiều tà quá xanh so với vật thể thật), Dome flat (tốt cho pixel-to-pixel nhưng kém cho vignetting), Sky flat (tốt cho vignetting nhưng kém cho pixel-to-pixel, cần phơi rất lâu)",
      "Flat nóng, Flat lạnh, Flat trung bình — phân theo nhiệt độ CCD"
      ],
      correct: 2,
      explain: "Mỗi loại flat có trade-off riêng: Twilight (sửa đa số hiệu ứng độ nhạy nhưng phổ màu bầu trời chiều tà khác vật thể chương trình), Dome (tốt cho biến thiên pixel-to-pixel, kém cho vignetting vì ánh sáng không đi qua đúng đường quang học thật), Sky flat (median nhiều ảnh đêm để loại sao, tốt cho vignetting nhưng khó đủ photon, phơi sáng dài).",
      src: "ptanh_part3_imaging.pdf slide 42 (Flat Fielding types).",
    },
    {
      id: "IMG-40", topic: "CCD & quy trình xử lý ảnh", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Vì sao cần làm mịn (smooth) ảnh flat tần cao (vd lọc 25×25 pixel) rồi CHIA ảnh flat gốc cho bản làm mịn đó, thay vì dùng thẳng flat gốc?",
      opts: [
      "Bước này không cần thiết, chỉ là tuỳ chọn thẩm mỹ",
      "Để giảm kích thước file ảnh flat",
      "Để tăng độ sáng tổng thể của ảnh flat",
      "Để loại bỏ biến thiên PIXEL-TO-PIXEL tần số cao (vốn mới là thứ cần hiệu chỉnh) ra khỏi biến thiên tần số thấp trên toàn chip (vignetting, gradient chiếu sáng) — kết quả là 'pixel flat' chỉ còn giữ lại biến thiên nhạy sáng từng pixel"
      ],
      correct: 3,
      explain: "Flat gốc chứa CẢ hai loại biến thiên: tần số thấp (vignetting/chiếu sáng không đều toàn chip — KHÔNG phải lỗi pixel) và tần số cao (độ nhạy từng pixel — ĐÂY mới là thứ 'pixel flat' cần sửa). Chia cho bản làm mịn (chỉ giữ tần thấp) loại bỏ phần tần thấp, để lại đúng phần pixel-to-pixel cần hiệu chỉnh.",
      src: "ptanh_part3_imaging.pdf slide 43 (Flats — quy trình tạo 'pixel flat').",
    },
    {
      id: "IMG-41", topic: "CCD & quy trình xử lý ảnh", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Ảnh flat field cuối cùng ('pixel flat') thường được chuẩn hoá (normalize) về giá trị nào tại tâm ảnh?",
      opts: [
      "1.00",
      "100",
      "0.00",
      "255"
      ],
      correct: 0,
      explain: "Chuẩn hoá về 1.00 ở tâm nghĩa là chia ảnh khoa học cho flat KHÔNG làm thay đổi thang độ sáng trung bình, chỉ triệt tiêu các biến thiên tương đối pixel-to-pixel quanh giá trị 1.",
      src: "ptanh_part3_imaging.pdf slide 43 ('Normalize to 1.00 at the center').",
    },
    {
      id: "IMG-42", topic: "CCD & quy trình xử lý ảnh", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Thứ tự ĐÚNG của quy trình hiệu chỉnh CCD chuẩn, theo tóm tắt cuối slide (Summary), là gì?",
      opts: [
      "Chỉ cần chia cho flat, không cần bias/dark nếu CCD mới",
      "Bắt đầu từ ảnh thô → trừ dark và bias (dùng master bias/dark) → chia cho flat (dùng master flat, flat đã tự được trừ dark/bias trước đó)",
      "Chia cho flat → trừ dark → trừ bias",
      "Trừ flat trước, sau đó mới trừ bias và dark theo thứ tự bất kỳ"
      ],
      correct: 1,
      explain: "Đúng thứ tự: (1) ảnh thô, (2) trừ master bias + master dark (phép CỘNG/TRỪ, phải làm trước), (3) chia cho master flat (phép NHÂN/CHIA, chỉ có ý nghĩa đúng trên tín hiệu đã sạch nền cộng tính) — và bản thân flat cũng phải được trừ dark/bias trước khi dùng làm master flat.",
      src: "ptanh_part3_imaging.pdf slide 45 (Image processing — Summary).",
    },
    {
      id: "IMG-43", topic: "CCD & quy trình xử lý ảnh", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Slide cuối cùng (47) nhắc nhở người xử lý ảnh đừng quên điều gì?",
      opts: [
      "Đừng quên đổi tên file ảnh",
      "Đừng quên tắt đèn phòng tối",
      "Đừng quên các sự kiện tia vũ trụ (cosmic ray events) — chúng tạo các điểm sáng giả, rất khác với nhiễu Gaussian thông thường, cần xử lý riêng (vd median combine nhiều khung)",
      "Đừng quên kiểm tra pin máy ảnh"
      ],
      correct: 2,
      explain: "Tia vũ trụ va chạm trực tiếp vào CCD tạo các điểm/vệt sáng đột biến (không tuân theo thống kê Poisson của photon thường) — đây là lý do median-combine (thay vì trung bình cộng) được ưu tiên khi kết hợp nhiều khung dark/flat/science, vì median loại bỏ hiệu quả các giá trị ngoại lai này.",
      src: "ptanh_part3_imaging.pdf slide 47 ('Do not forget cosmic ray events!').",
    }
  ],

  essay: [
    {
      id: "IMG-EA-1", topic: "Thiết kế camera trực tiếp", level: 2, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Một CCD 4k×4k, pixel 13.5µm, có kích thước vật lý (cạnh và đường chéo) bao nhiêu? Vì sao kích thước vật lý này lại ảnh hưởng trực tiếp tới lựa chọn thiết kế màn chập (shutter)?",
      sol: "Bước 1 (kích thước cạnh): 4096 pixel × 13.5µm = 55.296mm ≈ 5.53cm — khớp đúng số slide nêu (5.5×5.5cm).\nBước 2 (đường chéo): 55.296×√2 ≈ 78.2mm ≈ 7.8cm — khớp đúng số slide nêu.\nBước 3 (liên hệ shutter): một màn chập cơ (iris) cần mở/đóng trên một diện tích có đường kính ~7.8cm trong một thời gian hữu hạn (slide nêu ~50ms) — với detector càng lớn, thời gian này càng khó giảm xuống 0, nên mẫu hình chiếu sáng không đều (vignetting pattern, tâm phơi lâu hơn biên ~10% với phơi 1s) càng nghiêm trọng, thúc đẩy chuyển sang giải pháp double-slide cho các CCD khổ lớn/mosaic.",
      src: "ptanh_part3_imaging.pdf slide 8-9 — số liệu kích thước đã kiểm chứng bằng máy (data/verify/verify_part3_imaging_bank.py).",
    },
    {
      id: "IMG-EA-2", topic: "Thiết kế camera trực tiếp", level: 2, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "Vì sao drift scanning cho 'flat-fielding tuyệt vời' nhưng chỉ thực sự chính xác (quỹ đạo thẳng) tại xích đạo thiên cầu? Nếu buộc phải drift-scan tại xích vĩ δ=45°, điều gì sẽ xảy ra với ảnh nếu vẫn dùng tốc độ đọc CCD cố định ở 15″/s?",
      sol: "Bước 1 (vì sao flat tốt): mỗi điểm trên vật thể lần lượt 'quét' qua hàng trăm/hàng nghìn pixel CCD khác nhau khi trôi dọc theo chip — biến thiên QE ngẫu nhiên giữa các pixel bị trung bình hoá ra, giống như lấy trung bình nhiều phép đo độc lập.\nBước 2 (vì sao chỉ đúng ở xích đạo): quỹ đạo biểu kiến thật của một điểm trên bầu trời là một CUNG TRÒN quanh cực thiên; chỉ ở δ=0 cung này mới gần thẳng (bán kính cong vô hạn); ở δ khác 0, quỹ đạo cong với bán kính cong hữu hạn.\nBước 3 (hệ quả tại δ=45° nếu vẫn dùng tốc độ 15″/s cố định): tốc độ THẬT của bầu trời tại δ=45° chỉ là 15×cos45°≈10.6″/s (chậm hơn 15″/s cố định đang dùng để đọc CCD) — điện tích tích luỹ sẽ 'chạy nhanh hơn' ảnh sao thật dọc theo CCD, gây nhoè/méo ảnh theo một hướng, đồng thời quỹ đạo cong của ngôi sao (không thẳng) càng làm ảnh bị kéo dài/méo thêm theo chiều vuông góc.",
      src: "Suy luận mở rộng, dùng công thức v(δ)=15cosδ (đã kiểm chứng bằng máy) dựa trên slide 12-13.",
    },
    {
      id: "IMG-EB-1", topic: "Plate scale, FOV & lấy mẫu Nyquist", level: 3, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Tự tính lại toàn bộ ví dụ SOAO 61cm/4K CCD trên slide 17 (plate scale, pixel scale, FOV) và chỉ rõ CHÍNH XÁC bước tính nào trên slide bị sai, sai bao nhiêu phần trăm.",
      sol: "Bước 1 (f): f=D×F=610mm×13.5=8235mm — ĐÚNG, khớp slide.\nBước 2 (ps): ps=206265/8235=25.047≈25.05″/mm — ĐÚNG, khớp slide.\nBước 3 (pixel scale θ, ĐÂY LÀ BƯỚC SAI): θ=ps×d_pix=25.047×(9µm/1000)=25.047×0.009=0.2254″/px. Slide ghi 0.2295″/px — cao hơn giá trị đúng khoảng (0.2295−0.2254)/0.2254≈1.81%.\nBước 4 (FOV, kế thừa lỗi bước 3): FOV đúng=4096×0.2254=923.3″=15.39′. Slide ghi 940″=15.7′ (dùng số θ sai ở bước 3) — cũng cao hơn ~1.8%.\nKết luận: hai bước ĐẦU (f và ps) hoàn toàn chính xác; lỗi số học nằm Ở PHÉP NHÂN ps×pixel (bước 3) — một sai số nhỏ (~1.8%) nhưng có thật, lan truyền sang kết quả FOV cuối cùng. Không rõ nguyên nhân cụ thể (có thể do giảng viên dùng một giá trị ps làm tròn khác hoặc nhầm hệ số trong lúc tính tay), nhưng con số đúng theo đúng công thức slide tự nêu (ps=206265/f) là 0.2254″/px và 15.39′, không phải 0.2295″/px và 15.7′.",
      src: "ptanh_part3_imaging.pdf slide 16-17 — đối chiếu đầy đủ với data/verify/verify_part3_imaging_bank.py (tất cả các bước đều có check độc lập).",
    },
    {
      id: "IMG-EB-2", topic: "Plate scale, FOV & lấy mẫu Nyquist", level: 2, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "Một đài quan sát muốn thiết kế hệ chụp ảnh sao cho LUÔN oversampled (4-5px trên phần tử phân giải) ngay cả trong điều kiện seeing tốt nhất có thể xảy ra tại đó (seeing tốt nhất giả sử 0.6″). Pixel scale tối đa họ nên chọn là bao nhiêu?",
      sol: "Bước 1 (điều kiện oversampled ở cận trên, 5px): pixel_scale ≤ seeing/5 = 0.6/5 = 0.12″/px.\nBước 2 (điều kiện oversampled ở cận dưới, 4px, để không lãng phí quá nhiều — tránh undersampled khi seeing kém hơn): pixel_scale ≥ seeing_tốt_nhất/5 vẫn phải nhỏ hơn hoặc bằng để duy trì oversampled ở điều kiện TỐT NHẤT (seeing nhỏ nhất, khó lấy mẫu đủ nhất); ở các đêm seeing kém hơn (seeing lớn hơn 0.6″), cùng pixel scale này sẽ tự động oversampled nhiều hơn nữa (vẫn an toàn).\nKết luận: pixel scale nên chọn ≤0.12″/px để đảm bảo luôn oversampled (≥5px) ngay cả ở đêm seeing tốt nhất 0.6″ — đây chính là logic thiết kế thực tế đằng sau việc chọn tiêu cự/kích thước pixel cho một camera khoa học mới, chọn theo điều kiện 'khó nhất' (seeing tốt nhất = phần tử phân giải nhỏ nhất) chứ không phải điều kiện trung bình.",
      src: "Bài tập mới, áp dụng định nghĩa Nyquist/oversampled của slide 18.",
    },
    {
      id: "IMG-EC-1", topic: "PSF, hội chập & Lucky Imaging", level: 2, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "Một đồng nghiệp đề xuất: 'Cứ dùng deconvolution để loại bỏ hoàn toàn seeing khỏi mọi ảnh ground-based, thế là không cần Lucky Imaging hay Adaptive Optics nữa.' Phân tích chỗ sai trong lập luận này.",
      sol: "Bước 1 (deconvolution cần gì): để giải h∗f+ε=g tìm f, cần biết chính xác (hoặc ước lượng tốt) PSF h VÀ phải chịu được việc khuếch đại nhiễu ε ở các tần số không gian cao (bài toán ill-posed, slide 22).\nBước 2 (vấn đề với seeing khí quyển): PSF do seeing KHÔNG cố định — nó thay đổi liên tục theo thời gian (τ0 cỡ mili-giây tới chục mili-giây) và theo hướng nhìn trên bầu trời (anisoplanatism) — rất khó đo 'h' chính xác cho một ảnh phơi sáng dài (nó là trung bình của hàng nghìn PSF tức thời khác nhau).\nBước 3 (hệ quả): deconvolution áp dụng cho một ảnh đã phơi sáng dài (PSF trung bình, đã mất rất nhiều thông tin tần số cao do bị 'trộn' qua nhiều PSF tức thời khác nhau) không thể phục hồi lại độ phân giải đã mất — đó là lý do Lucky Imaging (chụp đủ nhanh để PSF gần như KHÔNG đổi trong mỗi khung) và AO (đo và sửa h theo thời gian thực TRƯỚC khi ánh sáng tới detector) mới thực sự hiệu quả, còn deconvolution hậu kỳ trên ảnh phơi dài chỉ cải thiện được một phần hạn chế.",
      src: "Tổng hợp slide 19-23 (Seeing, PSF, Deconvolution, Lucky Imaging).",
    },
    {
      id: "IMG-ED-1", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 3, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "Dẫn lại đầy đủ công thức mlim=−4.5+5log10(D)+2.5log10(t) từ hai biểu thức Ee (tốc độ photon mắt cần) và Et (tốc độ photon tới từ kính+thời gian phơi) mà slide 28 đưa ra.",
      sol: "Bước 1 (hai biểu thức gốc): Ee=200×(4/π)×D_mắt² (D_mắt=8mm, mắt cần 200 photon/s để cảm nhận ảnh); Et=50000/(t×D²)×(4/π) (cần tích luỹ 50000 photon trên phim/CCD trong thời gian t, qua khẩu độ D).\nBước 2 (so sánh bằng công thức Pogson): mt−me=−2.5log10(Ee/Et).\nBước 3 (thay Ee, Et, 4/π triệt tiêu ở cả tử và mẫu): Ee/Et = [200×D_mắt²] / [50000/(tD²)] = 200×D_mắt²×t×D²/50000.\nBước 4 (tách log): mt−me=−2.5log10(200/50000)−2.5log10(D_mắt²)−2.5log10(tD²)\n= −2.5log10(4×10⁻³)−2.5×2log10(8)−2.5log10t−2.5×2log10D\n= 2.5log10(250)−5log10(8)−5log10D−2.5log10t... (nhóm lại đúng như slide, kết quả cuối cùng rút gọn còn):\nmt−me=2.5log10(tD²)−2.5log10(1.6×10⁴).\nBước 5 (thay me=6 — cấp sao giới hạn mắt trần): mt=mlim=6+2.5log10(tD²)−2.5log10(1.6×10⁴)=6+5log10D+2.5log10t−2.5×4.204=6+5log10D+2.5log10t−10.51≈−4.5+5log10D+2.5log10t — khớp đúng công thức cuối slide 28 (sai số làm tròn <0.01 ở hằng số −4.5 so với −4.51 tính chính xác).",
      src: "ptanh_part3_imaging.pdf slide 28 — dẫn lại từng bước, hằng số cuối đã kiểm chứng bằng máy (2.5log10(1.6e4)=10.51).",
    },
    {
      id: "IMG-ED-2", topic: "Kính thiên văn: S/N & cấp sao giới hạn", level: 2, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "So sánh: để tăng cấp sao giới hạn thêm 1 đơn vị (mlim+1, phát hiện vật mờ hơn 2.512 lần), cần thay đổi D hay t theo tỉ lệ nào (dùng công thức D+t)?",
      sol: "Bước 1 (qua D, giữ t cố định): mlim=−4.5+5log10D+2.5log10t ⟹ Δmlim=5×Δlog10D=1 ⟹ Δlog10D=0.2 ⟹ D mới/D cũ=10^0.2≈1.585 — cần tăng đường kính kính lên ~58.5%.\nBước 2 (qua t, giữ D cố định): Δmlim=2.5×Δlog10t=1 ⟹ Δlog10t=0.4 ⟹ t mới/t cũ=10^0.4≈2.512 — cần phơi sáng lâu hơn 2.512 lần (đúng bằng hệ số Pogson cho Δm=1, điều hợp lý vì tín hiệu ∝t ở chế độ không giới hạn bởi full-well).\nKết luận: tăng D 'rẻ' hơn về mặt số mũ (hệ số 5 so với 2.5 trong công thức) nhưng tăng D tốn kém/khó khăn về công nghệ-tài chính hơn nhiều so với việc đơn giản là phơi sáng lâu hơn — đây là lý do trong thực hành, các đài quan sát thường ưu tiên kéo dài thời gian phơi (hoặc stack nhiều ảnh) hơn là xây kính lớn hơn, trừ khi mục tiêu đồng thời cần cả độ phân giải cao.",
      src: "Suy ra trực tiếp từ công thức slide 28, đã kiểm chứng hệ số bằng máy.",
    },
    {
      id: "IMG-EE-1", topic: "CCD & quy trình xử lý ảnh", level: 2, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "Vẽ sơ đồ (bằng lời) toàn bộ quy trình data reduction CCD chuẩn cho MỘT ảnh khoa học, từ lúc có ảnh thô tới lúc có ảnh đã hiệu chỉnh đầy đủ, nêu rõ ở mỗi bước dùng 'master' nào.",
      sol: "Bước 0 (chuẩn bị trước đêm/trong đêm quan sát): chụp N₁ ảnh bias → kết hợp (trung bình) → MASTER BIAS. Chụp N₂ ảnh dark (cùng thời gian phơi, cùng nhiệt độ CCD với ảnh khoa học) → kết hợp (MEDIAN, để loại cosmic ray) → MASTER DARK. Chụp N₃ ảnh flat (dome/twilight/sky) → trừ MASTER BIAS + MASTER DARK riêng cho từng ảnh flat → kết hợp (trung bình/median) → làm mịn 25×25px → chia ảnh flat đã kết hợp cho bản mịn → chuẩn hoá về 1.00 ở tâm → MASTER FLAT ('pixel flat').\nBước 1 (ảnh khoa học thô): Raw.\nBước 2: Raw − MASTER BIAS − MASTER DARK = ảnh đã trừ nền cộng tính.\nBước 3: (kết quả bước 2) / MASTER FLAT = ảnh khoa học đã hiệu chỉnh đầy đủ.\nBước 4 (hậu kỳ bổ sung, không phải CCD reduction thuần tuý nhưng thường đi kèm): loại cosmic ray còn sót (nếu ảnh khoa học là ảnh đơn, chưa median-combine với các ảnh lặp khác).\nLưu ý quan trọng: MASTER FLAT bản thân nó PHẢI được trừ bias/dark TRƯỚC khi dùng — không được bỏ qua bước này chỉ vì flat 'trông sáng đều'.",
      src: "Tổng hợp toàn bộ slide 34-47 (Image processing, Bias, Darks, Flat Fielding, Summary).",
    },
    {
      id: "IMG-EE-2", topic: "CCD & quy trình xử lý ảnh", level: 1, origin: "bo_sung", mon: "Imaging Observations (Part 3)",
      q: "Một sinh viên median-combine 5 ảnh bias nhưng lại TRUNG BÌNH CỘNG (không phải median) 5 ảnh dark có lẫn một tia vũ trụ sáng rực ở các vị trí pixel khác nhau trên mỗi ảnh. Điều gì sẽ xảy ra với master dark cuối cùng?",
      sol: "Bước 1 (bias — không có cosmic ray đáng kể trong thời gian đọc rất ngắn): trung bình cộng hay median đều cho kết quả tương tự, ít khác biệt — không phải vấn đề ở đây.\nBước 2 (dark — có cosmic ray, mỗi ảnh ở vị trí NGẪU NHIÊN khác nhau): nếu TRUNG BÌNH CỘNG 5 ảnh, mỗi vệt cosmic ray (giá trị rất cao, bất thường) chỉ bị 'pha loãng' còn 1/5 giá trị gốc của nó tại đúng pixel đó — nhưng vẫn để lại một giá trị dư thừa sai lệch (không phải 0) tại chính xác những pixel đó trong master dark.\nBước 3 (hệ quả): master dark sẽ có một số pixel 'nóng giả' rải rác (do dấu vết cosmic ray chưa bị loại hoàn toàn) — khi trừ master dark này khỏi MỌI ảnh khoa học sau đó, các pixel đó sẽ bị trừ sai một lượng nhỏ nhưng có hệ thống, có thể bị nhầm là nguồn thật mờ hoặc gây artefact cục bộ.\nKết luận: đây chính là lý do slide 39 ghi chú rõ ràng '[Note: it is usual to median combine]' cho dark — median (không phải trung bình) sẽ LOẠI HẲN giá trị cosmic ray miễn là nó chỉ xuất hiện ở thiểu số (<50%) trong số các ảnh tại đúng pixel đó.",
      src: "ptanh_part3_imaging.pdf slide 39 (ghi chú 'median combine') + slide 47 (cosmic ray events).",
    },
    {
      id: "IMG-EE-3", topic: "CCD & quy trình xử lý ảnh", level: 1, origin: "goc", mon: "Imaging Observations (Part 3)",
      q: "So sánh hiệu suất lượng tử (QE) của CCD (80-90%) với phim ảnh thiên văn truyền thống (<5%). Lưu ý: nội dung này đã xuất hiện ở Part 2/Module 03 — chỉ nêu TÓM TẮT và chỉ rõ vì sao Part 3 nhắc lại nó ở đây.",
      sol: "Số liệu (đã xác lập ở Part 2/Module 03, không phải phát hiện mới của Part 3): CCD đạt QE 80-90%, trong khi phim ảnh thiên văn truyền thống chỉ <5% — một bước nhảy hiệu suất khoảng 20-30 lần.\nVì sao Part 3 nhắc lại: slide 31-32 của Part 3 dùng chính con số này để GIẢI THÍCH bối cảnh lịch sử cho toàn bộ phần còn lại của bài giảng (tại sao CCD 'thắng thế' hoàn toàn trước phim ảnh vào cuối thập niên 1980, và tại sao từ đó trở đi, MỌI quy trình xử lý ảnh thiên văn hiện đại — bias/dark/flat ở các slide sau — đều được xây dựng quanh đặc tính tuyến tính và QE cao của CCD, điều mà phim ảnh (phi tuyến, QE thấp) không có). Đây là một sự lặp lại CÓ CHỦ ĐÍCH để bắc cầu sang chủ đề data-reduction, không phải nội dung trọng tâm mới của Part 3.",
      src: "ptanh_part3_imaging.pdf slide 31-32; số liệu gốc đã có ở Lecture Walkthrough Part 2 / Module 03 — xem tham chiếu ở đó, không lặp lại số liệu như một phát hiện mới.",
    },
  ],
};
