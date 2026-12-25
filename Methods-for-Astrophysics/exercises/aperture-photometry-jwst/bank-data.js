// Exercise Bank — Image Visualization (DS9) & Aperture Photometry (JWST/GNz11)
// Source: JWST_photometry_part4.pdf -- a GUEST workshop deck by Javier Alvarez-Marquez,
// "9th Vietnam School of Astrophysics: Galaxies" (VSOA9, Quy Nhon, 7-12/07/2025) -- NOT
// Pham Tuan Anh's "Methods for Astrophysics" course (Parts 1-3 on this site). Attributed
// separately on purpose.
//
// Every flux/AB-mag/aperture-correction number below is copied verbatim from the slide's
// own tables (Tacchella+23), independently reproduced by AB=-2.5log10(F_Jy/3631), and
// cross-validated against this project's own executed notebook
// (Untitled folder 3/GNz11_Photom_allbands.ipynb), which recomputed these same 5 fluxes
// from the real JWST FITS cutouts to within ~1 nJy on every band using the real course
// code (aperture r=0.35", annulus r_in=0.40"/r_out=0.80", plain median/std background).
// All numbers re-verified independently in data/verify/verify_part4_jwst_photometry_bank.py
// (python3 -I, astropy). origin: "goc" = taken directly from a real slide/table in the
// deck; "bo_sung" = new question built from formulas/facts already established on this
// slide deck or elsewhere on this site -- never fabricated.
//
// KNOWN DISAGREEMENT (flagged, not silently resolved): this deck's own aperture-correction
// table (slide "NIRCam PSF & Aperture correction") lists F115W=1.10, but a DIFFERENT code
// excerpt used elsewhere in this project (the course's own Photom_allbands code, reused in
// GNz11_Photom_allbands.ipynb) has a 9-filter Aper_corr array that OMITS F115W entirely.
// Both are real course material; they simply disagree on whether F115W has a usable
// correction. See JPH-18/JPH-19 and JPH-E6 below.
//
// RESOLVED (2026-12, see JPH-E9 for the full two-stage story): an earlier version of this
// bank flagged the deck's three "Calzetti+13" SFR(UV) formulas as unreconcilable with its
// own quoted "SFR~30 Msun/yr" (Tacchella+23), off by ~3 orders of magnitude. That was this
// project's own bug (wrong proxy band F200W instead of F182M, and a wrong F_nu->L_UV(lambda)
// unit conversion), not a slide error -- found via code4.txt, the lecturer's real follow-on
// notebook code. Using F182M and code4.txt's real conversion chain, all four SFR formulas
// (Calzetti+13 100/10/2 Myr -> 17.8/25.6/59.5 Msun/yr, Theios+19 -> 12.9 Msun/yr) land within
// a factor of ~2-5 of the quoted 30 -- the normal spread between SFR calibrations.
const BANK_KEY = "aperture-photometry-jwst";

const BANK_DATA = {
  mcq: [
    // --- DS9 & Quy trinh thuc hanh (4) ---
    {
      id: "JPH-01", topic: "DS9 & Quy trình thực hành", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "DS9 (SAOImageDS9) được dùng để làm gì trong buổi thực hành này?",
      opts: ["Tải dữ liệu JWST trực tiếp từ MAST archive", "Viết code Python thay cho Jupyter", "Thay thế photutils để đo trắc quang khẩu độ", "Trực quan hoá ảnh FITS thiên văn (xem ảnh, đo nhanh, kiểm tra WCS/vùng quan tâm)"],
      correct: 3,
      explain: "DS9 là công cụ xem ảnh FITS chuyên dụng cho thiên văn (pan/zoom, scale, vùng chọn, toạ độ WCS) — bước đầu tiên để 'nhìn' dữ liệu trước khi đo định lượng bằng Python/photutils ở các bước sau.",
      src: "JWST_photometry_part4.pdf slide 9 (Image visualization: DS9).",
    },
    {
      id: "JPH-02", topic: "DS9 & Quy trình thực hành", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Thứ tự 3 bước thực hành được slide nêu cho phần DS9 là gì?",
      opts: ["Mở notebook → Mở DS9 → Cài DS9", "Cài photutils → Mở DS9 → Cài DS9", "Mở DS9 → Cài DS9 → Đo trắc quang", "Cài DS9 → Mở DS9 → Làm theo buổi thực hành"],
      correct: 3,
      explain: "Đúng 3 bước trên slide: 1. Install DS9, 2. Open DS9, 3. Follow the hands-on session.",
      src: "JWST_photometry_part4.pdf slide 9 (Hands-on: 1. Install DS9, 2. Open DS9, 3. Follow...).",
    },
    {
      id: "JPH-03", topic: "DS9 & Quy trình thực hành", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Hai notebook được mở ở phần 'Aperture Photometry (photutils)' tên là gì?",
      opts: ["FITS_header.ipynb và WCS_check.ipynb", "DS9_tutorial.ipynb và Photutils_intro.ipynb", "Photom_Oneband.ipynb và Photom_allbands.ipynb", "GNz11_download.ipynb và GNz11_reduce.ipynb"],
      correct: 2,
      explain: "Slide liệt kê rõ 'Open notebooks: Photom_Oneband.ipynb, Photom_allbands.ipynb' — notebook thứ hai chính là bản mà dự án này đã dựng lại và chạy thật (GNz11_Photom_allbands.ipynb).",
      src: "JWST_photometry_part4.pdf slide 10 (Hands-on notebooks).",
    },
    {
      id: "JPH-04", topic: "DS9 & Quy trình thực hành", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Vì sao nên mở ảnh FITS bằng công cụ xem ảnh (DS9) trước khi chạy code đo trắc quang tự động?",
      opts: ["Vì photutils không đọc được file FITS trực tiếp", "Để phát hiện bằng mắt các vấn đề (nguồn lệch tâm, vật thể lạ gần nguồn, giá trị pixel bất thường) mà code tự động có thể bỏ sót hoặc đo sai mà không báo lỗi", "Vì DS9 tính luôn flux chính xác hơn photutils", "Vì JWST yêu cầu bắt buộc phải xem bằng DS9 trước khi xử lý"],
      correct: 1,
      explain: "Đây chính là bài học thực tế của dự án này: khi tự động hoá trắc quang cho F115W, công thức cho SNR~6 (có vẻ 'phát hiện được') nhưng xem ảnh bằng mắt lại không thấy nguồn nào — nếu không xem ảnh trước, rất dễ công bố nhầm một con số sai mà không biết.",
      src: "Liên hệ với phát hiện thật của dự án (GNz11_Photom_allbands.ipynb, band F115W).",
    },
    // --- Cong thuc Aperture Photometry (6) ---
    {
      id: "JPH-05", topic: "Công thức Aperture Photometry", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Công thức Flux trên slide 'Aperture photometry: photometry (photutils)' là gì?",
      opts: ["Flux = Sum(Flux_i − Median_Back)", "Flux = Max(Flux_i) − Median_Back", "Flux = Mean(Flux_i) × N_pix", "Flux = Sum(Flux_i) / N_pix"],
      correct: 0,
      explain: "Flux = Sum(Flux_i − Median_Back): tổng, trên mọi pixel i trong aperture, của (giá trị pixel trừ median nền) — đây là phép trừ nền rồi mới cộng dồn, không phải cộng trước rồi trừ nền một lần.",
      src: "JWST_photometry_part4.pdf slide 11.",
    },
    {
      id: "JPH-06", topic: "Công thức Aperture Photometry", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Công thức Error_Back trên cùng slide là gì?",
      opts: ["Error_Back = N_pix × σ_Back", "Error_Back = σ_Back / sqrt(N_pix)", "Error_Back = sqrt(N_pix) × σ_Back", "Error_Back = sqrt(N_pix × σ_Back)"],
      correct: 2,
      explain: "Error_Back = sqrt(N_pix) × σ_Back — sai số nền tăng theo căn bậc hai của số pixel trong aperture (nhiễu nền ở mỗi pixel cộng dồn kiểu ngẫu nhiên độc lập), nhân với độ lệch chuẩn nền σ_Back.",
      src: "JWST_photometry_part4.pdf slide 11.",
    },
    {
      id: "JPH-07", topic: "Công thức Aperture Photometry", level: 2, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Slide ghi rõ nhãn '(only background)' cho phần tính sai số. Điều này có nghĩa Error_Back KHÔNG bao gồm nguồn nhiễu nào?",
      opts: ["Nhiễu do bias/overscan của CCD", "Nhiễu do sai số centroid", "Nhiễu do aperture correction", "Nhiễu Poisson của chính nguồn sáng (photon shot noise từ nguồn) và nhiễu đọc máy (read noise)"],
      correct: 3,
      explain: "'Only background' nghĩa là công thức chỉ ước lượng phần sai số đến từ sự dao động ngẫu nhiên của NỀN TRỜI, không cộng thêm nhiễu Poisson của chính các photon nguồn phát ra hay nhiễu điện tử của detector — một sai số đầy đủ (full error budget) sẽ phải cộng thêm các thành phần này.",
      src: "JWST_photometry_part4.pdf slide 11 ('Error calculation (only background)').",
    },
    {
      id: "JPH-08", topic: "Công thức Aperture Photometry", level: 1, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Trong công thức Error_Back = sqrt(N_pix) × σ_Back, N_pix là gì?",
      opts: ["Tổng số pixel trong toàn bộ ảnh FITS", "Số pixel trong vùng annulus nền", "Số pixel (có thể là số phân số nếu dùng method='exact') nằm trong vùng aperture đo flux nguồn", "Số pixel bị loại bỏ vì giá trị NaN"],
      correct: 2,
      explain: "N_pix ở đây là diện tích (tính bằng pixel, có thể phân số với photutils method='exact') của APERTURE đo nguồn — không phải của annulus nền (annulus chỉ dùng để ước lượng σ_Back và Median_Back, không trực tiếp vào công thức sai số cuối).",
      src: "Suy từ công thức slide 11 + cách dùng photutils.aperture_photometry thật trong GNz11_Photom_allbands.ipynb.",
    },
    {
      id: "JPH-09", topic: "Công thức Aperture Photometry", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Nếu tăng bán kính aperture r_aper (giữ nguyên mật độ nền σ_Back), N_pix và do đó Error_Back sẽ:",
      opts: ["Tăng (vì N_pix = π r² tăng theo r², nên Error_Back=sqrt(N_pix)×σ_Back tăng theo r)", "Giảm", "Không đổi, vì Error_Back chỉ phụ thuộc σ_Back", "Giảm rồi tăng trở lại"],
      correct: 0,
      explain: "N_pix ∝ r² (diện tích hình tròn), nên sqrt(N_pix) ∝ r — mở rộng aperture luôn làm Error_Back tăng tuyến tính theo r, đây là lý do không nên chọn aperture lớn hơn mức cần thiết nếu chỉ muốn đo một nguồn điểm gọn.",
      src: "Hệ quả trực tiếp của công thức slide 11.",
    },
    {
      id: "JPH-10", topic: "Công thức Aperture Photometry", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "σ_Back trong công thức được ước lượng từ đâu, theo đúng code thật của khoá học (code2.txt/code3.txt, đã dựng lại trong GNz11_Photom_allbands.ipynb)?",
      opts: ["Độ lệch chuẩn của toàn bộ ảnh FITS", "Độ lệch chuẩn (np.std, KHÔNG sigma-clip) của các giá trị pixel nằm trong vùng background annulus quanh nguồn", "Độ lệch chuẩn của chính aperture đo nguồn", "Giá trị cố định lấy từ header FITS (ví dụ NOISE hoặc RMS keyword)"],
      correct: 1,
      explain: "Code gốc dùng CircularAnnulus (r_in=0.40″, r_out=0.80″), to_mask(method='center'), rồi np.std trên các pixel annulus đó (KHÔNG sigma-clip) — không phải độ lệch chuẩn toàn ảnh hay của chính aperture.",
      src: "code3.txt (đã dựng lại trong GNz11_Photom_allbands.ipynb Mục 2).",
    },
    // --- Background Annulus (5) ---
    {
      id: "JPH-11", topic: "Background Annulus", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Bán kính trong/ngoài (r_in/r_out) thật của background annulus dùng cho GNz11, theo code2.txt?",
      opts: ["0.35″ / 0.70″", "0.20″ / 0.35″", "0.40″ / 0.80″", "1.0″ / 1.5″"],
      correct: 2,
      explain: "r_in = 0.40″, r_out = 0.80″ — đây là số THẬT của khoá học (code2.txt), lớn hơn aperture đo nguồn (r_aper=0.35″) để không lẫn ánh sáng nguồn vào ước lượng nền.",
      src: "code2.txt (dòng r_in=0.40, r_out=0.80), dựng lại trong GNz11_Photom_allbands.ipynb.",
    },
    {
      id: "JPH-12", topic: "Background Annulus", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Vì sao dùng một VÀNH KHUYÊN (annulus) bao quanh nguồn để đo nền, thay vì chỉ đo một ô vuông/tròn nền ở góc ảnh?",
      opts: ["Vì annulus tính toán nhanh hơn nhiều so với một vùng nền cố định", "Vì annulus lấy mẫu nền NGAY SÁT nguồn (đối xứng quanh tâm), đại diện tốt hơn cho nền cục bộ tại đúng vị trí nguồn — tránh sai số nếu nền thay đổi (gradient) trên ảnh", "Vì photutils chỉ hỗ trợ annulus, không hỗ trợ vùng nền dạng khác", "Vì annulus luôn cho sai số nhỏ hơn bất kỳ phương pháp nào khác"],
      correct: 1,
      explain: "Nền trời/thiên hà lân cận có thể thay đổi (gradient) trên ảnh — lấy mẫu nền ngay quanh nguồn (annulus đồng tâm) đại diện đúng cho điều kiện nền TẠI vị trí đó hơn là một ô cố định ở góc ảnh, nơi điều kiện nền có thể khác.",
      src: "Khái niệm chuẩn trong trắc quang khẩu độ (xem thêm Module 03 + verify_detectors_optics_bank.py).",
    },
    {
      id: "JPH-13", topic: "Background Annulus", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Vì sao r_in (bán kính trong của annulus) phải LỚN HƠN r_aper (bán kính aperture đo nguồn), không được bằng hay nhỏ hơn?",
      opts: ["Để annulus không lấn vào vùng có ánh sáng thật của nguồn (PSF của nguồn vẫn còn một ít flux ngay ngoài r_aper) — nếu không, nền sẽ bị ước lượng cao hơn thực tế và flux nguồn bị trừ quá tay", "Để tính toán nhanh hơn", "Vì photutils báo lỗi nếu r_in ≤ r_aper", "Không có lý do vật lý, chỉ là quy ước tuỳ ý"],
      correct: 0,
      explain: "Nếu annulus lấn vào vùng còn sót ánh sáng nguồn (cánh PSF), Median_Back sẽ bị kéo lên cao hơn giá trị nền thật, khiến Flux=Sum(Flux_i−Median_Back) bị trừ quá nhiều — đánh giá thấp flux thật của nguồn.",
      src: "Suy luận vật lý từ công thức slide 11.",
    },
    {
      id: "JPH-14", topic: "Background Annulus", level: 1, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Trong code3.txt, dòng `annulus_data[annulus_data == 0] = np.nan` dùng để làm gì?",
      opts: ["Loại bỏ các pixel có giá trị khoa học thực sự bằng 0", "Đánh dấu các pixel NẰM NGOÀI vùng annulus (bị `.multiply()` nhân với trọng số 0) thành NaN, để không tính nhầm chúng vào thống kê nền", "Chuẩn hoá ảnh về thang 0-1", "Xoá toàn bộ nguồn khỏi ảnh"],
      correct: 1,
      explain: "`ApertureMask.multiply()` trả về một ảnh cắt (cutout) có cùng kích thước bounding-box, với các pixel ngoài annulus bị nhân trọng số 0 — gán chúng = NaN rồi lọc `mask>0` là cách code gốc tách đúng các pixel THUỘC annulus.",
      src: "code3.txt, dựng lại trong GNz11_Photom_allbands.ipynb Mục 2.",
    },
    {
      id: "JPH-15", topic: "Background Annulus", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Dự án này đã thực sự chạy công thức trên với ảnh F115W thật (JWST, GNz11) và thấy điều gì?",
      opts: ["F115W cho SNR hình thức ≈5.85-6 theo đúng công thức, NHƯNG khi xem ảnh cutout bằng mắt thì không thấy nguồn nào — nghi ngờ công thức 'chỉ tính nền' đã đánh giá thấp sai số thật (ảnh đã drizzle/resample có nhiễu tương quan giữa các pixel)", "F115W cho kết quả hoàn toàn khớp với các band khác, không có gì bất thường", "F115W không thể đo được vì file FITS bị hỏng", "F115W cho SNR âm, chứng tỏ công thức sai hoàn toàn"],
      correct: 0,
      explain: "Đây là phát hiện thật từ GNz11_Photom_allbands.ipynb: công thức 'only background' hình thức vẫn ra SNR≈6, nhưng xem ảnh thì F115W chỉ toàn nhiễu nền — một ví dụ cụ thể cho thấy vì sao luôn cần nhìn ảnh (DS9 hoặc matplotlib) trước khi tin một con số SNR.",
      src: "GNz11_Photom_allbands.ipynb, Mục 0 (F115W dropout check), chạy thật trên dữ liệu FITS thật.",
    },
    // --- Aperture Correction (5) ---
    {
      id: "JPH-16", topic: "Aperture Correction", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Hệ số hiệu chỉnh aperture (Aper Corr) ở r=0.35″ cho F444W, theo bảng Tacchella+23 trên slide, là bao nhiêu?",
      opts: ["1.10", "1.13", "1.15", "1.17"],
      correct: 3,
      explain: "Bảng trên slide: F115W=1.10, F150W=1.11, F200W=1.10, F277W=1.15, F356W=1.15, F444W=1.17 — hệ số tăng dần theo bước sóng, đúng xu hướng PSF loe rộng hơn ở bước sóng dài.",
      src: "JWST_photometry_part4.pdf slide 13-14 (Aper Corr table, Tacchella+23).",
    },
    {
      id: "JPH-17", topic: "Aperture Correction", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Vì sao cần một hệ số hiệu chỉnh KHÁC NHAU cho mỗi bộ lọc, dù dùng CÙNG MỘT bán kính aperture vật lý (0.35″) cho tất cả?",
      opts: ["Hệ số này hoàn toàn tuỳ ý, không có cơ sở vật lý", "Vì mỗi bộ lọc có độ nhạy lượng tử khác nhau", "Vì mỗi bộ lọc có pixel scale khác nhau trên chip", "Vì PSF (point spread function) của kính loe rộng hơn ở bước sóng dài hơn, nên cùng một aperture 0.35″ 'bắt' được tỉ lệ flux tổng khác nhau ở mỗi bộ lọc — bước sóng dài cần hệ số hiệu chỉnh lớn hơn để bù phần flux nằm ngoài aperture"],
      correct: 3,
      explain: "Kích thước nhiễu xạ của PSF (~1.22λ/D) tăng theo bước sóng λ — một aperture cố định 0.35″ sẽ bỏ sót phần flux ở 'cánh' PSF nhiều hơn khi λ dài, nên hệ số hiệu chỉnh (luôn ≥1) cũng phải lớn hơn (1.17 ở F444W so với 1.10-1.11 ở các band ngắn hơn).",
      src: "Hệ quả vật lý trực tiếp từ xu hướng tăng dần của bảng Aper Corr, cùng nguyên lý nhiễu xạ (θ∝λ/D) đã dùng ở Module 02.",
    },
    {
      id: "JPH-18", topic: "Aperture Correction", level: 3, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Dự án này phát hiện một ĐIỂM KHÔNG KHỚP giữa 2 nguồn tài liệu thật về hệ số Aper_corr của F115W. Đó là gì?",
      opts: ["Slide bài giảng (Part 4) cho F115W Aper_corr=1.10, nhưng mảng Aper_corr 9 phần tử trong code.txt của notebook GNz11 lại KHÔNG có F115W (chỉ từ F150W trở lên)", "Hai nguồn đều không nhắc tới F115W", "Slide cho F115W=1.17 còn code cho F115W=1.10", "Không có điểm không khớp nào, hai nguồn hoàn toàn giống nhau"],
      correct: 0,
      explain: "Bảng trên slide thực sự liệt kê F115W=1.10, nhưng mảng `Aper_corr = np.array([1.11, 1.10, ...])` trong code.txt của khoá học chỉ có 9 giá trị khớp với 9 filter F150W→F444W, không có F115W — hai tài liệu thật của cùng khoá học không khớp nhau ở đúng điểm này, được ghi lại trung thực thay vì chọn một bên rồi im lặng.",
      src: "So sánh JWST_photometry_part4.pdf slide 14 với code.txt (dùng trong GNz11_Photom_allbands.ipynb).",
    },
    {
      id: "JPH-19", topic: "Aperture Correction", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Flux thô đo được trong aperture (trước hiệu chỉnh) với Aper_corr=1.15 thì Flux SAU hiệu chỉnh sẽ:",
      opts: ["Giảm 15%", "Không đổi", "Tăng 15% (nhân với 1.15) — vì Aper_corr luôn ≥1, bù lại phần flux PSF nằm ngoài aperture", "Giảm 85%"],
      correct: 2,
      explain: "Aper_corr luôn ≥1 vì aperture hữu hạn luôn bỏ sót một phần flux ở cánh PSF; nhân flux đo được với 1.15 là BÙ THÊM (tăng) để ước lượng tổng flux 'đúng' của nguồn, không phải trừ bớt.",
      src: "Hệ quả trực tiếp của định nghĩa Aper Corr, slide 13-14.",
    },
    {
      id: "JPH-20", topic: "Aperture Correction", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Bảng Aper Corr trên slide áp dụng cho bán kính aperture cụ thể nào?",
      opts: ["r = 0.20″", "r = 1.0″", "r = 0.35″", "Không ghi rõ bán kính"],
      correct: 2,
      explain: "Slide ghi rõ tiêu đề cột là 'Aper Corr (r=0.35″)' — cùng bán kính 0.35″ đã dùng trong công thức Flux ở slide 11, nên bảng hệ số này CHỈ áp dụng đúng với r_aper=0.35″, đổi bán kính thì cần bảng hệ số khác.",
      src: "JWST_photometry_part4.pdf slide 13-14.",
    },
    // --- Thang do AB Magnitude (6) ---
    {
      id: "JPH-21", topic: "Thang đo AB Magnitude", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Thang đo AB magnitude được định nghĩa với điểm-không (zero point) bằng bao nhiêu Jansky?",
      opts: ["3631 Jy", "1000 Jy", "1 Jy", "10 Jy"],
      correct: 0,
      explain: "AB mag được định nghĩa sao cho một nguồn có f_ν = 3631 Jy (không đổi theo tần số) có AB mag = 0 ở mọi bộ lọc — khác hệ Vega (dùng sao Vega làm chuẩn, không phải một hằng số vật lý cố định).",
      src: "JWST_photometry_part4.pdf slide 15-16 ('zero point of 3631 Janskys').",
    },
    {
      id: "JPH-22", topic: "Thang đo AB Magnitude", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Flux F200W = 157±3 nJy của GNz11 tương ứng AB magnitude bao nhiêu (theo đúng bảng trên slide)?",
      opts: ["26.8", "26.1", "25.9", "26.0"],
      correct: 2,
      explain: "Bảng slide: F150W=26.8, F200W=25.9, F277W=26.1, F356W=26.1, F444W=26.0. Vậy F200W=25.9, không phải 26.1 (đó là F277W/F356W) — xác nhận lại bằng công thức: AB=-2.5log10(157e-9/3631)=25.91, khớp.",
      src: "JWST_photometry_part4.pdf slide 16; kiểm chứng bằng verify_part4_jwst_photometry_bank.py.",
    },
    {
      id: "JPH-23", topic: "Thang đo AB Magnitude", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Dùng công thức AB=−2.5log10(F_ν[Jy]/3631), một nguồn có F_ν=3631 nJy (= 3.631 μJy) có AB mag bao nhiêu?",
      opts: ["0", "22.5", "26.0", "−22.5"],
      correct: 1,
      explain: "Chú ý đơn vị: 3631 NANO-Jy = 3631×10⁻⁹ Jy, khác hẳn 3631 Jy (điểm-không, cho AB=0). AB=−2.5log10(3631×10⁻⁹/3631)=−2.5log10(10⁻⁹)=−2.5×(−9)=22.5 — ngược dấu với đáp án nếu nhầm công thức, đáp số đúng là +22.5. Đây là bẫy đơn vị thường gặp (nJy vs Jy) khi làm việc với flux JWST.",
      src: "Tính trực tiếp theo công thức slide 15-16.",
    },
    {
      id: "JPH-24", topic: "Thang đo AB Magnitude", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Nếu AB magnitude của một nguồn TĂNG thêm 5 (ví dụ từ AB=20 lên AB=25), flux của nó thay đổi thế nào?",
      opts: ["Tăng gấp 100 lần", "Giảm còn 1/100 (mờ hơn 100 lần) — giống hệt quy luật Pogson của hệ magnitude thông thường", "Giảm còn 1/5", "Không đổi, vì AB mag độc lập với flux"],
      correct: 1,
      explain: "AB magnitude vẫn tuân theo đúng thang logarit Pogson như magnitude thường (Δm=5 ↔ tỉ lệ flux=100), chỉ khác điểm-không tham chiếu (3631 Jy thay vì sao Vega) — đây chính là nội dung đã học ở Module 05 (phương trình Pogson), áp dụng y hệt cho hệ AB.",
      src: "Hệ quả toán học của định nghĩa AB mag; liên hệ Module 05 (Pogson equation).",
    },
    {
      id: "JPH-25", topic: "Thang đo AB Magnitude", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Theo slide, Magnitude AB được hiệu chuẩn dựa trên điều gì, KHÔNG dùng một ngôi sao tham chiếu (như Vega)?",
      opts: ["Khoảng cách 10 parsec", "Độ sáng của Mặt Trời", "Nhiệt độ hiệu dụng của sao Vega", "Các phép đo flux đã hiệu chuẩn tuyệt đối (spectral flux density tuyệt đối)"],
      correct: 3,
      explain: "Slide: 'The Magnitude AB is based on fluxes measurements that are calibrated in absolute units (spectral flux densities), and it is not using a reference (e.g. Vega)' — đây là khác biệt cốt lõi giữa hệ AB và hệ Vega magnitude truyền thống.",
      src: "JWST_photometry_part4.pdf slide 15.",
    },
    {
      id: "JPH-26", topic: "Thang đo AB Magnitude", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "F150W=68±3 nJy có AB mag=26.8 (slide), còn F277W=135±2 nJy có AB mag=26.1. F277W sáng hơn hay mờ hơn F150W, và chênh lệch AB mag có khớp hướng đó không?",
      opts: ["F277W mờ hơn (vì AB mag nhỏ hơn thì MỜ hơn)", "F277W sáng hơn gần gấp đôi flux (135 so với 68 nJy); AB mag NHỎ HƠN (26.1<26.8) đúng với quy luật 'sáng hơn → magnitude nhỏ hơn'", "Hai AB mag gần bằng nhau nên flux cũng phải gần bằng nhau — có mâu thuẫn trong bảng", "Không thể so sánh vì hai bộ lọc đo bước sóng khác nhau"],
      correct: 1,
      explain: "flux(F277W)/flux(F150W)=135/68≈1.99≈2× — khớp với Δmag=26.8−26.1=0.7, vì tỉ lệ flux=10^(0.7/2.5)=1.995≈2, đúng quy luật thang magnitude: sáng hơn ⇒ số magnitude NHỎ hơn.",
      src: "Đối chiếu trực tiếp 2 hàng trong bảng slide 16, kiểm chứng bằng verify_part4_jwst_photometry_bank.py.",
    },
    // --- UV Luminosity & M_UV (5) ---
    {
      id: "JPH-27", topic: "UV Luminosity & M_UV", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Công thức tính độ trưng (luminosity) UV trên slide là gì?",
      opts: ["L_ν = F_ν × 4π D_L² × (1+z)", "L_ν = F_ν / (4π D_L²)", "L_ν = F_ν × 4π D_L² / (1+z)", "L_ν = F_ν × D_L²"],
      correct: 2,
      explain: "L_ν = F_ν·4πD_L²/(1+z) — có thêm hệ số 1/(1+z) so với công thức luminosity-distance 'thuần' (F=L/4πD_L²), đây chính là hiệu chỉnh K-correction cho luminosity DẠNG TẦN SỐ (L_ν, không phải L bolometric) ở độ dịch chuyển đỏ z.",
      src: "JWST_photometry_part4.pdf slide 20.",
    },
    {
      id: "JPH-28", topic: "UV Luminosity & M_UV", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Dùng Planck18, khoảng cách độ trưng (luminosity distance) D_L tại z=10.603 (độ dịch chuyển đỏ GNz11 theo JWST/NIRSpec) là khoảng bao nhiêu?",
      opts: ["11.3 Gpc", "9.76 Gpc (đây là khoảng cách ĐỒNG CHUYỂN comoving, không phải D_L)", "113 Gpc", "1130 Gpc"],
      correct: 2,
      explain: "D_L(z=10.603, Planck18) ≈ 113.3 Gpc — một con số rất lớn vì ở z cao, D_L=(1+z)×D_comoving, và (1+z)≈11.6 lần khoảng cách đồng chuyển D_C≈9.76 Gpc.",
      src: "astropy.cosmology.Planck18, tính trực tiếp; cùng cách dùng đã có trong GNz11_Photom_allbands.ipynb.",
    },
    {
      id: "JPH-29", topic: "UV Luminosity & M_UV", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Công thức tính độ trưng tuyệt đối (absolute magnitude) M trên slide là gì?",
      opts: ["M = m − 5log10(D_L/10pc)", "M = m + 5log10(D_L/10pc)", "M = m × 5log10(D_L/10pc)", "M = m − 2.5log10(D_L/10pc)"],
      correct: 0,
      explain: "M = m − 5log10(D_L/10pc), với lưu ý thêm trên slide: dùng m 'intrinsic' đã K-correction, m_intrinsic = m + 2.5log10(1+z), trước khi áp công thức này.",
      src: "JWST_photometry_part4.pdf slide 20.",
    },
    {
      id: "JPH-30", topic: "UV Luminosity & M_UV", level: 3, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "(Đã sửa 12/2026: bài này trước dùng nhầm F200W.) Dùng AB mag F182M=26.0 (band gần nhất THẬT SỰ với rest-frame 1600Å ở z=10.603 — xác nhận qua code4.txt của dự án, không phải F200W) cùng 2 công thức ở JPH-27/JPH-29, M_UV của GNz11 ra khoảng bao nhiêu?",
      opts: ["M_UV ≈ −30", "M_UV ≈ −15", "M_UV ≈ 0 (một thiên hà rất mờ)", "M_UV ≈ −21.65"],
      correct: 3,
      explain: "m_intrinsic=26.0+2.5log10(11.603)≈28.66; M_UV=28.66−5log10(D_L/10pc) với D_L≈113.3Gpc → M_UV≈−21.65 — khớp gần đúng với code4.txt chạy thật trên dữ liệu FITS (−21.649). F182M (pivot 1.845µm) mới là band gần nhất với 1600Å×(1+z)=1.857µm, không phải F200W (1.990µm) — dùng nhầm F200W từng cho M_UV≈−21.7 (vẫn gần đúng vì 2 band không quá xa nhau) NHƯNG làm hỏng hẳn phép tính SFR ở JPH-34 (chênh ~3 bậc độ lớn thay vì ~2-5 lần).",
      src: "Tính trực tiếp 2 công thức slide 20 với số liệu thật (F182M, code4.txt); kiểm chứng bằng verify_part4_jwst_photometry_bank.py (2 cách độc lập, khớp tới 0.02 mag).",
    },
    {
      id: "JPH-31", topic: "UV Luminosity & M_UV", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Vì sao công thức M = m − 5log10(D_L/10pc) cần dùng m 'intrinsic' (đã cộng thêm 2.5log10(1+z)) chứ không dùng trực tiếp m quan sát được (AB mag đo trên ảnh)?",
      opts: ["Vì phải bù lại hiệu ứng giãn nở băng tần (bandwidth compression) và dịch chuyển bước sóng do dịch chuyển đỏ — photon bị 'pha loãng' theo tần số khi quan sát một nguồn ở xa với z lớn (K-correction)", "Vì AB mag đo được luôn có lỗi hệ thống cần sửa", "Để đổi đơn vị từ nJy sang Jy", "Đây chỉ là quy ước tuỳ ý, không có ý nghĩa vật lý"],
      correct: 0,
      explain: "Đây chính là K-correction: khi so sánh độ sáng NỘI TẠI (rest-frame) của các nguồn ở các z khác nhau, cần hiệu chỉnh cho việc quan sát ở z lớn 'nén' phổ tần số (và flux trên mỗi đơn vị tần số quan sát khác với rest-frame) — hệ số (1+z) trong cả 2 công thức L_ν và M đều phục vụ chính xác mục đích này.",
      src: "Khái niệm chuẩn trong vũ trụ học quan sát, liên hệ trực tiếp 2 công thức slide 20.",
    },
    // --- Star Formation Rate (4) ---
    {
      id: "JPH-32", topic: "Star Formation Rate (SFR)", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Theo slide, bức xạ UV của một thiên hà chủ yếu đến từ loại sao nào, và cho biết thông tin gì về lịch sử hình thành sao?",
      opts: ["Sao lùn trắng; tuổi thiên hà", "Sao lùn đỏ; tổng khối lượng sao", "Sao neutron; từ trường thiên hà", "Sao khối lượng lớn loại OB; tốc độ hình thành sao trong ~100 triệu năm gần nhất"],
      correct: 3,
      explain: "Slide: 'UV emission is dominated by the emission of massive OB stars, and could be used to trace the star-formation rate of galaxies over the last 100Myr' — vì sao OB có tuổi thọ ngắn (vài-vài chục triệu năm), UV hiện tại phản ánh SFR GẦN ĐÂY, không phải SFR tích luỹ suốt lịch sử thiên hà.",
      src: "JWST_photometry_part4.pdf slide 21.",
    },
    {
      id: "JPH-33", topic: "Star Formation Rate (SFR)", level: 2, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Công thức Theios+19 (constant SFH 100Myr, 0.1 Z☉) trên slide có dạng nào?",
      opts: ["SFR(UV) = 1.0×10⁻⁴⁶ λ L_UV(λ)", "log(SFR(UV)) = log(L_UV(λ)) − 43.46", "SFR(UV) = 4.3×10⁻⁴⁷ λ L_UV(λ)", "log(SFR(UV)) = L_UV(λ) / 43.46"],
      correct: 1,
      explain: "Đây là công thức DẠNG LOG, khác 3 công thức Calzetti+13 ở trên (dạng tuyến tính nhân trực tiếp). log(SFR)=log(L_UV)−43.46 tương đương SFR=L_UV×10⁻⁴³·⁴⁶.",
      src: "JWST_photometry_part4.pdf slide 21 (Theios+19).",
    },
    {
      id: "JPH-34", topic: "Star Formation Rate (SFR)", level: 3, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "(Đã sửa 12/2026.) Áp dụng công thức Theios+19 cho UV_Lum_lambda≈3.72×10⁴⁴ erg/s (tính đúng từ F182M qua chuỗi đổi đơn vị thật của code4.txt, GNz11), SFR ra khoảng bao nhiêu, và so với con số Tacchella+23 nêu ở slide 6 (~30 M☉/yr) thì sao?",
      opts: ["SFR≈12.9 M☉/yr — cùng bậc độ lớn với ~30 M☉/yr (chênh lệch ~2.3 lần, bình thường giữa các công thức hiệu chuẩn UV→SFR khác nhau)", "SFR≈3000 M☉/yr — lớn hơn nhiều so với 30", "SFR≈0.03 M☉/yr — nhỏ hơn nhiều so với 30", "SFR đúng bằng 30.0 M☉/yr, khớp tuyệt đối"],
      correct: 0,
      explain: "10^(log10(3.72e44)−43.46)≈12.9 M☉/yr — cùng bậc độ lớn (factor ~2.3) với giá trị Tacchella+23 công bố, một mức chênh lệch bình thường giữa các công thức hiệu chuẩn UV→SFR khác nhau (kim loại, lịch sử hình thành sao giả định khác nhau) — KHÔNG phải dấu hiệu tính sai.",
      src: "Tính trực tiếp theo code4.txt; kiểm chứng verify_part4_jwst_photometry_bank.py. Xem JPH-E9 để biết 3 công thức Calzetti+13 cũng cho kết quả hợp lý khi dùng đúng F182M + chuỗi đổi của code4.txt.",
    },
    {
      id: "JPH-35", topic: "Star Formation Rate (SFR)", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Vì sao công thức SFR(UV) ứng với 'Constant SFH over 2Myr' có hệ số nhân (1.0×10⁻⁴⁶) LỚN HƠN công thức ứng với 'Constant SFH over 100Myr' (3.0×10⁻⁴⁷), dù cùng một L_UV đầu vào?",
      opts: ["Đây là lỗi in ấn trên slide, hai hệ số phải bằng nhau", "Giả định thời gian hình thành sao càng NGẮN thì cùng một mức UV-luminosity hiện tại tương ứng với SFR tức thời cao hơn (vì quần thể sao trẻ, khối lượng thấp hơn chưa kịp tích luỹ, phát sáng UV 'hiệu quả' hơn trên mỗi đơn vị SFR cũ)", "Vì đơn vị λ khác nhau giữa 3 công thức", "Không có lý do, 3 hệ số này hoàn toàn độc lập với ý nghĩa vật lý của timescale"],
      correct: 1,
      explain: "Đây là tính chất đã biết của các công thức calibrate SFR-UV: giả định lịch sử hình thành sao càng ngắn (2 Myr so với 100 Myr), hệ số chuyển đổi L_UV→SFR càng lớn, vì quần thể sao trẻ cần ít khối lượng tích luỹ hơn để đạt cùng độ trưng UV — đã xác nhận bằng số ở JPH-E9: 100Myr→17.8, 10Myr→25.6, 2Myr→59.5 M☉/yr, đúng thứ tự tăng dần.",
      src: "JWST_photometry_part4.pdf slide 21; diễn giải khái niệm, không gắn với phép tính số cụ thể.",
    },
    // --- GNz11 case study (5) ---
    {
      id: "JPH-36", topic: "GNz11: nghiên cứu điển hình", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "GNz11 được HST phát hiện và ước tính redshift ban đầu là bao nhiêu (Oesch+16)?",
      opts: ["z ≈ 10.6", "z ≈ 11.1", "z ≈ 7.0", "z ≈ 13.2"],
      correct: 1,
      explain: "Slide: 'Photometry and Slitless spectroscopy suggest a redshift of 11.1' (Oesch+16, HST) — ước tính ban đầu từ trắc quang + quang phổ 'slitless', trước khi JWST/NIRSpec tinh chỉnh lại thành z≈10.6.",
      src: "JWST_photometry_part4.pdf slide 5-6 (Oesch+16).",
    },
    {
      id: "JPH-37", topic: "GNz11: nghiên cứu điển hình", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "JWST/NIRSpec sau đó xác nhận redshift của GNz11 là bao nhiêu (Tacchella+23)?",
      opts: ["z ≈ 10.6", "z ≈ 11.1 (không đổi so với HST)", "z ≈ 9.8", "z ≈ 12.0"],
      correct: 0,
      explain: "Slide: 'NIRSpec spectroscopy confirm a redshift of 10.6 (a bit lower than the previous estimates from HST)' — quang phổ phân giải cao của JWST (không phải 'slitless') tinh chỉnh lại ước tính ban đầu, một ví dụ thực tế rất rõ cho việc quang phổ > trắc quang về độ chính xác redshift.",
      src: "JWST_photometry_part4.pdf slide 3-4, 7-8 (Tacchella+23).",
    },
    {
      id: "JPH-38", topic: "GNz11: nghiên cứu điển hình", level: 2, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Theo Tacchella+23 (NIRCam imaging), GNz11 được mô tả có các đặc điểm nào?",
      opts: ["Thiên hà lớn, khuếch tán, SFR thấp", "Không đo được khối lượng hay SFR", "Thiên hà không có sao, chỉ có khí", "Thiên hà compact (gọn), khối lượng sao log(M*/M☉)~9, SFR~30 M☉/năm"],
      correct: 3,
      explain: "Slide: 'Compact galaxy, Massive galaxy (logM*[Msun]~9), High star formation rates (SFR~30 Msun/yr)' — một thiên hà nhỏ gọn nhưng đã tích luỹ khối lượng sao đáng kể và đang hình thành sao rất tích cực, chỉ ~400 triệu năm sau Big Bang.",
      src: "JWST_photometry_part4.pdf slide 3-4 (Tacchella+23).",
    },
    {
      id: "JPH-39", topic: "GNz11: nghiên cứu điển hình", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Dùng Planck18, tuổi vũ trụ tại z=10.603 (ước tính JWST) là khoảng bao nhiêu — có khớp với mô tả 'khoảng 500 triệu năm sau Big Bang' trên slide không?",
      opts: ["≈1.4 tỷ năm — không khớp, chênh lệch rất lớn", "≈4.35 tỷ năm — không khớp", "≈435 triệu năm — cùng bậc độ lớn với '~500 triệu năm', khớp hợp lý trong phạm vi làm tròn của một slide tổng quan", "≈43.5 triệu năm — nhỏ hơn nhiều so với mô tả trên slide"],
      correct: 2,
      explain: "age(z=10.603, Planck18)≈435 Myr (tại z=11.1 ước tính ban đầu của HST, age≈408 Myr) — cả hai đều cùng bậc độ lớn với mô tả làm tròn '~500 Myr after the Big Bang' trên slide, không phải một con số chính xác tuyệt đối mà chỉ là ước lượng tổng quan.",
      src: "astropy.cosmology.Planck18, tính trực tiếp; kiểm chứng verify_part4_jwst_photometry_bank.py.",
    },
    {
      id: "JPH-40", topic: "GNz11: nghiên cứu điển hình", level: 1, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Quang phổ MIRI (mid-IR) của JWST phát hiện thêm điều gì ở GNz11, theo Álvarez-Márquez+25?",
      opts: ["Không phát hiện thêm gì mới", "Một hệ hành tinh quay quanh GNz11", "Bằng chứng GNz11 là một chuẩn tinh (quasar), không phải thiên hà hình thành sao", "Một vạch phát xạ quang học sáng (bright optical emission line)"],
      correct: 3,
      explain: "Slide: 'MID-IR MIRI spectroscopy detected the bright optical emission line' (Álvarez-Márquez+25) — cùng tác giả của chính bộ slide này, một ví dụ cho thấy quang phổ hồng ngoại trung (MIRI) có thể bắt được các vạch phát xạ mà ở độ dịch chuyển đỏ cao đã bị dịch ra khỏi dải quang học/gần-hồng-ngoại quan sát trực tiếp.",
      src: "JWST_photometry_part4.pdf slide 7-8 (Álvarez-Márquez+25).",
    },
  ],

  essay: [
    {
      id: "JPH-E1", topic: "Công thức Aperture Photometry", level: 2, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Viết lại 2 công thức của slide 11 (Flux và Error_Back) bằng lời, giải thích Ý NGHĨA của từng ký hiệu (Flux_i, Median_Back, N_pix, σ_Back), và cho biết công thức Error_Back bỏ sót loại nhiễu nào so với một ngân sách sai số (error budget) đầy đủ.",
      sol: "Flux = Sum(Flux_i − Median_Back): với mỗi pixel i nằm trong aperture đo nguồn, lấy giá trị pixel đó (Flux_i) trừ đi giá trị nền trung vị (Median_Back, ước lượng từ annulus quanh nguồn), rồi CỘNG DỒN (Sum) toàn bộ các giá trị đã trừ nền đó lại — đây là flux đã trừ nền (background-subtracted) của nguồn.\nError_Back = sqrt(N_pix) × σ_Back: N_pix là số pixel (có thể phân số nếu dùng method='exact') trong aperture đo nguồn; σ_Back là độ lệch chuẩn của các giá trị pixel trong annulus nền. Vì mỗi pixel đóng góp một lượng nhiễu nền ~σ_Back độc lập ngẫu nhiên, tổng nhiễu trên N_pix pixel độc lập cộng theo kiểu căn-bậc-hai (sqrt(N)), không phải cộng tuyến tính.\nBỎ SÓT: nhãn '(only background)' trên chính slide đã tự nói rõ — công thức này KHÔNG cộng thêm (a) nhiễu Poisson của chính các photon nguồn phát ra (shot noise, tăng theo sqrt(flux nguồn)), (b) nhiễu đọc (read noise) của detector, (c) sai số của chính Median_Back nếu annulus có ít pixel. Một ngân sách sai số đầy đủ cần cộng các thành phần này theo kiểu tổng bình phương (quadrature).",
      src: "JWST_photometry_part4.pdf slide 11; đối chiếu với cách dùng photutils.aperture_photometry thật trong GNz11_Photom_allbands.ipynb.",
    },
    {
      id: "JPH-E2", topic: "Background Annulus", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Giải thích quy trình đo nền bằng annulus theo đúng code3.txt (to_mask, multiply, gán NaN, lọc mask>0, np.nanmedian/np.std KHÔNG sigma-clip) — vì sao KHÔNG sigma-clip lại là một lựa chọn hợp lý (không phải thiếu sót) trong bối cảnh một annulus hẹp quanh MỘT nguồn đơn lẻ?",
      sol: "Quy trình: (1) tạo CircularAnnulus(r_in=0.40″, r_out=0.80″) quanh centroid nguồn; (2) `to_mask(method='center')` tạo mặt nạ nhị phân (pixel có tâm nằm trong annulus = 1, ngoài = 0); (3) `.multiply(Images[i])` nhân ảnh gốc với mặt nạ, trả về một ảnh cắt (cutout) cùng kích thước bounding-box của annulus, các pixel ngoài annulus = 0; (4) gán các pixel =0 đó thành NaN (để không lẫn với giá trị khoa học thật bằng 0); (5) lọc theo `mask>0` để chỉ giữ đúng các pixel annulus; (6) `np.nanmedian`/`np.std` tính nền.\nVì sao không sigma-clip vẫn hợp lý: sigma-clipping chủ yếu hữu ích khi vùng nền có khả năng lẫn các nguồn sáng khác (sao/thiên hà lạ) cần loại bỏ qua các lần lặp cắt-ngưỡng. Với một annulus HẸP (0.40-0.80″, diện tích nhỏ) quanh một nguồn đơn lẻ đã biết toạ độ chính xác, khả năng lẫn nguồn lạ thấp hơn nhiều so với một vùng nền lớn tổng quát — dùng median (đã tự nhiên kháng nhiễu/outlier tốt hơn mean) cộng với diện tích nhỏ có thể đủ, và việc bỏ sigma-clip giúp quy trình đơn giản, dễ tái lập hơn mà không nhất thiết làm sai kết quả đáng kể ở quy mô annulus này.",
      src: "code3.txt (đã dựng lại trong GNz11_Photom_allbands.ipynb Mục 2); suy luận bổ sung không có trong code gốc.",
    },
    {
      id: "JPH-E3", topic: "Background Annulus", level: 3, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Dự án này đã chạy công thức trắc quang thật (annulus 0.40″-0.80″, nền không sigma-clip) trên cả 9 band GNz11 có Aper_corr VÀ band F115W không có trong danh sách đó. Tổng hợp lại: kết quả Flux_back_corr (sau hiệu chỉnh Aper_corr) so với bảng Tacchella+23 trên slide như thế nào, và F115W cho thấy điều gì đặc biệt?",
      sol: "So khớp với bảng slide (đơn vị nJy, Flux×1000 từ µJy): F150W tính được ≈68.3 (slide 68±3) — khớp; F200W≈157.3 (slide 157±3) — khớp gần như chính xác; F277W≈135.2 (slide 135±2) — khớp; F356W≈131.1 (slide 131±2) — khớp; F444W≈141.2 (slide 141±2) — khớp. Cả 5 band đều nằm trong (hoặc rất sát) khoảng sai số công bố — một xác nhận độc lập mạnh rằng quy trình trắc quang (aperture 0.35″, annulus 0.40″-0.80″, nền không sigma-clip, Aper_corr Tacchella+23) đã được dựng lại ĐÚNG.\nF115W: công thức hình thức cho SNR≈5.85-6, NHƯNG xem ảnh cutout bằng mắt thì KHÔNG thấy nguồn — flux đo được (~0.0137-0.0146 µJy) cũng nhỏ hơn 7-10 lần so với các band khác (~0.11-0.15 µJy). Đây chính xác là dấu hiệu Lyman-break/dropout kỳ vọng ở z=10.603 (Ly-α quan sát dịch tới ~1.41 µm, F115W tâm ở 1.15 µm nằm hoàn toàn phía xanh ngưỡng đó) — nhưng con số SNR~6 không nên đọc là 'phát hiện thật', vì công thức 'chỉ tính nhiễu nền' có thể đánh giá thấp sai số thật trên ảnh đã qua resample/drizzle (nhiễu tương quan giữa các pixel).",
      src: "GNz11_Photom_allbands.ipynb (chạy thật, Mục 0 và Mục 2), đối chiếu JWST_photometry_part4.pdf slide 16.",
    },
    {
      id: "JPH-E4", topic: "Aperture Correction", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Vẽ (bằng lời) xu hướng của bảng Aper Corr theo bước sóng và giải thích xu hướng đó bằng nguyên lý nhiễu xạ đã học ở Module 02 (θ≈1.22λ/D).",
      sol: "Xu hướng từ bảng slide: F115W=1.10, F150W=1.11, F200W=1.10, F277W=1.15, F356W=1.15, F444W=1.17 — nhìn chung TĂNG DẦN theo bước sóng (với một vài dao động nhỏ ở các band ngắn, có thể do chi tiết hình dạng PSF thực tế khác biệt với mô hình nhiễu xạ lý tưởng đơn giản).\nGiải thích: kích thước góc của đĩa nhiễu xạ trung tâm (và các vành nhiễu xạ quanh nó) của PSF tỉ lệ thuận với λ/D (công thức Rayleigh θ≈1.22λ/D, D ở đây là đường kính JWST cố định ~6.5m). Bước sóng dài hơn (F444W, 4.44µm) cho PSF loe rộng hơn bước sóng ngắn (F115W, 1.15µm) dù CÙNG một kính. Với một aperture đo flux có bán kính VẬT LÝ cố định (0.35″ cho mọi band), một PSF rộng hơn sẽ có tỉ lệ phần trăm flux lọt RA NGOÀI aperture đó lớn hơn — nên cần hệ số hiệu chỉnh (nhân bù) lớn hơn để ước lượng đúng tổng flux của nguồn.",
      src: "JWST_photometry_part4.pdf slide 13-14; liên hệ công thức Rayleigh đã học ở Module 02 (θ≈1.22λ/D).",
    },
    {
      id: "JPH-E5", topic: "Thang đo AB Magnitude", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Chứng minh bằng công thức rằng hệ magnitude AB tuân theo đúng quy luật Pogson (Δm=2.5log10(tỉ lệ flux)) giống hệ magnitude Vega truyền thống, dù điểm-không khác nhau.",
      sol: "AB mag định nghĩa: m_AB = −2.5log10(F_ν/3631 Jy).\nVới hai nguồn có flux F1, F2: m1−m2 = −2.5log10(F1/3631) − (−2.5log10(F2/3631)) = −2.5[log10(F1/3631) − log10(F2/3631)] = −2.5log10(F1/F2).\nHằng số điểm-không (3631 Jy) đã TỰ TRIỆT TIÊU khi lấy hiệu hai magnitude — đây chính là lý do công thức hiệu magnitude Δm=m1−m2=−2.5log10(F1/F2) giống hệt dạng Pogson ở Module 05, bất kể hệ quy chiếu (AB hay Vega) dùng điểm-không gì, MIỄN LÀ cùng một hệ cho cả hai nguồn đang so sánh.",
      src: "Suy luận toán học trực tiếp từ định nghĩa AB mag (slide 15-16) + công thức Pogson đã có ở Module 05.",
    },
    {
      id: "JPH-E6", topic: "Aperture Correction", level: 3, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Hai tài liệu thật của cùng khoá học (slide Part 4 và code.txt của notebook GNz11) không khớp nhau về việc F115W có hay không có hệ số Aper_corr. Nếu bạn phải viết báo cáo dùng số liệu F115W, bạn sẽ xử lý điểm không khớp này thế nào, và vì sao?",
      sol: "Cách xử lý đề xuất: (1) Nêu RÕ cả hai nguồn và sự không khớp, không lặng lẽ chọn một bên — đây là nguyên tắc 'flag, don't silently fix' đã áp dụng xuyên suốt site này. (2) Vì F115W đã được xác nhận (bằng mắt, qua ảnh cutout thật) là một band KHÔNG CÓ NGUỒN THẬT (dropout) ở độ tin cậy cao, việc có hay không một hệ số Aper_corr=1.10 cho F115W không làm thay đổi kết luận khoa học chính (GNz11 không phát hiện được ở F115W) — nên với MỤC ĐÍCH cụ thể này, điểm không khớp không quan trọng.\n(3) Nếu cần dùng F115W cho một mục đích khác (ví dụ đặt giới hạn trên/upper limit chính xác), nên ưu tiên số liệu từ chính bài báo gốc Tacchella+23 (được trích dẫn là nguồn của cả hai bảng) thay vì suy luận từ slide hay code thứ cấp, vì cả hai đều chỉ là bản tóm tắt/trích dẫn lại, không phải nguồn chính.",
      src: "Tổng hợp phát hiện thật của dự án (so sánh JWST_photometry_part4.pdf slide 14 với code.txt).",
    },
    {
      id: "JPH-E7", topic: "UV Luminosity & M_UV", level: 3, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "(Đã sửa 12/2026: bài này trước dùng nhầm F200W.) Trình bày từng bước phép tính M_UV của GNz11 từ F182M (AB=26.0, band gần nhất THẬT SỰ với rest-frame 1600Å theo code4.txt), dùng 2 công thức của slide 20, nêu rõ con số D_L dùng và giả định cosmology.",
      sol: "Bước 1 (cosmology & D_L): dùng Planck18 (astropy.cosmology), tại z=10.603: D_L≈113.3 Gpc = 113.3×10⁹ pc.\nBước 2 (K-correction cho magnitude): m_intrinsic = m + 2.5log10(1+z) = 26.0 + 2.5log10(11.603) = 26.0 + 2.661 = 28.661.\nBước 3 (áp công thức M=m−5log10(D_L/10pc)): D_L/10pc = 113.3×10⁹/10 = 1.133×10¹⁰; log10(1.133×10¹⁰)=10.054; 5×10.054=50.27.\nBước 4: M_UV = 28.661 − 50.27 = −21.61, gần với code4.txt chạy thật trên dữ liệu FITS (−21.649; chênh lệch nhỏ do làm tròn AB mag về 1 chữ số ở đây).\nKết luận: M_UV ≈ −21.65 — kiểm chứng chéo bằng cách tính trực tiếp từ L_ν (≈1.984×10²⁹ erg/s/Hz) và công thức M=−2.5log10(L_ν)+51.60 (hệ AB chuẩn) cho M_UV≈−21.65, khớp nhau trong phạm vi 0.02 mag.\nVì sao F182M chứ không phải F200W: ở z=10.603, 1600Å nghỉ quan sát ở 1600×11.603=1.857µm — pivot F182M (1.845µm) gần giá trị đó hơn nhiều so với F200W (1.990µm).",
      src: "JWST_photometry_part4.pdf slide 20; tính bằng astropy.cosmology.Planck18 + code4.txt, kiểm chứng verify_part4_jwst_photometry_bank.py.",
    },
    {
      id: "JPH-E8", topic: "GNz11: nghiên cứu điển hình", level: 2, origin: "goc", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "Tóm tắt lại 'lịch sử phát hiện' của GNz11 qua 3 giai đoạn trên slide (HST/Oesch+16, JWST NIRCam+NIRSpec/Tacchella+23, JWST MIRI/Álvarez-Márquez+25), nêu rõ mỗi giai đoạn ĐÓNG GÓP thông tin gì mới.",
      sol: "Giai đoạn 1 (HST, Oesch+16): phát hiện ban đầu bằng trắc quang cận-hồng-ngoại (photometric detection) + quang phổ 'slitless' (độ phân giải phổ thấp) — ước tính redshift SƠ BỘ z≈11.1, xác lập GNz11 là ứng viên thiên hà xa nhất từng biết tại thời điểm đó.\nGiai đoạn 2 (JWST NIRCam+NIRSpec, Tacchella+23): NIRCam xác nhận lại phát hiện qua 9 bộ lọc (1.15-4.44µm), đo được kích thước (compact), khối lượng sao (log M*~9), SFR (~30 M☉/yr); NIRSpec (quang phổ độ phân giải cao, không phải slitless) TINH CHỈNH lại redshift xuống z≈10.6 — chính xác hơn ước tính ban đầu của HST.\nGiai đoạn 3 (JWST MIRI, Álvarez-Márquez+25): quang phổ hồng ngoại trung phát hiện thêm một vạch phát xạ quang học sáng (bright optical emission line) — mở rộng hiểu biết sang vùng phổ mà ở z cao đã dịch chuyển ra khỏi dải NIRCam/NIRSpec có thể quan sát trực tiếp, cho thấy việc kết hợp nhiều thiết bị/kênh phổ của JWST bổ sung thông tin cho nhau theo thời gian.",
      src: "JWST_photometry_part4.pdf slide 1-8 (Oesch+16, Tacchella+23, Álvarez-Márquez+25).",
    },
    {
      id: "JPH-E9", topic: "Star Formation Rate (SFR)", level: 3, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "(Đã GIẢI QUYẾT 12/2026 — câu chuyện thật, 2 giai đoạn, đọc cả hai) Thử áp dụng công thức Calzetti+13 đầu tiên trên slide (SFR(UV)=3.0×10⁻⁴⁷ λ L_UV(λ), 100Myr) cho GNz11 bằng số liệu thật, và cho biết kết quả có khớp với '~30 M☉/yr' (Tacchella+23) mà slide dùng làm mốc so sánh hay không.",
      sol: "GIAI ĐOẠN 1 (bản trước, SAI): dùng F200W làm proxy 1600Å và đoán λL_λ≡νL_ν≈3.89×10⁴⁴ erg/s (từ L_ν(F200W)≈2.08×10²⁹ erg/s/Hz). SFR = 3.0×10⁻⁴⁷ × 3.89×10⁴⁴ ≈ 0.0117 M☉/yr — chênh ~2500 lần so với 30. Kết luận SAI khi đó: 'chưa xác minh được, có thể slide ghi lệch số mũ'.\n\nGIAI ĐOẠN 2 (12/2026, ĐÃ SỬA bằng code4.txt — code thực hành thật tiếp theo của giảng viên): code4.txt cho biết 2 điều quan trọng bản trước đoán sai — (a) phải dùng F182M (pivot 1.845µm), không phải F200W (1.990µm), vì 1600Å×(1+z)=1.857µm gần F182M hơn hẳn; (b) chuỗi đổi đơn vị L_ν→'L_UV(λ)' không phải đồng nhất thức νL_ν đơn giản, mà theo đúng code: UV_Lum_lambda = L_ν × c[km/s]×10¹³/1600 ≈ 3.72×10⁴⁴ erg/s (một con số gần nhưng KHÔNG giống hệt νL_ν). Thay vào công thức: SFR = 3.0×10⁻⁴⁷ × 1600 × 3.72×10⁴⁴ ≈ 17.8 M☉/yr — so với 30 chỉ chênh ~1.7 lần, HOÀN TOÀN bình thường giữa các hiệu chỉnh SFR khác nhau. 2 mốc thời gian Calzetti+13 còn lại: 10Myr→25.6, 2Myr→59.5 M☉/yr; Theios+19→12.9 M☉/yr — cả 4 công thức giờ đều hợp lý.\n\nBÀI HỌC quan trọng hơn cả con số: lần đầu, trang này đã làm ĐÚNG theo quy tắc của dự án (gắn cờ thay vì đoán bừa một số mũ 'đã sửa') — nhưng gắn cờ nhầm chỗ, vì chưa có đủ thông tin (chưa có code4.txt) để biết lỗi thật nằm ở đâu. Khi có thêm bằng chứng thật (code4.txt), phải QUAY LẠI sửa cả kết luận lẫn lời giải thích, không giữ nguyên cờ cũ chỉ vì đã công bố trước đó.",
      src: "Giai đoạn 1: tự kiểm chứng công thức slide 21 bằng số liệu GNz11 (F200W, phân tích bổ sung, hoá ra sai). Giai đoạn 2: code4.txt (code thật của giảng viên, F182M) + verify_part4_jwst_photometry_bank.py.",
    },
    {
      id: "JPH-E10", topic: "DS9 & Quy trình thực hành", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "So sánh vai trò của DS9 (xem ảnh) với vai trò của Jupyter/photutils (đo định lượng) trong một quy trình trắc quang hoàn chỉnh — vì sao thiếu MỘT TRONG HAI bước này đều có thể dẫn tới kết luận sai?",
      sol: "DS9 (xem ảnh): cho phép phát hiện NHANH bằng mắt các vấn đề định tính — nguồn có thật không, có bị lệch tâm, có vật thể lạ/sao chồng lấp gần nguồn, ảnh có artefact (cosmic ray, bad pixel, vệt vệ tinh) hay không. Đây là bước 'sanity check' trước khi tin bất kỳ con số nào.\nJupyter/photutils (đo định lượng): cho ra con số CHÍNH XÁC, CÓ THỂ TÁI LẬP (flux, sai số, SNR) — nhưng một công thức/thuật toán luôn dựa trên các giả định (ví dụ 'chỉ tính nhiễu nền', annulus không lẫn nguồn khác) có thể SAI mà không tự báo lỗi gì cả, nó vẫn cứ trả về một con số.\nMinh chứng thật của dự án: band F115W cho SNR hình thức ≈6 (qua photutils) — một con số có vẻ hợp lệ, đủ để 'tự tin' công bố là phát hiện. Chỉ khi xem ảnh cutout (tương đương việc DS9 sẽ cho thấy) mới phát hiện KHÔNG CÓ NGUỒN nào ở đó. Nếu chỉ dùng photutils mà bỏ qua bước xem ảnh, kết luận khoa học (GNz11 'được phát hiện' ở F115W) sẽ SAI; ngược lại nếu chỉ xem ảnh mà không đo định lượng, sẽ không có con số flux/magnitude để đưa vào SED hay so sánh với văn liệu.",
      src: "Tổng hợp từ cấu trúc bài giảng (DS9 trước, photutils sau) + phát hiện thật của GNz11_Photom_allbands.ipynb.",
    },
    {
      id: "JPH-E11", topic: "Công thức Aperture Photometry", level: 2, origin: "bo_sung", mon: "VSOA9: DS9 & Aperture Photometry",
      q: "GNz11 có 10 band ảnh FITS thật trong dữ liệu của dự án này (F115W đến F444W), nhưng bảng flux/AB-mag công bố trên slide (JWST_photometry_part4.pdf) chỉ có 5 band. Liệt kê 5 band đó và suy luận vì sao có thể chỉ 5/10 (hoặc 5/9, nếu không tính F115W) band được chọn để công bố flux trên slide này, trong khi Aper_corr table lại có 6 band.",
      sol: "5 band có flux/AB-mag công bố trên slide 16: F150W, F200W, F277W, F356W, F444W — toàn bộ đều là band RỘNG (Wide, hậu tố 'W'), không có band TRUNG BÌNH (Medium, hậu tố 'M': F182M, F210M, F335M, F410M) nào xuất hiện trong bảng flux này, dù các band Medium đó CÓ xuất hiện trong mảng Aper_corr 9 phần tử của code.txt.\nSuy luận hợp lý (không khẳng định chắc chắn, vì slide không giải thích rõ): bảng flux trên slide 16 có thể chỉ là một TẬP CON rút gọn, chọn các band Wide để minh hoạ nhanh hình dạng SED trong buổi giảng/bài tập hands-on ngắn, không nhất thiết phản ánh toàn bộ phân tích đầy đủ (vốn dùng cả 9 band trong code.txt/notebook). Bảng Aper_corr (6 band, có thêm F115W) có thể được trích từ một bảng gốc đầy đủ hơn trong bài báo Tacchella+23, không bị cắt gọn giống bảng flux minh hoạ trên slide 16.",
      src: "Đối chiếu JWST_photometry_part4.pdf slide 13-14 và 16 với code.txt (9 filter) và dữ liệu FITS thật của dự án (10 filter).",
    },
  ],
};
