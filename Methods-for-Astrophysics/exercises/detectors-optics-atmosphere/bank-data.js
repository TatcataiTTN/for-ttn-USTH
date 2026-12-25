// Classic Exercise Bank — Detectors, Optics, Atmosphere & Photometry
// Sourced from Kitchin "Astrophysical Techniques" (5th ed.) and Bradt "Astronomy
// Methods", plus new theory questions covering formulas already on this site
// (Modules 01/02/03/05) and the EM wavelength/frequency windows topic (Part 1
// Lecture Walkthrough). Every numeric answer computed and cross-checked with
// data/verify/verify_detectors_optics_bank.py (python3 -I), not typed by hand.
// origin: "goc" = real textbook exercise (cited with book, exercise/problem
// number, and page from the project's own OCR text); "bo_sung" = new question
// written for this bank, grounded in formulas/facts already established on
// this site (never fabricated).
const BANK_KEY = "detectors-optics-atmosphere";

const BANK_DATA = {
  mcq: [
    {
      id: "DOA-01", topic: "Cửa sổ khí quyển & bước sóng", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Khí quyển Trái Đất gần như trong suốt với sóng vô tuyến trong khoảng tần số nào?",
      opts: [
      "Khoảng 5 Hz đến 300 MHz",
      "Khoảng 5 MHz đến 300 GHz",
      "Khoảng 5 GHz đến 300 THz",
      "Toàn bộ dải tần số vô tuyến, không giới hạn"
      ],
      correct: 1,
      explain: "Giới hạn dưới (~5 MHz) do tầng điện ly phản xạ ngược sóng dài hơn; giới hạn trên (~300 GHz) do hơi nước khí quyển hấp thụ mạnh dần. Đây là 'cửa sổ vô tuyến', một trong hai cửa sổ lớn nhất cho quan sát mặt đất (slide 10, 12 Part 1).",
      src: "ptanh_part1_introduction.pdf slide 12 (Cửa sổ vô tuyến).",
    },
    {
      id: "DOA-02", topic: "Cửa sổ khí quyển & bước sóng", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Cửa sổ quang học (ánh sáng khả kiến + lân cận) cho quan sát mặt đất trải trên khoảng bước sóng nào?",
      opts: [
      "≈10–400 nm (tử ngoại)",
      "≈1–100 μm (hồng ngoại)",
      "≈300–1100 nm (gần tử ngoại tới gần hồng ngoại)",
      "≈1 mm – 10 m (vô tuyến)"
      ],
      correct: 2,
      explain: "Khoảng 300-1100nm trùng khớp (không ngẫu nhiên) với dải nhạy của chính mắt người — đây là lý do lịch sử thiên văn quang học phát triển trước các ngành khác.",
      src: "ptanh_part1_introduction.pdf slide 23 (Cửa sổ quang học).",
    },
    {
      id: "DOA-03", topic: "Cửa sổ khí quyển & bước sóng", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Vì sao kính thiên văn tia X hầu như LUÔN phải đặt trên vệ tinh, không thể đặt ở mặt đất dù là núi cao?",
      opts: [
      "Vì tia X bị các nguyên tử trong khí quyển hấp thụ gần như hoàn toàn, ngay cả ở độ cao núi cao nhất",
      "Vì tia X di chuyển quá nhanh để kính mặt đất bắt kịp",
      "Vì tia X chỉ phát ra vào ban đêm",
      "Vì kính thiên văn tia X quá nặng để đặt trên núi"
      ],
      correct: 0,
      explain: "Khác với hấp thụ phân tử chọn lọc (như ozone với UV), hấp thụ photon tia X bởi khí quyển gần như không chọn lọc và cực mạnh — gần như không có tia X đến được mặt đất ở bất kỳ độ cao thực tế nào.",
      src: "ptanh_part1_introduction.pdf slide 'X-ray' (~slide 30-31).",
    },
    {
      id: "DOA-04", topic: "Cửa sổ khí quyển & bước sóng", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Tầng khí quyển nào chịu trách nhiệm chính trong việc hấp thụ tia tử ngoại (UV), buộc các quan sát UV phải thực hiện từ vệ tinh hoặc độ cao rất lớn?",
      opts: [
      "Tầng đối lưu (troposphere) ở độ cao 0-10 km",
      "Tầng điện ly ở độ cao >80 km",
      "Không tầng nào hấp thụ UV đáng kể",
      "Tầng ozone ở độ cao 20-30 km"
      ],
      correct: 3,
      explain: "Ozone hấp thụ UV rất hiệu quả ở độ cao 20-30km — đây cũng chính là lớp ozone bảo vệ sự sống trên Trái Đất khỏi UV có hại.",
      src: "ptanh_part1_introduction.pdf slide 'Ultraviolet' (~slide 29).",
    },
    {
      id: "DOA-05", topic: "Cửa sổ khí quyển & bước sóng", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Vì sao tia gamma năng lượng rất cao (trên khoảng 50 GeV) lại CÓ THỂ quan sát được từ mặt đất, dù khí quyển hấp thụ gần hết tia gamma năng lượng thấp hơn?",
      opts: [
      "Vì tia gamma năng lượng cao xuyên qua khí quyển dễ dàng hơn tia gamma năng lượng thấp",
      "Vì ở năng lượng rất cao, khí quyển tạo ra các 'trận mưa' hạt thứ cấp (secondary particle showers) mà kính thiên văn Cherenkov trên mặt đất có thể phát hiện gián tiếp",
      "Vì tia gamma năng lượng cao chỉ xuất hiện vào ban đêm khi khí quyển mỏng hơn",
      "Vì các vệ tinh không thể phát hiện tia gamma năng lượng cao"
      ],
      correct: 1,
      explain: "Đây là nguyên lý của kính thiên văn Cherenkov khí quyển (Atmospheric Cherenkov Telescopes) — khí quyển, dù 'chặn' tia gamma trực tiếp, lại trở thành một phần của detector gián tiếp ở chế độ năng lượng cao này.",
      src: "ptanh_part1_introduction.pdf slide 'Gamma-ray' (~slide 34-35).",
    },
    {
      id: "DOA-06", topic: "Cửa sổ khí quyển & bước sóng", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Giới hạn TẦN SỐ THẤP (~5 MHz) của cửa sổ vô tuyến do đâu?",
      opts: [
      "Hơi nước trong khí quyển hấp thụ mạnh sóng tần số thấp",
      "Bụi liên hành tinh chặn sóng tần số thấp",
      "Tầng điện ly (ionosphere) phản xạ ngược sóng có tần số thấp hơn ngưỡng này",
      "Từ trường Trái Đất bẻ cong sóng tần số thấp ra khỏi mặt đất"
      ],
      correct: 2,
      explain: "Tầng điện ly hoạt động như một tấm gương phản xạ với sóng vô tuyến tần số dưới ngưỡng plasma của nó (~5-10 MHz tuỳ điều kiện) — đây cũng là nguyên lý giúp sóng radio AM truyền đi xa trên mặt đất.",
      src: "ptanh_part1_introduction.pdf slide 12.",
    },
    {
      id: "DOA-07", topic: "Cửa sổ khí quyển & bước sóng", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Giới hạn TẦN SỐ CAO (~300 GHz) của cửa sổ vô tuyến/vi sóng chủ yếu do đâu?",
      opts: [
      "Hơi nước và các phân tử khí trong khí quyển hấp thụ ngày càng mạnh khi tần số tăng",
      "Tầng điện ly phản xạ ngược sóng tần số cao",
      "Mật độ electron tự do trong vũ trụ chặn sóng",
      "Từ trường liên hành tinh chặn sóng tần số cao"
      ],
      correct: 0,
      explain: "Đây là lý do các đài quan sát sub-mm (như ALMA) phải đặt ở nơi cực kỳ khô và cao (Atacama, Chile, ~5000m) để giảm thiểu hấp thụ hơi nước.",
      src: "ptanh_part1_introduction.pdf slide 12-13.",
    },
    {
      id: "DOA-08", topic: "Cửa sổ khí quyển & bước sóng", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Tần số 300 GHz (giới hạn trên cửa sổ vô tuyến) tương ứng với bước sóng xấp xỉ bao nhiêu? (dùng λ=c/f)",
      opts: [
      "1 cm",
      "1 m",
      "1 μm",
      "1 mm"
      ],
      correct: 3,
      explain: "λ = c/f = 3×10⁸/3×10¹¹ = 10⁻³ m = 1mm. Đây là ranh giới giữa 'vi sóng' và 'hồng ngoại xa' theo quy ước.",
      src: "Tính trực tiếp; kiểm chứng bằng verify_detectors_optics_bank.py.",
    },
    {
      id: "DOA-09", topic: "Cửa sổ khí quyển & bước sóng", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Tần số 5 MHz (giới hạn dưới cửa sổ vô tuyến) tương ứng với bước sóng xấp xỉ bao nhiêu?",
      opts: [
      "6 m",
      "60 m",
      "600 m",
      "6 km"
      ],
      correct: 1,
      explain: "λ=c/f=3×10⁸/5×10⁶=60m — đây là lý do các ăng-ten radio thiên văn tần số thấp (như LOFAR) cần kích thước vật lý rất lớn (hàng chục đến hàng trăm mét) để thu được bước sóng cỡ này.",
      src: "Tính trực tiếp; kiểm chứng bằng verify_detectors_optics_bank.py.",
    },
    {
      id: "DOA-10", topic: "Quang học & độ phân giải", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Theo tiêu chuẩn Rayleigh θ≈1.22λ/D, nếu giữ nguyên bước sóng λ và tăng gấp đôi đường kính khẩu độ D, độ phân giải góc θ (tính bằng arcsec) sẽ:",
      opts: [
      "Tăng gấp đôi (ảnh mờ hơn)",
      "Không đổi",
      "Giảm còn một nửa (ảnh sắc nét hơn)",
      "Giảm còn một phần tư"
      ],
      correct: 2,
      explain: "θ tỉ lệ nghịch với D — kính lớn hơn cho góc phân giải nhỏ hơn, nghĩa là phân biệt được các chi tiết gần nhau hơn (sắc nét hơn). Xác nhận bằng số: D=1m→θ=0.138″; D=2m→θ=0.069″ (giảm đúng một nửa).",
      src: "Module 02 (Rayleigh); kiểm chứng verify_detectors_optics_bank.py.",
    },
    {
      id: "DOA-11", topic: "Quang học & độ phân giải", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Nếu kéo dài tiêu cự F của kính thiên văn (giữ nguyên D), thì plate scale S=206265/F (arcsec/mm) sẽ:",
      opts: [
      "Giảm (mỗi mm trên ảnh ứng với góc trời nhỏ hơn — ảnh 'phóng to' hơn)",
      "Tăng (mỗi mm ứng với góc trời lớn hơn)",
      "Không đổi vì plate scale không phụ thuộc F",
      "Tăng gấp đôi nếu F tăng gấp đôi"
      ],
      correct: 0,
      explain: "S tỉ lệ nghịch với F — tiêu cự dài hơn 'trải' cùng một vùng trời lên diện tích cảm biến lớn hơn (phóng đại hơn), nên mỗi mm vật lý ứng với góc trời nhỏ hơn.",
      src: "Module 02 (Plate scale).",
    },
    {
      id: "DOA-12", topic: "Quang học & độ phân giải", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Tỉ số tiêu cự (f-ratio) của một kính thiên văn được định nghĩa là:",
      opts: [
      "D/F (đường kính chia tiêu cự)",
      "F×D (tiêu cự nhân đường kính)",
      "F²/D",
      "F/D (tiêu cự chia đường kính khẩu độ)"
      ],
      correct: 3,
      explain: "f-ratio=F/D, giống hệt khái niệm 'f-number' trong nhiếp ảnh — f-ratio nhỏ nghĩa là ảnh 'sáng' hơn trên mỗi đơn vị diện tích cảm biến (trường nhìn rộng), còn f-ratio lớn cho ảnh phóng đại nhiều hơn nhưng tối hơn.",
      src: "Module 02 (f-ratio).",
    },
    {
      id: "DOA-13", topic: "Quang học & độ phân giải", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Một kính D=8m so với kính D=4m (cùng hiệu suất quang học), thu được công suất ánh sáng gấp bao nhiêu lần?",
      opts: [
      "2 lần",
      "4 lần",
      "8 lần",
      "16 lần"
      ],
      correct: 1,
      explain: "Công suất gom ánh sáng ∝ D² (diện tích khẩu độ) → (8/4)²=4 lần. Đây chính là lý do các kính khổng lồ (GMT, ELT) được xây — không phải (chỉ) vì độ phân giải, mà vì khả năng thu ánh sáng cho vật thể mờ.",
      src: "Module 02 (công suất gom ánh sáng); kiểm chứng verify_detectors_optics_bank.py.",
    },
    {
      id: "DOA-14", topic: "Quang học & độ phân giải", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Với cùng một đường kính D, ánh sáng bước sóng ngắn hơn (vd tia X so với ánh sáng quang học) sẽ cho giới hạn nhiễu xạ θ=1.22λ/D:",
      opts: [
      "Lớn hơn (phân giải lý thuyết kém hơn)",
      "Không đổi, θ không phụ thuộc λ",
      "Nhỏ hơn (phân giải lý thuyết tốt hơn)",
      "Chỉ phụ thuộc D, không phụ thuộc λ"
      ],
      correct: 2,
      explain: "θ tỉ lệ thuận với λ — bước sóng ngắn hơn cho θ nhỏ hơn (sắc nét hơn) về mặt lý thuyết. Tuy nhiên trong thực tế, chế tạo gương/thấu kính chính xác đủ cho tia X khó hơn nhiều, nên kính tia X thường nhỏ và dùng kỹ thuật tụ quang khác (grazing incidence) thay vì gương thông thường.",
      src: "Hệ quả trực tiếp công thức Rayleigh; liên hệ Bradt Problem 5.42c.",
    },
    {
      id: "DOA-15", topic: "Quang học & độ phân giải", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Trong thực tế, độ phân giải của hầu hết kính thiên văn quang học lớn đặt trên mặt đất (không dùng AO) bị giới hạn chủ yếu bởi:",
      opts: [
      "Seeing khí quyển (~0.4-1″), không phải giới hạn nhiễu xạ lý thuyết của kính",
      "Giới hạn nhiễu xạ 1.22λ/D của chính kính đó",
      "Độ nhạy của đầu dò CCD",
      "Màu sắc của ánh sáng quan sát"
      ],
      correct: 0,
      explain: "Với D lớn (vd 8-10m), giới hạn nhiễu xạ lý thuyết (cỡ 0.01-0.05″) nhỏ hơn nhiều so với seeing khí quyển điển hình (0.4-1″) — nên ảnh thực tế bị 'seeing-limited', không phải 'diffraction-limited', trừ khi dùng AO.",
      src: "Module 01 (Seeing) + Module 02 (Rayleigh); liên hệ Bradt Problem 5.41.",
    },
    {
      id: "DOA-16", topic: "Quang học & độ phân giải", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Theo Bradt Problem 5.42, nếu hai kính vô tuyến cùng bước sóng được đặt cách xa nhau một 'baseline' B thay vì dùng một đĩa đơn, độ phân giải góc (θ=1.22λ/B) sẽ:",
      opts: [
      "Không đổi so với dùng một đĩa đơn cùng đường kính B",
      "Luôn kém hơn dùng một đĩa đơn liền khối",
      "Chỉ phụ thuộc vào B nếu bước sóng λ cũng thay đổi theo",
      "Tốt hơn (θ nhỏ hơn) khi B càng lớn — đây là nguyên lý VLBI"
      ],
      correct: 3,
      explain: "VLBI (Very Long Baseline Interferometry) dùng chính nguyên lý này: hai đĩa Arecibo cách nhau 10km cho θ≈0.5″, nhưng cách nhau 7500km (khác lục địa) cho θ≈0.0007″ — tốt hơn ~700 lần so với một đĩa Arecibo đơn (300m, θ≈17″).",
      src: "Bradt, Astronomy Methods, Problem 5.42 (câu gốc, xem bài tự luận liên quan).",
    },
    {
      id: "DOA-17", topic: "Quang học & độ phân giải", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Tỉ số Strehl S=I_thực tế/I_lý thuyết đo lường điều gì?",
      opts: [
      "Tỉ lệ ánh sáng bị mất do hấp thụ khí quyển",
      "Mức độ ảnh thực tế (có nhiễu loạn/quang sai) đạt gần tới giới hạn nhiễu xạ lý thuyết hoàn hảo đến đâu",
      "Tỉ lệ phóng đại của kính thiên văn",
      "Tỉ số tín hiệu trên nhiễu (S/N) của phép đo trắc quang"
      ],
      correct: 1,
      explain: "Strehl=1 nghĩa là ảnh đạt đúng giới hạn nhiễu xạ lý thuyết (hoàn hảo); Strehl càng nhỏ hơn 1 nghĩa là quang sai/nhiễu loạn khí quyển làm giảm chất lượng ảnh càng nhiều. Đây là thước đo hiệu quả của hệ AO.",
      src: "Module 02 (Tỉ số Strehl).",
    },
    {
      id: "DOA-18", topic: "Quang học & độ phân giải", level: 3, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Theo Bradt Problem 5.41, đường kính khẩu độ ~0.40m thường được nhắc tới là 'tốt nhất có thể' cho một kính thiên văn truyền thống (không AO) vì lý do gì?",
      opts: [
      "Vì không thể chế tạo gương lớn hơn 0.40m về mặt kỹ thuật",
      "Vì luật quốc tế giới hạn kích thước kính thiên văn nghiệp dư",
      "Đó là đường kính mà giới hạn nhiễu xạ đã nhỏ hơn seeing khí quyển điển hình, nên tăng D thêm không cải thiện độ phân giải thực tế nữa (dù vẫn cải thiện khả năng thu ánh sáng)",
      "Vì khẩu độ 0.40m luôn cho ảnh sắc nét tuyệt đối, không cần cải thiện gì thêm"
      ],
      correct: 2,
      explain: "Đây chính là điểm mấu chốt của bài: một khi giới hạn nhiễu xạ (giảm theo D) đã nhỏ hơn giới hạn seeing (cố định, không phụ thuộc D), tăng D thêm không giúp ảnh sắc nét hơn nữa — nhưng vẫn giúp thu được nhiều ánh sáng hơn (∝D²), nên kính lớn hơn vẫn rất đáng xây cho các mục tiêu mờ.",
      src: "Bradt, Astronomy Methods, Problem 5.41 (câu gốc, xem bài tự luận liên quan).",
    },
    {
      id: "DOA-19", topic: "Đầu dò & CCD", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Silicon có band gap Eg=1.11 eV. Dùng công thức λ_max(μm)=1.24/Eg(eV), bước sóng tối đa mà một CCD silicon có thể phát hiện được xấp xỉ:",
      opts: [
      "1.12 μm (gần hồng ngoại)",
      "0.55 μm (ánh sáng xanh lục)",
      "2.24 μm (hồng ngoại trung)",
      "11.2 μm (hồng ngoại xa)"
      ],
      correct: 0,
      explain: "λ_max=1.24/1.11≈1.12μm — đây là lý do CCD silicon tiêu chuẩn 'mù' với ánh sáng hồng ngoại xa hơn ~1.1μm, buộc phải dùng vật liệu band-gap nhỏ hơn (vd InSb, HgCdTe) cho quan sát hồng ngoại sâu hơn.",
      src: "Module 03 (band gap); đã kiểm chứng trong verify_part2_and_classic_formulas.py.",
    },
    {
      id: "DOA-20", topic: "Đầu dò & CCD", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Gain của một CCD (đơn vị e⁻/ADU) cho biết điều gì?",
      opts: [
      "Số photon tới tương ứng với mỗi electron sinh ra",
      "Hiệu suất lượng tử (quantum efficiency) của CCD",
      "Nhiệt độ hoạt động tối ưu của CCD",
      "Số electron thực tương ứng với mỗi đơn vị ADU khi đọc ra"
      ],
      correct: 3,
      explain: "Gain chuyển đổi đơn vị đọc ra thô (ADU, digital) sang số electron vật lý thật — cần thiết để tính đúng nhiễu shot-noise (vốn tuân theo thống kê Poisson trên số ELECTRON, không phải số ADU).",
      src: "Module 03 (Noise); công thức gain=e⁻/ADU.",
    },
    {
      id: "DOA-21", topic: "Đầu dò & CCD", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Một ảnh zero (bias) đơn có readout noise 3.6 electron. Sau khi co-add (lấy trung bình) 25 ảnh như vậy, nhiễu còn lại xấp xỉ bao nhiêu?",
      opts: [
      "3.6 electron (không đổi)",
      "0.72 electron",
      "0.144 electron",
      "18 electron"
      ],
      correct: 1,
      explain: "noise=3.6/√25=3.6/5=0.72 electron. Đây là lý do các đài quan sát luôn chụp nhiều ảnh bias/dark/flat rồi lấy trung bình, thay vì chỉ dùng một ảnh — giảm nhiễu đáng kể với chi phí thời gian chụp thêm.",
      src: "Module 03 (Noise); công thức co-add; đã kiểm chứng trong verify_part2_and_classic_formulas.py.",
    },
    {
      id: "DOA-22", topic: "Đầu dò & CCD", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Theo công thức hiệu chỉnh ảnh CCD cuối cùng của Module 03, thứ tự đúng để xử lý một ảnh thô là:",
      opts: [
      "Chia cho Flat trước, sau đó mới trừ Pedestal và Zero",
      "Chỉ cần trừ Dark, không cần Flat hay Zero",
      "Trừ Pedestal, trừ Master Zero (và Dark nếu cần), rồi chia cho Flat",
      "Nhân với Flat, sau đó cộng Pedestal"
      ],
      correct: 2,
      explain: "Công thức: Ảnh hiệu chỉnh = (Ảnh thô − Pedestal − Master Zero [− Dark]) / Flat. Các bước trừ phải làm trước (loại nhiễu nền cộng tính), phép chia cho Flat làm sau cùng (hiệu chỉnh độ nhạy pixel-to-pixel, nhân tính).",
      src: "Module 03 (Công thức hiệu chỉnh ảnh CCD cuối cùng).",
    },
    {
      id: "DOA-23", topic: "Đầu dò & CCD", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Hiệu suất lượng tử (Quantum Efficiency, QE) của một đầu dò đo lường điều gì?",
      opts: [
      "Tỉ lệ phần trăm số photon tới được chuyển thành tín hiệu điện (electron) đo được",
      "Tỉ lệ phần trăm ánh sáng bị khí quyển hấp thụ trước khi tới đầu dò",
      "Độ phóng đại của kính thiên văn gắn với đầu dò",
      "Tỉ số tín hiệu trên nhiễu của một phép đo đơn lẻ"
      ],
      correct: 0,
      explain: "QE=100% nghĩa là mọi photon tới đều tạo ra tín hiệu — CCD hiện đại có QE đỉnh thường 80-95% (rất cao so với mắt người ~1-2% hay phim ảnh ~2-4%), đây là lý do CCD thay thế hoàn toàn phim ảnh trong thiên văn hiện đại.",
      src: "Module 03 (giới thiệu CCD).",
    },
    {
      id: "DOA-24", topic: "Đầu dò & CCD", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Sự khác biệt cơ bản giữa 'readout noise' và 'shot noise (nhiễu photon)' của một CCD là gì?",
      opts: [
      "Readout noise chỉ xảy ra ban ngày, shot noise chỉ xảy ra ban đêm",
      "Readout noise do khí quyển gây ra, shot noise do chính CCD gây ra",
      "Cả hai hoàn toàn giống nhau, chỉ khác tên gọi",
      "Readout noise cố định (không phụ thuộc tín hiệu), còn shot noise tăng theo căn bậc hai của tín hiệu (do bản chất thống kê Poisson của việc đếm photon)"
      ],
      correct: 3,
      explain: "Readout noise (từ mạch điện tử đọc) là một hằng số cho mỗi lần đọc; shot noise (từ bản chất lượng tử của ánh sáng) tăng theo √N với N là số photon/electron tín hiệu — với tín hiệu đủ mạnh, shot noise luôn thắng thế (gọi là chế độ 'photon-limited').",
      src: "Module 03 (Noise); Module 05 (S/N=√N).",
    },
    {
      id: "DOA-25", topic: "Đầu dò & CCD", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Vì sao nhiều CCD thiên văn (đặc biệt cho ánh sáng yếu hoặc hồng ngoại) cần được làm lạnh sâu (cryostat, tới nhiệt độ nitơ lỏng hoặc thấp hơn)?",
      opts: [
      "Để tăng hiệu suất lượng tử lên trên 100%",
      "Để giảm dòng tối (dark current) — tín hiệu điện sinh ra do nhiệt, không phải do ánh sáng thật, vốn tăng theo nhiệt độ",
      "Để kính thiên văn di chuyển nhanh hơn",
      "Để tránh CCD bị từ hoá bởi từ trường Trái Đất"
      ],
      correct: 1,
      explain: "Dòng tối sinh ra từ dao động nhiệt của electron trong chất bán dẫn, tăng theo cấp số nhân với nhiệt độ — làm lạnh sâu giảm dòng tối xuống mức không đáng kể, cho phép CCD phát hiện tín hiệu ánh sáng cực yếu mà không bị 'chôn vùi' trong nhiễu nhiệt.",
      src: "Module 03 (Cryostats).",
    },
    {
      id: "DOA-26", topic: "Khí quyển & tiêu tán", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Airmass X tại góc thiên đỉnh z=60° (dùng xấp xỉ phẳng song song X=sec z) là:",
      opts: [
      "1.5",
      "1.0",
      "2.0",
      "0.5"
      ],
      correct: 2,
      explain: "X=sec(60°)=1/cos(60°)=1/0.5=2.0 — nghĩa là ánh sáng xuyên qua gấp đôi lượng khí quyển so với quan sát ở thiên đỉnh (z=0°, X=1).",
      src: "Module 01 (Airmass); đã kiểm chứng trong verify_part2_and_classic_formulas.py.",
    },
    {
      id: "DOA-27", topic: "Khí quyển & tiêu tán", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Theo công thức hiệu chỉnh tiêu tán m_true=m_obs−k·X, nếu airmass X tăng (quan sát gần chân trời hơn) thì cấp sao QUAN SÁT ĐƯỢC (m_obs, trước hiệu chỉnh) sẽ:",
      opts: [
      "Lớn hơn (sao có vẻ mờ hơn so với cấp sao thật ở đỉnh khí quyển)",
      "Nhỏ hơn (sao có vẻ sáng hơn)",
      "Không đổi, vì tiêu tán không ảnh hưởng tới m_obs",
      "Luôn bằng đúng m_true"
      ],
      correct: 0,
      explain: "Vì m_true=m_obs−kX ⟺ m_obs=m_true+kX — khi X tăng, m_obs tăng (nhớ: cấp sao lớn hơn = sao mờ hơn). Đây là lý do các sao gần chân trời luôn có vẻ mờ hơn (và đỏ hơn) so với khi chúng ở gần thiên đỉnh.",
      src: "Module 01 (Hiệu chỉnh tiêu tán khí quyển).",
    },
    {
      id: "DOA-28", topic: "Khí quyển & tiêu tán", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Công thức airmass xấp xỉ phẳng song song X=sec(z) chỉ còn chính xác tốt trong khoảng góc thiên đỉnh nào?",
      opts: [
      "z ≥ 80° (gần chân trời)",
      "Chính xác ở mọi góc z, kể cả z=90°",
      "Chỉ chính xác đúng ở z=45°",
      "z ≤ 60° (gần đỉnh, xa chân trời)"
      ],
      correct: 3,
      explain: "Ở z gần 90° (chân trời), sec(z) phân kỳ về vô cực — một kết quả vô lý về mặt vật lý (khí quyển có bề dày hữu hạn). Cần công thức vỏ cầu (spherical-shell) phức tạp hơn gần chân trời — Module 01 đã nêu rõ ví dụ thực: ở z=90°, airmass thật khoảng 38 (không phải vô cực).",
      src: "Module 01 (Airmass); Lecture Walkthrough Part 2 slide 68.",
    },
    {
      id: "DOA-29", topic: "Khí quyển & tiêu tán", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Quang học thích nghi (Adaptive Optics, AO) hoạt động bằng cách nào để cải thiện ảnh bị nhiễu loạn khí quyển?",
      opts: [
      "Làm nóng khí quyển phía trên kính để giảm nhiễu loạn",
      "Dùng gương biến dạng (deformable mirror) điều chỉnh liên tục, rất nhanh, để bù trừ méo mặt sóng do khí quyển gây ra, đo bằng một cảm biến mặt sóng",
      "Chỉ đơn giản phơi sáng lâu hơn để trung bình hoá nhiễu loạn",
      "Di chuyển kính thiên văn ra ngoài vũ trụ"
      ],
      correct: 1,
      explain: "AO cần một vòng lặp đo-sửa cực nhanh (cỡ mili-giây, nhanh hơn thời gian biến đổi của khí quyển τ0) để 'theo kịp' nhiễu loạn khí quyển đang thay đổi liên tục — khác hoàn toàn với việc chỉ 'phơi sáng lâu hơn' (sẽ làm ảnh mờ hơn, không rõ hơn).",
      src: "Module 01 (Real-Time Atmospheric Compensation).",
    },
    {
      id: "DOA-30", topic: "Khí quyển & tiêu tán", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Vì sao chất lượng ảnh (seeing) thường XẤU ĐI khi quan sát một thiên thể gần chân trời so với khi nó ở gần thiên đỉnh?",
      opts: [
      "Vì các ngôi sao gần chân trời vốn dĩ mờ hơn về bản chất vật lý",
      "Vì Trái Đất quay nhanh hơn gần chân trời",
      "Vì ánh sáng phải xuyên qua lượng khí quyển nhiều hơn (airmass X lớn hơn), tích luỹ nhiều nhiễu loạn hơn trên đường truyền",
      "Vì kính thiên văn không thể lấy nét đúng gần chân trời"
      ],
      correct: 2,
      explain: "Airmass tăng (X=sec z) có nghĩa đường truyền ánh sáng dài hơn qua khí quyển nhiễu loạn — tích luỹ nhiều biến dạng mặt sóng hơn, vừa làm tăng seeing (ảnh mờ hơn) vừa làm tăng tiêu tán (ảnh tối hơn).",
      src: "Module 01 (Seeing, Airmass).",
    },
    {
      id: "DOA-31", topic: "Khí quyển & tiêu tán", level: 3, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Tham số Fried r0 trong lý thuyết seeing khí quyển đại diện cho điều gì?",
      opts: [
      "Kích thước đặc trưng (đường kính) của một 'ô' khí quyển trong đó mặt sóng ánh sáng còn tương đối mạch lạc (coherent), gần như không méo",
      "Đường kính của chính kính thiên văn",
      "Khoảng cách từ kính thiên văn tới lớp khí quyển gây nhiễu loạn",
      "Tốc độ gió trung bình trên đỉnh núi đặt kính thiên văn"
      ],
      correct: 0,
      explain: "r0 càng lớn nghĩa là khí quyển càng 'yên tĩnh' (ít nhiễu loạn) — một kính thiên văn có D≤r0 về cơ bản vẫn đạt gần giới hạn nhiễu xạ lý thuyết của nó mà không cần AO; kính có D>r0 (hầu hết kính lớn hiện đại) bị giới hạn bởi khí quyển trừ khi dùng AO.",
      src: "Module 01 (Tham số Fried r0).",
    },
    {
      id: "DOA-32", topic: "Khí quyển & tiêu tán", level: 3, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Thời gian kết hợp khí quyển (coherence time, τ0) cho biết điều gì, và tại sao nó quan trọng với thiết kế hệ AO?",
      opts: [
      "Thời gian cần để ánh sáng từ một ngôi sao đi tới Trái Đất",
      "Thời gian phơi sáng tối ưu cho một bức ảnh thiên văn bất kỳ",
      "Tuổi thọ trung bình của một gương biến dạng AO",
      "Khoảng thời gian mà hình thái nhiễu loạn khí quyển còn gần như không đổi — hệ AO phải đo và sửa mặt sóng nhanh hơn τ0 để theo kịp khí quyển đang biến đổi"
      ],
      correct: 3,
      explain: "τ0 thường chỉ cỡ vài đến vài chục mili-giây — đây là lý do hệ AO cần vòng lặp đo-sửa với tần số hàng trăm tới hàng nghìn Hz, một thách thức kỹ thuật lớn (cảm biến, máy tính, gương biến dạng đều phải đủ nhanh).",
      src: "Module 01 (Thời gian kết hợp khí quyển).",
    },
    {
      id: "DOA-33", topic: "Khí quyển & tiêu tán", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Một sao có xích vĩ δ=0° (nằm trên xích đạo trời) được quan sát từ Hà Nội (vĩ độ φ=21°N). Độ cao của sao khi nó qua kinh tuyến trời (culmination) là bao nhiêu?",
      opts: [
      "21°",
      "69°",
      "90°",
      "42°"
      ],
      correct: 1,
      explain: "a_max=90°−|φ−δ|=90°−|21−0|=69°. Quy tắc chung: một sao trên xích đạo trời luôn đạt độ cao culmination bằng (90°−vĩ độ nơi quan sát).",
      src: "Module 01 (Culmination); đã kiểm chứng trong verify_detectors_optics_bank.py.",
    },
    {
      id: "DOA-34", topic: "Trắc quang", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Hai sao có chênh lệch cấp sao Δm=5 (vd sao A sáng hơn sao B 5 cấp). Theo phương trình Pogson, tỉ số độ sáng (flux) giữa chúng là:",
      opts: [
      "5 lần",
      "10 lần",
      "2.5 lần",
      "100 lần"
      ],
      correct: 3,
      explain: "Theo định nghĩa của thang cấp sao: chênh lệch đúng 5 cấp luôn tương ứng tỉ lệ flux đúng 100 lần — đây là cách thang cấp sao hiện đại được chuẩn hoá (định nghĩa, không phải suy ra).",
      src: "Module 05 (phương trình Pogson); đã kiểm chứng trong verify_detectors_optics_bank.py.",
    },
    {
      id: "DOA-35", topic: "Trắc quang", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Chênh lệch chính xác 1 cấp sao (Δm=1) tương ứng với tỉ số flux xấp xỉ bao nhiêu? (hệ số Pogson nổi tiếng)",
      opts: [
      "≈2.512 lần",
      "Đúng 2.5 lần",
      "Đúng 10 lần",
      "≈1.26 lần"
      ],
      correct: 0,
      explain: "2.512=10^(1/2.5) — đây là hằng số Pogson nổi tiếng (thường bị nhầm làm tròn thành 2.5, một sai số nhỏ nhưng đáng chú ý: 2.512^5=100.0 chính xác, còn 2.5^5=97.66, không đúng 100).",
      src: "Module 05; đã kiểm chứng trong verify_detectors_optics_bank.py.",
    },
    {
      id: "DOA-36", topic: "Trắc quang", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Một sao có cấp sao biểu kiến m=10 và cấp sao tuyệt đối M=0. Dùng công thức mô đun khoảng cách m−M=5log₁₀(d/10pc), khoảng cách d là:",
      opts: [
      "100 pc",
      "10 pc",
      "1000 pc",
      "10.000 pc"
      ],
      correct: 2,
      explain: "m−M=10 ⟹ log₁₀(d/10)=2 ⟹ d/10=100 ⟹ d=1000 pc. Mẹo nhớ nhanh: mỗi 5 đơn vị tăng của (m−M) tương ứng khoảng cách tăng gấp 10 lần.",
      src: "Module 05 (mô đun khoảng cách); đã kiểm chứng trong verify_detectors_optics_bank.py.",
    },
    {
      id: "DOA-37", topic: "Trắc quang", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Chỉ số màu B−V ÂM (vd B−V=−0.2) cho biết ngôi sao đó có xu hướng:",
      opts: [
      "Lạnh hơn, có màu đỏ",
      "Nóng hơn, có màu xanh lam (sáng hơn ở dải B so với dải V)",
      "Không có thông tin gì về nhiệt độ",
      "Luôn là một sao biến quang"
      ],
      correct: 1,
      explain: "B−V âm nghĩa là cấp sao ở dải B nhỏ hơn (tức sáng hơn) so với dải V — ngôi sao phát xạ mạnh hơn ở bước sóng ngắn (xanh lam), đặc trưng của sao nóng (lớp phổ O, B).",
      src: "Module 05 (chỉ số màu B−V).",
    },
    {
      id: "DOA-38", topic: "Trắc quang", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Một phép đo trắc quang thu được N=10.000 photon (chỉ tính nhiễu photon/shot-noise, bỏ qua các nguồn nhiễu khác). Tỉ số tín hiệu trên nhiễu S/N xấp xỉ bao nhiêu?",
      opts: [
      "10.000",
      "1",
      "√10.000.000",
      "100"
      ],
      correct: 3,
      explain: "S/N=N/√N=√N=√10.000=100. Đây là lý do muốn tăng gấp đôi S/N, cần thu gấp bốn lần số photon (tức phơi sáng lâu gấp 4 lần, ở cùng điều kiện) — quy luật 'lợi ích giảm dần' nổi tiếng của trắc quang photon-limited.",
      src: "Module 05 (shot noise, S/N=√N).",
    },
    {
      id: "DOA-39", topic: "Trắc quang", level: 1, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Theo định nghĩa chuẩn cho các sao (không áp dụng cho vật thể Hệ Mặt Trời), cấp sao tuyệt đối M được định nghĩa là cấp sao biểu kiến mà ngôi sao đó sẽ có nếu đặt ở khoảng cách:",
      opts: [
      "Đúng 10 pc",
      "Đúng 1 AU",
      "Đúng 1 pc",
      "Đúng 1 ly"
      ],
      correct: 0,
      explain: "Đây là định nghĩa chuẩn của cấp sao tuyệt đối trong thiên văn SAO — khác với định nghĩa 'cấp sao tuyệt đối H' dùng cho vật thể Hệ Mặt Trời (ở khoảng cách 1 AU từ cả Mặt Trời và người quan sát) — xem bài tự luận về nghịch lý cấp sao của Sao Mộc.",
      src: "Module 05 (mô đun khoảng cách, định nghĩa M).",
    },
    {
      id: "DOA-40", topic: "Trắc quang", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Công thức S(ν)=S₀(ν)×10^(−0.4m) dùng để chuyển đổi điều gì?",
      opts: [
      "Từ mật độ thông lượng sang khoảng cách",
      "Từ chỉ số màu sang nhiệt độ sao",
      "Từ cấp sao m sang mật độ thông lượng vật lý (đơn vị SI, vd W/m²/Hz)",
      "Từ airmass sang hệ số tiêu tán"
      ],
      correct: 2,
      explain: "S₀(ν) là mật độ thông lượng chuẩn ứng với m=0 (điểm 'không' của thang cấp sao, khác nhau giữa các hệ trắc quang/filter) — công thức này là cầu nối giữa thang cấp sao (logarit, lịch sử) và các đơn vị vật lý SI thường dùng trong tính toán.",
      src: "Module 05 (cấp sao → mật độ thông lượng SI).",
    }
  ],
  essay: [
    {
      id: "DOA-EA-1", topic: "Cửa sổ khí quyển & bước sóng", level: 3, origin: "goc", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "(Bradt, Problem 2.42, tr.33) Tìm số 'độ dày hấp thụ một nửa' (half-absorption length) cần thiết để độ truyền qua khí quyển đối với tia gamma 100 MeV giảm xuống còn 1%, theo mô hình: cứ một độ dày hấp thụ một nửa thì truyền qua giảm đi một nửa, lặp lại liên tiếp.",
      sol: "Bước 1 (mô hình hấp thụ một nửa liên tiếp): sau N lớp, truyền qua còn lại = 0.5^N.\nBước 2 (đặt điều kiện): 0.5^N ≤ 0.01.\nBước 3 (lấy log hai vế): N ≥ log(0.01)/log(0.5) = ln(0.01)/ln(0.5).\nBước 4 (tính số): N ≥ 6.64, làm tròn lên N=7 lớp.\nKết luận: cần khoảng 7 'độ dày hấp thụ một nửa' liên tiếp để độ truyền qua giảm còn 1%. Để tìm ĐỘ CAO cụ thể tương ứng, cần đọc độ cao ứng với mức truyền qua 50% từ Hình 2 gốc của Bradt (không có trong OCR text dùng cho site này, nên bài tập ở đây dừng lại ở bước tính số lớp hấp thụ — phần đọc đồ thị cần xem trực tiếp sách gốc, không bịa số liệu).",
      src: "Bradt, Astronomy Methods, Problem 2.42, tr.33 (câu gốc; phần đọc đồ thị Fig.2 bị lược do không có trong OCR text của dự án).",
    },
    {
      id: "DOA-EA-2", topic: "Cửa sổ khí quyển & bước sóng", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Lập bảng so sánh ngắn gọn cho từng dải sóng (radio, hồng ngoại, quang học, tử ngoại, tia X, tia gamma): (a) có quan sát được từ mặt đất không, cần điều kiện gì; (b) lý do vật lý chính gây hấp thụ/cản trở.",
      sol: "Radio (5MHz-300GHz): quan sát được từ mặt đất; cần nơi khô/cao cho vi sóng tần số cao gần 300GHz (hơi nước hấp thụ).\nHồng ngoại: một phần quan sát được từ núi cao, khô (vd Mauna Kea, Atacama) để tránh hấp thụ hơi nước/CO2 — nhưng khí quyển tự phát xạ hồng ngoại nên vẫn cần kỹ thuật trừ nền trời; hồng ngoại xa gần như chỉ quan sát được từ không gian.\nQuang học (300-1100nm): quan sát tốt từ mặt đất, núi cao giúp giảm seeing/extinction nhưng không bắt buộc như IR/UV.\nTử ngoại: UV gần quan sát được một phần từ độ cao lớn, nhưng phần lớn UV (đặc biệt UV xa) bị tầng ozone (20-30km) hấp thụ hoàn toàn -> cần vệ tinh.\nTia X: hấp thụ gần như hoàn toàn bởi khí quyển (hấp thụ nguyên tử) ở mọi độ cao thực tế -> luôn cần vệ tinh.\nTia gamma: năng lượng thấp-trung bị khí quyển chặn -> cần vệ tinh; năng lượng rất cao (>50GeV) quan sát được GIÁN TIẾP từ mặt đất qua kỹ thuật Cherenkov (khí quyển tạo mưa hạt thứ cấp).",
      src: "Tổng hợp từ ptanh_part1_introduction.pdf slides 10-35 (Lecture Walkthrough Part 1, đã có trên site này).",
    },
    {
      id: "DOA-EB-1", topic: "Quang học & độ phân giải", level: 2, origin: "goc", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "(Kitchin, Exercise 1.1, tr.130) Tính độ phân giải lý thuyết (theo tiêu chuẩn Rayleigh) của mắt thường (đồng tử D=2mm) và mắt đã thích nghi bóng tối (D=6mm). Giả sử bước sóng hiệu dụng λ≈555nm (sách không cho bước sóng cụ thể; đây là một giả định hợp lý cần nêu rõ).",
      sol: "Bước 1 (công thức Rayleigh): θ(rad)=1.22λ/D.\nBước 2 (D=2mm=0.002m): θ=1.22×555×10⁻⁹/0.002=3.386×10⁻⁴ rad.\nBước 3 (đổi sang arcsec, ×206265): θ≈69.8″.\nBước 4 (D=6mm=0.006m): θ=1.22×555×10⁻⁹/0.006=1.129×10⁻⁴ rad ≈23.3″.\nKết luận: mắt thường phân giải được khoảng 70″ (~1.2′), mắt thích nghi bóng tối phân giải tốt hơn (~23″) nhờ đồng tử mở rộng hơn — nhưng lưu ý: đây chỉ là giới hạn nhiễu xạ lý thuyết; độ phân giải thực tế của mắt còn bị giới hạn bởi mật độ tế bào cảm quang trên võng mạc, thường cho con số thực tế gần 60″ (~1′) ở thị lực 20/20.",
      src: "Kitchin, Astrophysical Techniques 5th ed., Exercise 1.1, tr.130 (câu gốc; λ=555nm là giả định của người giải, không có trong đề gốc).",
    },
    {
      id: "DOA-EB-2", topic: "Quang học & độ phân giải", level: 3, origin: "goc", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "(Kitchin, Exercise 1.4, tr.131) Tính tiêu cự thị kính (eyepiece) tối đa khả dụng của kính thiên văn Mount Palomar 5m, tiêu cự chính f/3.3, tại tiêu điểm Cassegrain f/16, và suy ra độ phóng đại thấp nhất khi dùng bằng mắt. Giả sử đồng tử thích nghi bóng tối tối đa ~7mm.",
      sol: "Bước 1 (tiêu cự hiệu dụng tại Cassegrain): F_Cassegrain=(f-ratio)×D=16×5m=80m=80.000mm.\nBước 2 (điều kiện đồng tử ló - exit pupil): đường kính đồng tử ló = f_thị_kính/(f-ratio) không được vượt quá đường kính đồng tử mắt (~7mm). Vậy f_thị_kính_max=7mm×16=112mm.\nBước 3 (độ phóng đại thấp nhất): M_min=F_kính/f_thị_kính_max=80.000/112≈714×.\n(Lưu ý: nếu dùng giả định đồng tử 6mm — giống Exercise 1.1 cùng sách — thì f_thị_kính_max=96mm và M_min≈833×. Kết quả khá nhạy với giá trị đồng tử giả định, cần nêu rõ khi trình bày lời giải.)",
      src: "Kitchin, Astrophysical Techniques 5th ed., Exercise 1.4, tr.131 (câu gốc; đường kính đồng tử 6-7mm là giá trị sinh lý tiêu chuẩn, không nêu cụ thể trong đề).",
    },
    {
      id: "DOA-EB-3", topic: "Quang học & độ phân giải", level: 3, origin: "goc", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "(Kitchin, Exercise 1.7, tr.153) Tính kích thước (chiều dài mỗi cánh) của một 'Mills cross' — ăng-ten vô tuyến hình chữ thập — để đạt độ phân giải Rayleigh 0.25° khi quan sát ở bước sóng 0.3m.",
      sol: "Bước 1 (công thức độ phân giải cho mảng tuyến tính (linear array), khác công thức 1.22λ/D dành cho khẩu độ tròn): θ(rad)≈λ/L, với L là chiều dài cánh ăng-ten.\nBước 2 (đổi θ sang radian): θ=0.25°×π/180=4.363×10⁻³ rad.\nBước 3 (giải ra L): L=λ/θ=0.3/4.363×10⁻³≈68.75m.\nKết luận: mỗi cánh của Mills cross cần dài khoảng 69m. Ví dụ này cho thấy công thức kiểu-Rayleigh (độ phân giải ∝ λ/kích thước khẩu độ) áp dụng y hệt nguyên lý ở Module 02 của site này, nhưng ở bước sóng vô tuyến (0.3m) thay vì quang học (~500nm) — vì bước sóng dài hơn ~600.000 lần, ăng-ten vô tuyến cần kích thước vật lý lớn hơn rất nhiều (mét thay vì cm) để đạt độ phân giải tương đương.",
      src: "Kitchin, Astrophysical Techniques 5th ed., Exercise 1.7, tr.153 (câu gốc).",
    },
    {
      id: "DOA-EB-4", topic: "Quang học & độ phân giải", level: 3, origin: "goc", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "(Bradt, Problem 5.41, tr.129) Vì sao vẫn cần xây kính thiên văn quang học mặt đất lớn hơn đường kính ~0.40m — đường kính được cho là 'tốt nhất có thể' về độ phân giải cho một kính truyền thống (không quang học thích nghi)?",
      sol: "Bước 1 (nhận diện nghịch lý): giới hạn nhiễu xạ θ=1.22λ/D giảm (tốt hơn) khi D tăng — vậy tại sao 0.40m lại là ngưỡng 'đã đủ tốt'?\nBước 2 (lý do thực sự): một khi θ_nhiễu_xạ(D=0.40m, λ≈550nm)≈0.35″ đã nhỏ hơn seeing khí quyển điển hình (~0.5-1″), độ phân giải thực tế của ảnh đã bị khí quyển (không phải kính) quyết định — tăng D thêm không làm ảnh sắc nét hơn nữa (trừ khi dùng AO).\nBước 3 (lý do thật để xây kính lớn hơn): công suất gom ánh sáng ∝ D² — kính D=8m thu ánh sáng gấp (8/0.4)²=400 lần kính 0.4m, cho phép quan sát vật thể mờ hơn rất nhiều dù độ sắc nét (không AO) không cải thiện tương ứng.\nKết luận: lý do xây kính lớn trong kỷ nguyên trước AO không phải để 'nhìn rõ hơn' mà để 'nhìn được vật mờ hơn' — chỉ công suất gom sáng mới hưởng lợi trực tiếp và vô hạn từ D lớn hơn.",
      src: "Bradt, Astronomy Methods, Problem 5.41, tr.129 (câu gốc).",
    },
    {
      id: "DOA-EB-5", topic: "Quang học & độ phân giải", level: 3, origin: "goc", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "(Bradt, Problem 5.42, tr.129) Tính độ phân giải giới hạn nhiễu xạ của: (a) đĩa Arecibo đơn (D=300m) ở bước sóng 20mm; (b) hai đĩa như vậy cách nhau 10km, và cách nhau 7500km (khác lục địa); (c) kính thiên văn tia X đường kính 1m cho photon 1 keV.",
      sol: "Bước 1 (công thức chung): θ(arcsec)=1.22λ/D×206265.\nBước 2 (a, Arecibo đơn): θ=1.22×0.02/300×206265≈16.8″.\nBước 3 (b, baseline 10km): θ=1.22×0.02/10.000×206265≈0.50″ — tốt hơn ~34 lần so với đĩa đơn.\nBước 4 (b tiếp, baseline 7500km): θ=1.22×0.02/7.500.000×206265≈0.0007″ (0.7 mili-giây cung) — tốt hơn ~24.000 lần so với đĩa đơn.\nBước 5 (c, tia X 1keV): bước sóng photon 1keV: λ=hc/E≈1.24nm. Với D=1m: θ=1.22×1.24×10⁻⁹/1×206265≈3.1×10⁻⁴″ — sắc nét hơn cả VLBI 7500km, dù khẩu độ chỉ 1m.\nKết luận: độ phân giải phụ thuộc vào tỉ số λ/D, không riêng D — một kính tia X nhỏ (1m) có thể vượt trội một mảng radio khổng lồ (7500km) về độ phân giải lý thuyết, vì bước sóng tia X ngắn hơn bước sóng radio khoảng 10 triệu lần.",
      src: "Bradt, Astronomy Methods, Problem 5.42, tr.129 (câu gốc).",
    },
    {
      id: "DOA-EC-1", topic: "Đầu dò & CCD", level: 3, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Giải thích vì sao việc trừ ảnh Dark và Master Zero phải làm trước khi chia cho ảnh Flat, chứ không thể đảo ngược thứ tự hai bước này.",
      sol: "Nhiễu nền cộng tính (bias/zero offset, dòng tối) là một lượng cộng thêm vào mọi pixel, không phụ thuộc vào độ nhạy pixel đó — phải trừ bỏ TRƯỚC khi áp dụng bất kỳ phép hiệu chỉnh nhân tính nào.\nFlat-fielding hiệu chỉnh độ nhạy không đồng đều giữa các pixel (do bụi, độ nhạy pixel-to-pixel khác nhau) — đây là phép nhân/chia, chỉ có ý nghĩa đúng khi áp dụng lên tín hiệu ánh sáng THẬT (đã loại bỏ nền cộng tính).\nNếu chia cho Flat trước khi trừ Zero/Dark, phần nhiễu nền (vốn không nên bị ảnh hưởng bởi độ nhạy pixel) sẽ bị chia sai theo flat-field, gây méo dữ liệu có hệ thống — đặc biệt nghiêm trọng ở các pixel có độ nhạy khác biệt lớn so với trung bình.",
      src: "Suy luận từ công thức hiệu chỉnh CCD, Module 03.",
    },
    {
      id: "DOA-EC-2", topic: "Đầu dò & CCD", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "So sánh hiệu suất lượng tử (QE) điển hình của ba loại đầu dò: mắt người (~1-2%), phim ảnh thiên văn (~2-4%), CCD hiện đại (~80-95%). Giải thích tại sao sự khác biệt này lại có ý nghĩa thực tiễn lớn đến vậy đối với thiên văn quan sát.",
      sol: "Thời gian phơi sáng cần thiết để tích luỹ đủ tín hiệu phát hiện một vật thể mờ tỉ lệ nghịch với QE (ở cùng công suất thu ánh sáng của kính).\nChuyển từ mắt (QE~1.5%) sang CCD (QE~90%) tương đương tăng hiệu suất thu nhận khoảng 60 lần.\nTrong thực tế, bước nhảy QE từ phim ảnh (~3%) sang CCD (~90%) — khoảng 30 lần — là một trong những lý do kỹ thuật lớn nhất giúp thiên văn học hiện đại phát hiện được các vật thể mờ hơn rất nhiều (thiên hà xa, ngoại hành tinh...) so với thời kỳ phim ảnh, mà không cần kính thiên văn lớn hơn tương ứng.",
      src: "Tổng hợp từ Module 03 (giới thiệu CCD, so sánh lịch sử detector).",
    },
    {
      id: "DOA-ED-1", topic: "Khí quyển & tiêu tán", level: 3, origin: "goc", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "(Bradt, Problem 5.51, tr.129) Mô tả bản chất của hình ảnh 'speckle' (các đốm sáng lốm đốm) theo thời gian từ một kính thiên văn lớn (D=2.4m) so với một kính nhỏ (D=50mm), biết các 'ô' nhiễu loạn khí quyển điển hình có đường kính ~0.1m.",
      sol: "Bước 1 (so sánh D với kích thước ô nhiễu loạn 0.1m): kính nhỏ D=50mm=0.05m nhỏ hơn một ô nhiễu loạn (0.1m) — toàn bộ khẩu độ kính nằm trong một ô khí quyển duy nhất tại một thời điểm, nên ảnh chỉ bị LỆCH (tilt/dao động vị trí) theo thời gian, không vỡ thành nhiều đốm.\nBước 2 (kính lớn D=2.4m): khẩu độ này chứa khoảng (2.4/0.1)²≈576 ô nhiễu loạn độc lập cùng lúc — mỗi ô góp một 'mảnh' sóng lệch pha ngẫu nhiên, giao thoa tạo thành mẫu hình nhiều đốm sáng nhỏ (speckle pattern) trải trong vùng kích thước bằng đĩa seeing.\nBước 3 (biến đổi theo thời gian): vì các ô khí quyển liên tục di chuyển (theo gió) và đổi hình dạng, mẫu speckle của kính lớn thay đổi liên tục trên thang thời gian cỡ τ0 (vài-vài chục ms) — đây chính là cơ sở của speckle interferometry và một phần của Lucky Imaging.",
      src: "Bradt, Astronomy Methods, Problem 5.51, tr.129 (câu gốc); liên hệ Module 01 (Fried r0) và Lecture Walkthrough Part 2 slide 45, 64 (Lucky imaging).",
    },
    {
      id: "DOA-ED-2", topic: "Khí quyển & tiêu tán", level: 3, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Một đài quan sát ở độ cao 4200m (vd Mauna Kea) và một đài khác ở mực nước biển quan sát cùng một ngôi sao ở cùng góc thiên đỉnh. Tiêu tán và seeing tại hai nơi này có chắc chắn giống nhau không? Giải thích.",
      sol: "KHÔNG chắc chắn giống nhau, dù công thức airmass hình học X=sec(z) chỉ phụ thuộc z, không phụ thuộc độ cao đài quan sát.\nLý do: hệ số tiêu tán k_λ (mag/airmass) phụ thuộc vào lượng và thành phần khí quyển thực tế phía TRÊN đài quan sát — đài ở 4200m đã ở trên phần lớn hơi nước và một phần đáng kể khí quyển, nên k_λ thực tế nhỏ hơn nhiều, đặc biệt ở các dải sóng nhạy với hơi nước.\nTương tự, seeing (Fried r0) phụ thuộc vào nhiễu loạn khí quyển thực tế trên đường truyền — các đài núi cao thường được chọn vì có r0 lớn hơn (seeing tốt hơn) do ở trên lớp biên hành tinh nhiễu loạn mạnh gần mặt đất.\nKết luận: công thức airmass hình học chỉ là một phần câu chuyện — hệ số tiêu tán k và tham số r0 là các 'hằng số' đặc trưng riêng cho từng địa điểm, phải đo thực nghiệm tại chỗ.",
      src: "Tổng hợp Module 01 (Airmass, Seeing, Extinction); địa điểm thật Mauna Kea.",
    },
    {
      id: "DOA-ED-3", topic: "Khí quyển & tiêu tán", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Giải thích bằng công thức vì sao các ngôi sao gần chân trời thường có màu đỏ rõ rệt hơn (hiệu ứng 'đỏ hoá') so với khi chúng ở gần thiên đỉnh, dù bản chất vật lý của ngôi sao không đổi.",
      sol: "Hệ số tiêu tán k_λ phụ thuộc mạnh vào bước sóng — ánh sáng xanh lam bị hấp thụ/tán xạ mạnh hơn nhiều so với ánh sáng đỏ khi xuyên qua khí quyển (vd kU≈0.50, kI≈0.05 mag/airmass — gấp 10 lần).\nKhi airmass X tăng (sao gần chân trời), tiêu tán ở dải xanh (k_U·X) tăng nhanh hơn nhiều so với tiêu tán ở dải đỏ (k_I·X).\nHệ quả: chỉ số màu quan sát được (vd B−V hoặc U−I) tăng lên theo X — màu 'có vẻ' đỏ hơn — dù quang phổ THẬT của ngôi sao (ở đỉnh khí quyển) không hề thay đổi. Đây là lý do các nhà trắc quang phải hiệu chỉnh tiêu tán riêng cho từng dải màu trước khi so sánh màu sắc giữa các sao quan sát ở airmass khác nhau.",
      src: "Module 01 (hệ số tiêu tán theo bước sóng); bảng kU,kB,kV,kI ở Lecture Walkthrough Part 2 slide 71.",
    },
    {
      id: "DOA-EE-1", topic: "Trắc quang", level: 3, origin: "goc", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "(Kitchin, Exercise 3.1, tr.356) Tính cấp sao tuyệt đối (theo định nghĩa cho sao, M=m−5log₁₀(d/10pc)) của: (a) Sao Mộc, m=2.6 lúc đối lập, d=4.2 AU; (b) thiên hà M31, m=3.5, d=670 kpc. Bình luận kết quả câu (a).",
      sol: "Bước 1 (đổi đơn vị khoảng cách Sao Mộc sang pc): 1pc=206265 AU ⟹ d=4.2/206265≈2.036×10⁻⁵ pc.\nBước 2 (áp công thức cho Sao Mộc): M=2.6−5log₁₀(2.036×10⁻⁵/10)≈+31.1.\nBước 3 (M31, d=670.000 pc): M=3.5−5log₁₀(670.000/10)≈−20.6.\nBình luận: kết quả M≈+31 của Sao Mộc là VÔ LÝ về mặt vật lý — một con số cực kỳ mờ, không phản ánh đúng độ sáng thật của Sao Mộc. Nguyên nhân: công thức M=m−5log(d/10pc) được xây dựng cho các sao ở khoảng cách hàng pc trở lên, trong khi Sao Mộc ở khoảng cách chỉ vài AU — áp dụng sai ngữ cảnh. Đây chính là lý do các nhà thiên văn dùng một đại lượng riêng cho vật thể Hệ Mặt Trời: cấp sao tuyệt đối H, định nghĩa ở khoảng cách 1 AU từ cả Mặt Trời và người quan sát (không phải 10pc) — với định nghĩa đúng này, Sao Mộc có H≈−9.4, một con số hợp lý.",
      src: "Kitchin, Astrophysical Techniques 5th ed., Exercise 3.1, tr.356 (câu gốc; H=−9.4 là số liệu tham khảo công khai, thêm vào để đối chiếu, không có trong đề gốc).",
    },
    {
      id: "DOA-EE-2", topic: "Trắc quang", level: 3, origin: "goc", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "(Kitchin, Exercise 3.2, tr.357) Một sao Cepheid có m=+13 trung bình, M=−4 trung bình, chịu hấp thụ liên sao a=1.5×10⁻³ mag/pc. Tính khoảng cách tới sao này, có tính đến hấp thụ.",
      sol: "Bước 1 (viết phương trình mô đun khoảng cách có hấp thụ): m−M=5log₁₀(d/10)+a·d.\nBước 2 (thay số): 17=5log₁₀(d/10)+0.0015d — phương trình siêu việt, cần giải số.\nBước 3 (giải số): d≈3052 pc.\nBước 4 (so sánh, bỏ qua hấp thụ): nếu a=0, d=10^(17/5+1)≈25.119 pc.\nKết luận: bỏ qua hấp thụ liên sao làm khoảng cách tính được sai lệch tới hơn 8 lần (25.119 pc so với 3.052 pc thật) — minh chứng rõ ràng cho việc hiệu chỉnh tiêu tán/hấp thụ là bắt buộc trong trắc quang khoảng cách chính xác.",
      src: "Kitchin, Astrophysical Techniques 5th ed., Exercise 3.2, tr.357 (câu gốc).",
    },
    {
      id: "DOA-EE-3", topic: "Trắc quang", level: 2, origin: "bo_sung", mon: "Kitchin & Bradt: Detectors, Optics, Atmosphere, Photometry",
      q: "Người A đo một sao, m_obs=12.00 ở airmass X=2.5, không hiệu chỉnh tiêu tán. Hệ số tiêu tán đã biết k_V=0.20 mag/airmass. Tính cấp sao 'thật' (ở đỉnh khí quyển), và sai số nếu người A công bố thẳng m_obs làm cấp sao chính thức.",
      sol: "Bước 1 (áp dụng công thức hiệu chỉnh tiêu tán): m_true=m_obs−k·X=12.00−0.20×2.5=12.00−0.50=11.50.\nBước 2 (sai số nếu không hiệu chỉnh): |m_obs−m_true|=|12.00−11.50|=0.50 cấp sao.\nBình luận: sai số 0.5 cấp sao tương đương một sai số tỉ lệ flux khoảng 10^(0.5/2.5)≈1.585 lần — nghĩa là nếu không hiệu chỉnh tiêu tán, độ sáng công bố sẽ sai lệch gần 60% so với giá trị thật — hoàn toàn không chấp nhận được trong trắc quang chính xác (vd tìm kiếm ngoại hành tinh bằng phương pháp transit, cần độ chính xác dưới 0.01 mag).",
      src: "Hệ quả trực tiếp từ công thức hiệu chỉnh tiêu tán, Module 01+05.",
    }
  ],
};
