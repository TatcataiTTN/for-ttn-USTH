# -*- coding: utf-8 -*-
"""BP311 Lecture 2: Molecular epidemiology and evolution of antibiotic resistance in M. tuberculosis."""

SLIDES = []


def E(q_en, q_vi, sol_en, sol_vi):
    return {"q": [q_en, q_vi], "sol": [sol_en, sol_vi]}


def S(n, t_en, t_vi, lvl, en, vi, why=None, ex=None, refs=None):
    d = {"n": n, "title": [t_en, t_vi], "lvl": lvl, "en": en, "vi": vi,
         "ex": ex or [], "refs": refs or []}
    if why:
        d["why"] = list(why)
    SLIDES.append(d)


def PM(i):
    return f"https://pubmed.ncbi.nlm.nih.gov/{i}/"


WHO26 = "https://cdn.who.int/media/docs/default-source/hq-tuberculosis/global-tb-report-2026_information-sheet.pdf"
WHO26T = "https://cdn.who.int/media/docs/default-source/hq-tuberculosis/top-findings-and-messages_english.pdf"
WHO20 = "https://www.who.int/docs/default-source/hq-tuberculosis/global-tuberculosis-report-2020/factsheet.pdf"
WHOFS = "https://www.who.int/news-room/fact-sheets/detail/tuberculosis"
WHOXDR = "https://www.who.int/news/item/27-01-2021-who-announces-updated-definitions-of-extensively-drug-resistant-tuberculosis"
WHOHBC = "https://www.who.int/news/item/17-06-2021-who-releases-new-global-lists-of-high-burden-countries-for-tb-hiv-associated-tb-and-drug-resistant-tb"
WHOTX25 = "https://www.who.int/news/item/15-04-2025-who-announces-landmark-changes-in-treatment-of-drug-resistant-tuberculosis"
WHOMOD4 = "https://www.ncbi.nlm.nih.gov/books/NBK613101/"
CDC = "https://www.cdc.gov/tb/hcp/clinical-overview/index.html"

# ---------------------------------------------------------------- basics
S(1, "Lecture opening", "Mở đầu bài giảng", "v1",
  "<p>This lecture applies the tools of Lecture 1 to one pathogen, <i>Mycobacterium tuberculosis</i>. It has two threads: <b>molecular epidemiology</b> (who infected whom, and which strains circulate where) and <b>the evolution of drug resistance</b> (which mutations arise, in what order, and why some resistant strains spread).</p>",
  "<p>Bài này áp dụng các công cụ của Bài 1 vào một tác nhân cụ thể là <i>Mycobacterium tuberculosis</i>. Có hai mạch xuyên suốt: <b>dịch tễ học phân tử</b> (ai lây cho ai, chủng nào lưu hành ở đâu) và <b>tiến hóa kháng thuốc</b> (đột biến nào xuất hiện, theo thứ tự nào, và vì sao một số chủng kháng thuốc vẫn lan truyền mạnh).</p>",
  refs=[PM(27784885)])

S(2, "Part 1: tuberculosis basics", "Phần 1: kiến thức nền về lao", "v1",
  "<p>A section divider. Before typing strains or reading resistance mutations, we need the biology of the disease: the organism, how it spreads, how the host responds, and the difference between infection and disease. Each of these shapes how molecular data are interpreted later.</p>",
  "<p>Slide chuyển phần. Trước khi định típ chủng hay đọc đột biến kháng thuốc, ta cần nắm sinh học của bệnh: tác nhân, đường lây, đáp ứng của vật chủ, và sự khác nhau giữa nhiễm lao với bệnh lao. Mỗi điểm này đều chi phối cách diễn giải dữ liệu phân tử ở các phần sau.</p>")

S(3, "Lecture roadmap", "Lộ trình bài giảng", "v1",
  "<p>The order runs from the patient to the genome: fundamentals, transmission, immunity, infection versus disease, drug-sensitive versus drug-resistant TB, global statistics, diagnostics, genotyping methods, and finally the evolution of resistance. The last two blocks carry most of the molecular content.</p>",
  "<p>Trình tự đi từ người bệnh đến bộ gen: kiến thức nền, lây truyền, miễn dịch, nhiễm so với bệnh, lao nhạy thuốc so với kháng thuốc, số liệu toàn cầu, chẩn đoán, phương pháp định típ gen, rồi tiến hóa kháng thuốc. Hai khối cuối chứa phần lớn nội dung sinh học phân tử.</p>")

S(4, "What is tuberculosis?", "Bệnh lao là gì?", "v2",
  "<p>TB is an infectious disease caused by <i>M. tuberculosis</i> (MTB). It mostly affects the lungs but can involve other organs. MTB is a slender rod with a lipid-rich, waxy cell wall. Because of that wall it holds certain dyes even after an acid wash, so microbiologists call it an <b>acid-fast bacillus</b> (AFB), a term you will meet again with sputum smear microscopy on slide 17.</p>",
  "<p>Lao là bệnh truyền nhiễm do <i>M. tuberculosis</i> (MTB) gây ra, thường gặp nhất ở phổi nhưng có thể tổn thương cơ quan khác. MTB là trực khuẩn mảnh, thành tế bào giàu lipid, dạng sáp. Nhờ lớp thành này, vi khuẩn giữ được một số thuốc nhuộm ngay cả sau khi tẩy bằng axit, nên được gọi là <b>trực khuẩn kháng cồn kháng axit</b> (AFB). Thuật ngữ này sẽ gặp lại ở phần soi đờm (slide 17).</p>",
  refs=[WHOFS, PM(27784885)])

S(5, "MTB, the TB bacillus", "MTB, trực khuẩn gây lao", "v2",
  "<p>Bacteria may be harmless, useful or harmful; MTB belongs to the harmful group. The point to keep is the <b>thick waxy envelope</b>. It acts as a permeability barrier against many antibiotics, which is one reason TB needs several drugs for months. MTB also grows very slowly, so culture and culture-based susceptibility testing take weeks.</p><p>⚠️ CHƯA XÁC MINH: the slide says the germ survives for days outside the body. What the source checked here states is narrower: airborne infectious particles can stay suspended for several hours, depending on the environment.</p>",
  "<p>Vi khuẩn có thể vô hại, có lợi hoặc gây hại; MTB thuộc nhóm gây hại. Điều cần nhớ là <b>lớp vỏ sáp dày</b>: nó là hàng rào thấm đối với nhiều kháng sinh, một trong các lý do điều trị lao cần phối hợp nhiều thuốc trong nhiều tháng. MTB còn phát triển rất chậm, nên nuôi cấy và thử kháng sinh đồ dựa trên nuôi cấy mất nhiều tuần.</p><p>⚠️ CHƯA XÁC MINH: slide nói vi khuẩn sống nhiều ngày ngoài cơ thể. Nguồn đã kiểm tra ở đây chỉ khẳng định hẹp hơn: các hạt lây nhiễm trong không khí có thể lơ lửng vài giờ, tùy môi trường.</p>",
  refs=[CDC, PM(27784885)])

S(6, "How TB is transmitted", "Đường lây truyền của bệnh lao", "v3",
  "<p>TB is <b>airborne</b>. A person with active pulmonary or laryngeal TB coughs, speaks or sings and releases <b>droplet nuclei</b> of about 1 to 5 micrometres. These are small enough to stay in the air and to reach the alveoli, where infection starts. Surfaces, shared utensils, food and blood contact are not the usual route.</p><p>Two refinements to the slide. First, the source must have <i>active disease</i>; a person who is only infected (latent) does not transmit. Second, what matters are the tiny airborne nuclei, not large saliva droplets; the phrase <i>thousands of bacilli</i> per droplet is ⚠️ CHƯA XÁC MINH.</p>",
  "<p>Lao <b>lây qua không khí</b>. Người mắc lao phổi hoặc lao thanh quản hoạt động khi ho, nói, hát sẽ phát tán các <b>hạt nhân giọt bắn</b> cỡ 1 đến 5 micromet. Hạt đủ nhỏ để lơ lửng trong không khí và xuống tới phế nang, nơi bắt đầu nhiễm khuẩn. Đụng chạm bề mặt, dùng chung bát đũa, thức ăn hay tiếp xúc máu không phải đường lây thông thường.</p><p>Hai điểm cần chỉnh so với slide. Một là nguồn lây phải đang có <i>bệnh hoạt động</i>; người chỉ nhiễm lao (tiềm ẩn) không lây. Hai là yếu tố quyết định là các hạt nhân rất nhỏ trong không khí, không phải giọt nước bọt lớn; ý <i>hàng nghìn trực khuẩn</i> trong mỗi giọt là ⚠️ CHƯA XÁC MINH.</p>",
  why=("The airborne route is why a shared genotype can link people who never touched each other but shared air.",
       "Đường lây qua không khí giải thích vì sao hai người chưa từng chạm vào nhau nhưng cùng hít chung không khí vẫn có thể mang cùng một kiểu gen."),
  ex=[E("A classmate has latent TB infection (positive immune test, no symptoms, normal chest X-ray). Can they transmit TB by coughing? Explain.",
        "Một bạn cùng lớp nhiễm lao tiềm ẩn (xét nghiệm miễn dịch dương tính, không triệu chứng, X-quang ngực bình thường). Bạn đó ho thì có lây lao không? Giải thích.",
        "No. In latent infection the bacilli are contained and are not being expelled in infectious numbers. Transmission requires active disease, mainly pulmonary or laryngeal. The person may still progress to disease later, which is why preventive treatment is offered to high-risk contacts.",
        "Không. Khi nhiễm tiềm ẩn, vi khuẩn bị khống chế và không được phát tán với số lượng gây nhiễm. Lây truyền đòi hỏi bệnh hoạt động, chủ yếu ở phổi hoặc thanh quản. Người đó vẫn có thể chuyển thành bệnh sau này, vì vậy điều trị dự phòng được chỉ định cho người tiếp xúc nguy cơ cao.")],
  refs=[CDC, WHOFS])

S(7, "Factors affecting transmission", "Các yếu tố ảnh hưởng lây truyền", "v3",
  "<p>Sort the factors into three boxes. <b>Source</b>: bacillary load, pulmonary disease, cough, effective treatment, mask. <b>Contact</b>: closeness and frequency of exposure, age, respirator. <b>Environment</b>: ventilation, room size, duration, UV light. The risk of infection depends mainly on the concentration of infectious nuclei in the air and on how long you breathe it.</p><p>The slide says patients are usually no longer infectious after 2 to 3 weeks of effective therapy. Treat this as a rule of thumb, not a law: a 2025 review finds the exact duration still uncertain, and smear or culture results during treatment predict infectiousness poorly. Also note that <i>effective</i> means the strain is susceptible to the drugs; unrecognised resistance keeps a patient infectious.</p>",
  "<p>Hãy xếp các yếu tố vào ba nhóm. <b>Nguồn lây</b>: tải lượng vi khuẩn, lao phổi, ho, điều trị có hiệu lực, đeo khẩu trang. <b>Người tiếp xúc</b>: mức độ gần gũi và tần suất, tuổi, khẩu trang lọc N95. <b>Môi trường</b>: thông khí, kích thước phòng, thời gian phơi nhiễm, tia UV. Nguy cơ nhiễm phụ thuộc chủ yếu vào nồng độ hạt lây trong không khí và thời gian hít thở không khí đó.</p><p>Slide nói sau 2 đến 3 tuần điều trị hiệu quả người bệnh thường hết lây. Nên coi đây là kinh nghiệm thực hành, không phải quy luật: một tổng quan năm 2025 cho thấy thời gian chính xác vẫn chưa xác định, và kết quả soi hay cấy trong khi điều trị dự đoán khả năng lây rất kém. Lưu ý <i>hiệu quả</i> nghĩa là chủng còn nhạy với thuốc đang dùng; kháng thuốc không được phát hiện sẽ khiến bệnh nhân tiếp tục lây.</p>",
  why=("Transmission factors decide whether an outbreak investigation should look at households, wards or community settings.",
       "Các yếu tố lây truyền quyết định việc điều tra ổ dịch nên tập trung vào hộ gia đình, khoa phòng bệnh viện hay cộng đồng."),
  ex=[E("Two index patients have the same strain. A is smear-positive with cavities and sleeps in a closed dormitory. B is smear-negative and works outdoors. Who is more likely to infect contacts, and which three factors drive your answer?",
        "Hai bệnh nhân chỉ điểm mang cùng một chủng. A soi đờm dương tính, có hang và ngủ trong phòng tập thể kín. B soi đờm âm tính, làm việc ngoài trời. Ai dễ lây cho người tiếp xúc hơn, và ba yếu tố nào quyết định?",
        "A. High bacillary load (smear-positive, cavities), poor ventilation in a closed room, and long, close exposure all raise the dose of inhaled nuclei. B has a lower load and outdoor air dilutes particles and sunlight damages them. B is lower risk, not zero risk.",
        "Là A. Tải lượng vi khuẩn cao (soi dương tính, có hang), phòng kín thông khí kém và tiếp xúc gần kéo dài đều làm tăng liều hạt hít vào. B có tải lượng thấp, không khí ngoài trời pha loãng hạt và ánh nắng làm hại vi khuẩn. B nguy cơ thấp hơn, không phải bằng không.")],
  refs=[CDC, PM(39373221)])

S(8, "Immune response to TB", "Đáp ứng miễn dịch với lao", "v2",
  "<p>Macrophages and dendritic cells take up the bacilli and carry antigen to the lymph nodes, where they prime <b>CD4 helper T cells</b>. CD4 T cells with the cytokines IL-12, interferon gamma and TNF are critical for control: they activate infected macrophages, and immune cells wall the bacilli off in <b>granulomas</b>.</p><p>The slide's picture is a general textbook scheme. For TB, cell-mediated immunity is the main line of defence; the role of antibodies in killing infected cells is far less established than the wording suggests. This explains why HIV, which depletes CD4 cells, raises the risk of TB so sharply.</p>",
  "<p>Đại thực bào và tế bào tua bắt giữ vi khuẩn, đưa kháng nguyên tới hạch bạch huyết và hoạt hóa <b>tế bào T hỗ trợ CD4</b>. Tế bào T CD4 cùng các cytokine IL-12, interferon gamma và TNF đóng vai trò then chốt: chúng hoạt hóa đại thực bào đã nhiễm, và các tế bào miễn dịch bao vây vi khuẩn trong <b>u hạt</b>.</p><p>Hình trên slide là sơ đồ miễn dịch tổng quát. Với lao, miễn dịch qua trung gian tế bào là tuyến phòng thủ chính; vai trò của kháng thể trong việc tiêu diệt tế bào nhiễm chưa được xác lập chắc chắn như cách diễn đạt của slide. Điều này giải thích vì sao HIV, làm suy giảm tế bào CD4, lại làm nguy cơ lao tăng mạnh.</p>",
  refs=[PM(23516984), PM(27784885)])

S(9, "Latent infection versus active disease", "Nhiễm lao tiềm ẩn và bệnh lao hoạt động", "v3",
  "<p><b>Latent TB infection</b>: the person carries the bacilli, feels well and does not transmit. <b>Active TB disease</b>: bacilli multiply, damage tissue, and pulmonary cases can transmit; untreated disease can kill. About a quarter of the world's population is estimated to be infected, and only about 5 to 10% of infected people ever develop disease, with higher risk in infants, people with HIV, diabetes or undernutrition.</p><p>The two boxes are the ends of a spectrum. WHO notes that some people with TB disease have no symptoms yet can still transmit, so <i>no symptoms</i> does not always mean <i>latent</i>.</p>",
  "<p><b>Nhiễm lao tiềm ẩn</b>: người mang vi khuẩn, cảm thấy khỏe và không lây. <b>Bệnh lao hoạt động</b>: vi khuẩn nhân lên, phá hủy mô, thể phổi có thể lây; không điều trị có thể tử vong. Ước tính khoảng một phần tư dân số thế giới đã nhiễm, và chỉ khoảng 5 đến 10% số người nhiễm sẽ tiến triển thành bệnh, nguy cơ cao hơn ở trẻ nhỏ, người nhiễm HIV, đái tháo đường hoặc suy dinh dưỡng.</p><p>Hai ô trên slide là hai đầu của một phổ liên tục. WHO lưu ý có người mắc bệnh lao không triệu chứng nhưng vẫn lây được, nên <i>không triệu chứng</i> không đồng nghĩa với <i>tiềm ẩn</i>.</p>",
  why=("Latent infection is a reservoir: strains acquired years ago can reactivate, which molecular typing must distinguish from recent transmission.",
       "Nhiễm tiềm ẩn là ổ chứa: chủng mắc từ nhiều năm trước có thể tái hoạt, và định típ phân tử phải phân biệt được trường hợp này với lây truyền gần đây."),
  ex=[E("In a group of 2,000 people newly shown to have TB infection, how many would you expect to develop TB disease in their lifetime without preventive treatment?",
        "Trong 2.000 người mới được xác định nhiễm lao, dự kiến bao nhiêu người sẽ phát bệnh trong đời nếu không điều trị dự phòng?",
        "Lifetime risk is about 5 to 10%, so 0.05 × 2,000 = 100 and 0.10 × 2,000 = 200. Expect roughly 100 to 200 cases, more if many of them have HIV or other risk factors.",
        "Nguy cơ suốt đời khoảng 5 đến 10%, vậy 0,05 × 2.000 = 100 và 0,10 × 2.000 = 200. Dự kiến khoảng 100 đến 200 ca, nhiều hơn nếu nhiều người nhiễm HIV hoặc có yếu tố nguy cơ khác.")],
  refs=[WHOFS, PM(27780211)])

S(10, "Pulmonary and extrapulmonary TB", "Lao phổi và lao ngoài phổi", "v2",
  "<p>Active disease can be <b>pulmonary</b>, the commonest form and the one that drives transmission, or <b>extrapulmonary</b> (EPTB), for example in lymph nodes, pleura, bone or meninges. Some patients have both. EPTB is more frequent in young children and in people with HIV, where it often involves several sites.</p><p>The slide gives about 40% EPTB among TB cases in people with HIV. Published figures vary with the setting; one 2021 review quotes about 50% in people with HIV against 15 to 20% overall. Practical consequence: EPTB samples usually contain few bacilli, so diagnosis is harder.</p>",
  "<p>Bệnh hoạt động có thể là <b>lao phổi</b>, thể phổ biến nhất và là thể chính gây lây truyền, hoặc <b>lao ngoài phổi</b> (EPTB), ví dụ ở hạch, màng phổi, xương hay màng não. Một số bệnh nhân mắc cả hai. EPTB hay gặp hơn ở trẻ nhỏ và người nhiễm HIV, khi đó thường tổn thương nhiều vị trí.</p><p>Slide nêu khoảng 40% ca lao ở người nhiễm HIV có lao ngoài phổi. Số liệu công bố thay đổi theo bối cảnh; một tổng quan năm 2021 nêu khoảng 50% ở người nhiễm HIV so với 15 đến 20% trên toàn bộ bệnh nhân lao. Hệ quả thực hành: bệnh phẩm ngoài phổi thường ít vi khuẩn nên khó chẩn đoán hơn.</p>",
  refs=[PM(33966561), WHOFS])

# ---------------------------------------------------------------- drug resistance definitions and treatment
S(11, "Defining drug-resistant TB", "Định nghĩa lao kháng thuốc", "v3",
  "<p>Learn the 2021 row, which is the current one. <b>MDR-TB</b>: resistant to at least isoniazid and rifampicin. WHO groups it with rifampicin-resistant TB as <b>MDR/RR-TB</b>. <b>Pre-XDR-TB</b>: MDR/RR-TB plus resistance to any fluoroquinolone. <b>XDR-TB</b>: pre-XDR plus resistance to at least one other Group A drug, bedaquiline or linezolid.</p><p>The 2020 row shows the old scheme, in which XDR meant MDR plus a fluoroquinolone plus a second-line injectable. Injectables no longer define XDR. The slide's 2021 boxes show both isoniazid and rifampicin crossed out; remember that rifampicin resistance alone already places a patient in the MDR/RR group for these definitions.</p>",
  "<p>Hãy học hàng năm 2021, là định nghĩa hiện hành. <b>MDR-TB</b>: kháng ít nhất isoniazid và rifampicin. WHO gộp chung với lao kháng rifampicin thành <b>MDR/RR-TB</b>. <b>Pre-XDR-TB</b>: MDR/RR-TB cộng kháng bất kỳ fluoroquinolone nào. <b>XDR-TB</b>: pre-XDR cộng kháng thêm ít nhất một thuốc nhóm A khác là bedaquiline hoặc linezolid.</p><p>Hàng năm 2020 là cách phân loại cũ, trong đó XDR là MDR cộng fluoroquinolone cộng một thuốc tiêm hàng hai. Thuốc tiêm không còn dùng để định nghĩa XDR. Các ô năm 2021 trên slide gạch cả isoniazid và rifampicin; cần nhớ rằng chỉ kháng rifampicin cũng đã xếp bệnh nhân vào nhóm MDR/RR trong các định nghĩa này.</p>",
  why=("Treatment regimen, reporting and every resistance figure in this lecture depend on these definitions.",
       "Phác đồ điều trị, báo cáo số liệu và mọi con số kháng thuốc trong bài đều phụ thuộc vào các định nghĩa này."),
  ex=[E("Classify under the 2021 definitions: (a) resistant to rifampicin only; (b) resistant to isoniazid only; (c) resistant to rifampicin, isoniazid, levofloxacin and amikacin; (d) resistant to rifampicin, moxifloxacin and bedaquiline.",
        "Phân loại theo định nghĩa 2021: (a) chỉ kháng rifampicin; (b) chỉ kháng isoniazid; (c) kháng rifampicin, isoniazid, levofloxacin và amikacin; (d) kháng rifampicin, moxifloxacin và bedaquiline.",
        "(a) RR-TB, managed within MDR/RR-TB. (b) Isoniazid-resistant TB, not MDR. (c) Pre-XDR-TB: amikacin is an injectable and does not count towards XDR now (under the old definition it would have been XDR). (d) XDR-TB: MDR/RR plus a fluoroquinolone plus another Group A drug.",
        "(a) RR-TB, được quản lý trong nhóm MDR/RR-TB. (b) Lao kháng isoniazid, không phải MDR. (c) Pre-XDR-TB: amikacin là thuốc tiêm và nay không tính vào XDR (theo định nghĩa cũ sẽ là XDR). (d) XDR-TB: MDR/RR cộng fluoroquinolone cộng một thuốc nhóm A khác.")],
  refs=[WHOXDR, WHOTX25])

S(12, "TB treatment regimens", "Phác đồ điều trị lao", "v2",
  "<p>Drug-susceptible TB uses first-line drugs for months: the standard is 6 months, 2HRZE then 4HR (the number is months, the letters are drugs). WHO also conditionally allows a 4-month regimen, 2HPMZ/2HPM, with rifapentine and moxifloxacin, for people aged 12 or older with pulmonary disease.</p><p>For MDR/RR-TB, WHO now prioritises <b>6-month all-oral regimens</b> such as BPaLM (bedaquiline, pretomanid, linezolid, moxifloxacin); longer regimens of 18 months or more remain for those who cannot use them. So the slide's 6 to 20 months still describes the range, but the short end has become the usual target.</p>",
  "<p>Lao nhạy thuốc dùng thuốc hàng một trong nhiều tháng: phác đồ chuẩn 6 tháng là 2HRZE rồi 4HR (số là số tháng, chữ là thuốc). WHO cũng khuyến cáo có điều kiện phác đồ 4 tháng 2HPMZ/2HPM với rifapentine và moxifloxacin cho người từ 12 tuổi mắc lao phổi.</p><p>Với MDR/RR-TB, WHO hiện ưu tiên <b>phác đồ toàn thuốc uống 6 tháng</b> như BPaLM (bedaquiline, pretomanid, linezolid, moxifloxacin); phác đồ dài từ 18 tháng trở lên vẫn dành cho người không dùng được. Vì vậy khoảng 6 đến 20 tháng trên slide vẫn mô tả dải thời gian, nhưng đầu ngắn đã trở thành mục tiêu thường quy.</p>",
  ex=[E("Decode 2HRZE/4HR and give the total duration.",
        "Giải mã 2HRZE/4HR và cho biết tổng thời gian.",
        "Two months of isoniazid (H), rifampicin (R), pyrazinamide (Z) and ethambutol (E), then four months of isoniazid and rifampicin: 6 months in total. Rifampicin runs throughout, so rifampicin resistance undermines the whole regimen.",
        "Hai tháng isoniazid (H), rifampicin (R), pyrazinamide (Z), ethambutol (E), sau đó bốn tháng isoniazid và rifampicin: tổng 6 tháng. Rifampicin có mặt suốt liệu trình nên kháng rifampicin làm hỏng cả phác đồ.")],
  refs=[WHOMOD4, WHOTX25, WHOFS])

# ---------------------------------------------------------------- epidemiology
S(13, "Global estimates of TB (2019 data)", "Ước tính toàn cầu về lao (số liệu 2019)", "v3",
  "<p>These are WHO estimates for <b>2019</b>: 10.0 million people fell ill, 1.2 million of them children; 1.2 million HIV-negative people and 208,000 people with HIV died; about half a million cases were rifampicin-resistant (465,000 MDR/RR). Most cases were in South-East Asia (44%), Africa (25%) and the Western Pacific (18%). COVID-19 later displaced TB as the leading infectious killer for a time.</p><p><b>Newer data (WHO 2026 report, year 2025)</b>: 10.6 million ill, 1.13 million deaths in total including 137,000 with HIV, 370,000 new rifampicin-resistant cases, and TB is again the leading cause of death from a single infectious agent.</p><p>One slide figure does not add up: 1.2 million deaths a year is about 3,300 a day, and even the 1.4 million total is about 3,800, not nearly 5,000.</p>",
  "<p>Đây là ước tính của WHO cho <b>năm 2019</b>: 10,0 triệu người mắc, trong đó 1,2 triệu trẻ em; 1,2 triệu người không nhiễm HIV và 208.000 người nhiễm HIV tử vong; khoảng nửa triệu ca kháng rifampicin (465.000 MDR/RR). Phần lớn ca ở Đông Nam Á (44%), châu Phi (25%) và Tây Thái Bình Dương (18%). Sau đó COVID-19 có một giai đoạn vượt lao thành tác nhân truyền nhiễm gây chết nhiều nhất.</p><p><b>Số liệu mới hơn (báo cáo WHO 2026, năm 2025)</b>: 10,6 triệu người mắc, tổng 1,13 triệu ca tử vong gồm 137.000 người nhiễm HIV, 370.000 ca kháng rifampicin mới, và lao lại là nguyên nhân tử vong hàng đầu do một tác nhân truyền nhiễm đơn lẻ.</p><p>Một con số trên slide không khớp: 1,2 triệu ca tử vong mỗi năm là khoảng 3.300 ca mỗi ngày, kể cả tổng 1,4 triệu cũng chỉ khoảng 3.800, không phải gần 5.000.</p>",
  why=("Always attach the data year to an epidemiological number; the slide's values are pre-pandemic.",
       "Luôn ghi kèm năm số liệu cho một con số dịch tễ; các giá trị trên slide là trước đại dịch."),
  ex=[E("Using 2019 figures, total TB deaths were 1.2 million HIV-negative plus 208,000 HIV-positive. Compute the total and the average per day. Then do the same for 1.13 million deaths in 2025.",
        "Theo số liệu 2019, tử vong do lao gồm 1,2 triệu người HIV âm tính và 208.000 người HIV dương tính. Tính tổng và trung bình mỗi ngày. Làm tương tự với 1,13 triệu ca năm 2025.",
        "2019: 1,200,000 + 208,000 = 1,408,000; divided by 365 ≈ 3,860 per day. 2025: 1,130,000 / 365 ≈ 3,100 per day. The 2025 figure already includes deaths with HIV, so do not add them again.",
        "2019: 1.200.000 + 208.000 = 1.408.000; chia 365 ≈ 3.860 ca mỗi ngày. 2025: 1.130.000 / 365 ≈ 3.100 ca mỗi ngày. Con số 2025 đã gồm người nhiễm HIV, không cộng thêm.")],
  refs=[WHO20, WHO26, WHO26T])

S(14, "Countries with most TB cases, 2019", "Các nước có nhiều ca lao nhất, 2019", "v2",
  "<p>Circle area shows estimated incident cases in 2019, not the incidence rate. Eight countries held about two thirds of all cases: India, Indonesia, China, the Philippines, Pakistan, Nigeria, Bangladesh and South Africa. India alone had about a quarter.</p><p>Update for 2025: the top eight are India, Indonesia, the Philippines, China, Pakistan, Nigeria, the Democratic Republic of the Congo and Bangladesh. The DR Congo has replaced South Africa in the list.</p>",
  "<p>Diện tích hình tròn biểu thị số ca mắc mới ước tính năm 2019, không phải tỷ suất mắc. Tám nước chiếm khoảng hai phần ba số ca: Ấn Độ, Indonesia, Trung Quốc, Philippines, Pakistan, Nigeria, Bangladesh và Nam Phi. Riêng Ấn Độ chiếm khoảng một phần tư.</p><p>Cập nhật năm 2025: tám nước dẫn đầu là Ấn Độ, Indonesia, Philippines, Trung Quốc, Pakistan, Nigeria, Cộng hòa Dân chủ Congo và Bangladesh. CHDC Congo đã thay Nam Phi trong danh sách.</p>",
  refs=[WHO20, WHO26T])

S(15, "Notification gaps, 2019", "Khoảng cách phát hiện, 2019", "v2",
  "<p>Here the circles show the <b>gap</b>: estimated incidence minus cases notified as newly diagnosed. It reflects under-diagnosis plus under-reporting. In 2019 about 10.0 million fell ill but 7.1 million were notified. Viet Nam appears among the ten largest gaps.</p><p>In 2025, 8.4 million were newly diagnosed out of 10.6 million, so about 2.2 million were still missed. Undiagnosed people keep transmitting and are invisible to any genotyping study, which breaks transmission chains in the data.</p>",
  "<p>Ở đây hình tròn biểu thị <b>khoảng cách</b>: số mắc ước tính trừ số ca được báo cáo là mới chẩn đoán. Nó phản ánh cả bỏ sót chẩn đoán lẫn không báo cáo. Năm 2019 khoảng 10,0 triệu người mắc nhưng chỉ 7,1 triệu được báo cáo. Việt Nam nằm trong mười nước có khoảng cách lớn nhất.</p><p>Năm 2025 có 8,4 triệu được chẩn đoán mới trên 10,6 triệu, tức vẫn sót khoảng 2,2 triệu. Người chưa được chẩn đoán tiếp tục lây và không xuất hiện trong nghiên cứu định típ gen nào, làm đứt chuỗi lây trong dữ liệu.</p>",
  refs=[WHO20, WHO26])

S(16, "WHO high-burden country lists, 2016 to 2020", "Danh sách nước gánh nặng cao của WHO, 2016 đến 2020", "v2",
  "<p>WHO keeps three lists of 30 countries: TB, TB with HIV, and MDR-TB. The Venn diagram shows the overlap; Viet Nam sat in the TB and MDR-TB lists but not the TB/HIV list. The 14 countries in the centre carried all three burdens.</p><p>These lists applied to 2016 to 2020 only. WHO replaced them in June 2021 with lists for 2021 to 2025, so do not quote this diagram as current membership.</p>",
  "<p>WHO lập ba danh sách 30 nước: lao, lao kèm HIV và lao đa kháng. Sơ đồ Venn cho thấy phần giao nhau; Việt Nam thuộc danh sách lao và MDR-TB nhưng không thuộc danh sách lao/HIV. 14 nước ở trung tâm chịu cả ba gánh nặng.</p><p>Các danh sách này chỉ áp dụng cho giai đoạn 2016 đến 2020. Tháng 6/2021 WHO đã thay bằng danh sách cho 2021 đến 2025, nên không trích sơ đồ này như thành phần hiện hành.</p>",
  refs=[WHOHBC, WHO20])

# ---------------------------------------------------------------- diagnostics
S(17, "Diagnosing active TB", "Chẩn đoán lao hoạt động", "v3",
  "<p>Compare the tools by speed and sensitivity. <b>Culture</b> is the reference standard and yields a live isolate for susceptibility testing and typing, but MTB grows slowly. Colonies are dry, rough and cream to yellow. <b>Smear microscopy</b> for acid-fast bacilli is quick and cheap but misses many cases and cannot tell MTB from other acid-fast bacteria, nor resistant from susceptible. The slide's 22 to 64% sensitivity range is ⚠️ CHƯA XÁC MINH against a primary source. <b>Chest X-ray</b> shows lesions but is not specific. <b>Xpert</b> detects MTB DNA and rifampicin resistance in under two hours.</p><p>Symptom-based diagnosis still happens, but WHO recommends a rapid molecular test as the first test for anyone with signs of TB.</p>",
  "<p>So sánh các công cụ theo tốc độ và độ nhạy. <b>Nuôi cấy</b> là chuẩn tham chiếu và cho chủng sống để làm kháng sinh đồ và định típ, nhưng MTB mọc chậm. Khuẩn lạc khô, sần sùi, màu kem đến vàng. <b>Soi đờm tìm AFB</b> nhanh, rẻ nhưng bỏ sót nhiều ca, không phân biệt được MTB với vi khuẩn kháng axit khác, cũng không biết chủng kháng hay nhạy. Dải độ nhạy 22 đến 64% trên slide ⚠️ CHƯA XÁC MINH được bằng nguồn gốc. <b>X-quang ngực</b> thấy tổn thương nhưng không đặc hiệu. <b>Xpert</b> phát hiện DNA của MTB và kháng rifampicin trong chưa đến hai giờ.</p><p>Chẩn đoán dựa trên triệu chứng vẫn xảy ra, nhưng WHO khuyến cáo xét nghiệm phân tử nhanh là xét nghiệm đầu tiên cho người có dấu hiệu nghi lao.</p>",
  why=("Each method answers a different question: is it TB, is it resistant, which strain is it.",
       "Mỗi phương pháp trả lời một câu hỏi khác nhau: có phải lao không, có kháng thuốc không, là chủng nào."),
  ex=[E("A sputum sample is smear-negative but the patient has weeks of cough and night sweats. Does this exclude TB? What would you do next?",
        "Mẫu đờm soi âm tính nhưng bệnh nhân ho và ra mồ hôi đêm nhiều tuần. Có loại trừ được lao không? Bước tiếp theo?",
        "No. Smear misses paucibacillary disease. Order a rapid molecular test (Xpert or Ultra) and culture, and review the chest X-ray and HIV status. Culture also provides an isolate for drug susceptibility testing.",
        "Không. Soi đờm bỏ sót bệnh ít vi khuẩn. Cần làm xét nghiệm phân tử nhanh (Xpert hoặc Ultra) và nuôi cấy, đồng thời xem X-quang và tình trạng HIV. Nuôi cấy còn cho chủng để thử kháng sinh đồ.")],
  refs=[WHOFS, PM(20825313)])

S(18, "The diagnostic gap", "Khoảng trống chẩn đoán", "v2",
  "<p>The message: many patients are never diagnosed, and many of the diagnosed are never tested for resistance. The slide's figures (case detection below 70%, only 25% of MDR-TB diagnosed) and its chart ending in 2015 describe the mid-2010s.</p><p>In 2025, diagnoses reached 79% of estimated incidence, and 59% of them were first tested with a rapid test. For rifampicin-resistant TB, only 42% of the estimated 370,000 started treatment. The gap has narrowed for TB but remains large for drug-resistant TB.</p>",
  "<p>Thông điệp: nhiều người bệnh không bao giờ được chẩn đoán, và nhiều người đã chẩn đoán không được xét nghiệm kháng thuốc. Số liệu trên slide (tỷ lệ phát hiện dưới 70%, chỉ 25% MDR-TB được chẩn đoán) và biểu đồ kết thúc năm 2015 phản ánh giữa thập niên 2010.</p><p>Năm 2025, số được chẩn đoán đạt 79% số mắc ước tính, trong đó 59% được làm xét nghiệm nhanh ngay từ đầu. Với lao kháng rifampicin, chỉ 42% trong khoảng 370.000 người được bắt đầu điều trị. Khoảng trống đã thu hẹp với lao nói chung nhưng còn lớn với lao kháng thuốc.</p>",
  ex=[E("In 2025 an estimated 10.6 million people fell ill and 8.4 million were newly diagnosed. Compute the detection percentage and the number missed. Do the same for rifampicin-resistant TB: 155,333 treated out of 370,000.",
        "Năm 2025 ước tính 10,6 triệu người mắc và 8,4 triệu được chẩn đoán mới. Tính tỷ lệ phát hiện và số bị sót. Làm tương tự với lao kháng rifampicin: 155.333 được điều trị trên 370.000.",
        "8.4 / 10.6 = 79%; 2.2 million missed. 155,333 / 370,000 = 42%; about 215,000 received no treatment for their resistant TB.",
        "8,4 / 10,6 = 79%; sót 2,2 triệu. 155.333 / 370.000 = 42%; khoảng 215.000 người không được điều trị lao kháng thuốc.")],
  refs=[WHO26, WHO26T, PM(28100546)])

# ---------------------------------------------------------------- genotyping
S(19, "Molecular typing methods", "Các phương pháp định típ phân tử", "v3",
  "<p>Three generations of typing. <b>RFLP</b> based on the insertion sequence IS6110 was the first international standard. <b>PCR-based</b> methods, spoligotyping and MIRU-VNTR, need little DNA and give digital codes that laboratories can compare. <b>Whole-genome sequencing</b> (WGS) reads almost the whole chromosome; the reference strain H37Rv has 4,411,529 base pairs.</p><p>The general rule: the more of the genome a method samples, the better it separates strains, and the fewer false links it creates.</p>",
  "<p>Ba thế hệ định típ. <b>RFLP</b> dựa trên trình tự chèn IS6110 là chuẩn quốc tế đầu tiên. Các phương pháp <b>dựa trên PCR</b>, gồm spoligotyping và MIRU-VNTR, cần ít DNA và cho mã số dễ so sánh giữa các phòng thí nghiệm. <b>Giải trình tự toàn bộ gen</b> (WGS) đọc gần như cả nhiễm sắc thể; chủng tham chiếu H37Rv dài 4.411.529 cặp base.</p><p>Quy tắc chung: phương pháp lấy mẫu càng nhiều phần của bộ gen thì phân biệt chủng càng tốt và càng ít tạo liên kết giả.</p>",
  why=("Choice of typing method changes how many cases appear clustered, and therefore how much transmission you infer.",
       "Chọn phương pháp định típ làm thay đổi số ca được gộp cụm, do đó thay đổi mức lây truyền suy ra."),
  ex=[E("Rank IS6110 RFLP, spoligotyping and WGS by discriminatory power, and explain why spoligotyping ranks where it does.",
        "Xếp IS6110 RFLP, spoligotyping và WGS theo khả năng phân biệt, và giải thích vị trí của spoligotyping.",
        "WGS is highest, then IS6110 RFLP (for strains with many copies), then spoligotyping. Spoligotyping looks at a single locus, the direct repeat region, so unrelated strains can share a pattern.",
        "WGS cao nhất, sau đó IS6110 RFLP (với chủng có nhiều bản sao), rồi spoligotyping. Spoligotyping chỉ xét một locus duy nhất là vùng lặp trực tiếp, nên các chủng không liên quan vẫn có thể trùng mẫu.")],
  refs=[PM(9634230), PM(8381814), PM(17005759)])

S(20, "IS6110 RFLP: principle", "IS6110 RFLP: nguyên lý", "v3",
  "<p>IS6110 is a mobile element present in the MTB complex in a variable number of copies at variable positions. Follow the four steps: (1) extract chromosomal DNA; (2) cut with <i>PvuII</i>; (3) separate fragments by agarose gel electrophoresis; (4) blot and hybridise with a labelled IS6110 probe. Only fragments carrying the probe target light up, so the band number reflects copy number and band size reflects the distance to the neighbouring restriction site.</p><p>Limits: it needs a lot of DNA from a grown culture, takes weeks, is hard to compare between laboratories, and discriminates poorly in strains with few copies.</p>",
  "<p>IS6110 là yếu tố di động có trong phức hợp MTB với số bản sao và vị trí thay đổi. Theo bốn bước: (1) tách DNA nhiễm sắc thể; (2) cắt bằng <i>PvuII</i>; (3) phân tách các đoạn bằng điện di gel agarose; (4) chuyển màng và lai với mẫu dò IS6110 đánh dấu. Chỉ đoạn mang đích của mẫu dò mới hiện, nên số băng phản ánh số bản sao và kích thước băng phản ánh khoảng cách đến vị trí cắt bên cạnh.</p><p>Hạn chế: cần lượng DNA lớn từ mẻ cấy, mất nhiều tuần, khó so sánh giữa các phòng thí nghiệm, và phân biệt kém ở chủng có ít bản sao.</p>",
  why=("It is the historical gold standard that defined the idea of a transmission cluster.",
       "Đây là chuẩn vàng lịch sử đã hình thành khái niệm cụm lây truyền."),
  ex=[E("After PvuII digestion an isolate shows thousands of fragments on the gel but only three bands after hybridisation. What do the three bands mean?",
        "Sau cắt PvuII, một chủng có hàng nghìn đoạn trên gel nhưng chỉ ba băng sau lai. Ba băng đó nghĩa là gì?",
        "Three fragments carry the probe target, so the isolate most likely has three IS6110 copies. Their sizes depend on where each copy sits relative to the next PvuII site, giving a position fingerprint.",
        "Có ba đoạn mang đích của mẫu dò, nên nhiều khả năng chủng có ba bản sao IS6110. Kích thước phụ thuộc vị trí mỗi bản sao so với điểm cắt PvuII kế tiếp, tạo nên dấu vân tay theo vị trí.")],
  refs=[PM(8381814), PM(13679530)])

S(21, "Reading IS6110 fingerprints", "Đọc dấu vân tay IS6110", "v2",
  "<p>Each lane is one isolate, each dark band one IS6110-containing fragment. Read lane against lane: identical patterns are grouped as a <b>cluster</b>; different patterns are treated as unrelated strains. Panel A mixes several identical groups with many distinct lanes. In panel B large sets of lanes share nearly the same pattern, which suggests clonal spread.</p><p>A shared pattern is evidence for, not proof of, direct transmission; epidemiological links must support it. The slide gives no source for this gel.</p>",
  "<p>Mỗi làn là một chủng, mỗi băng đậm là một đoạn chứa IS6110. So làn với làn: mẫu giống hệt nhau được gộp thành một <b>cụm</b>; mẫu khác nhau coi là chủng không liên quan. Ảnh A trộn vài nhóm giống nhau với nhiều làn riêng biệt. Ở ảnh B nhiều làn có mẫu gần như trùng khớp, gợi ý lan truyền dòng vô tính.</p><p>Trùng mẫu là bằng chứng ủng hộ chứ chưa chứng minh lây trực tiếp; cần liên kết dịch tễ đi kèm. Slide không ghi nguồn cho ảnh gel này.</p>",
  refs=[PM(7910661), PM(13679530)])

S(22, "Three targets on one chromosome", "Ba đích định típ trên một nhiễm sắc thể", "v2",
  "<p>Although titled Spoligotyping, this figure from Barnes and Cave compares all the targets. <b>Purple boxes</b>: IS6110 copies, typed by RFLP (top right, with BCG, H37Rv and strain X). <b>Orange blocks A to D</b>: MIRU loci, typed by PCR; band size tells the repeat number (bottom). <b>Hatched region</b>: the DR locus used for spoligotyping, shown as the dot strip of 43 spacers at the foot.</p><p>The slide cites the article as 2004; PubMed lists it as N Engl J Med 2003;349:1149.</p>",
  "<p>Dù đề tên Spoligotyping, hình của Barnes và Cave so sánh cả ba đích. <b>Ô tím</b>: các bản sao IS6110, định típ bằng RFLP (góc trên phải, với BCG, H37Rv và chủng X). <b>Khối cam A đến D</b>: các locus MIRU, định típ bằng PCR; kích thước băng cho biết số lần lặp (phía dưới). <b>Vùng gạch sọc</b>: locus DR dùng cho spoligotyping, thể hiện bằng dải chấm 43 spacer ở đáy slide.</p><p>Slide ghi bài báo năm 2004; PubMed ghi N Engl J Med 2003;349:1149.</p>",
  refs=[PM(13679530), PM(9157152)])

S(23, "Spoligotyping", "Spoligotyping", "v3",
  "<p>The <b>direct repeat (DR) locus</b> holds identical short repeats separated by unique <b>spacers</b>. Strains differ in which spacers are present, largely because blocks have been deleted during evolution. PCR with primers in the repeats amplifies all spacers present; the products hybridise to a membrane carrying 43 spacer probes. Each spacer gives a dot (1) or a blank (0), so an isolate becomes a 43-digit binary code that can be searched in databases such as SITVITWEB.</p><p>It is fast and works on little DNA, even directly from specimens, and it identifies lineages well. Because it reads one small locus, it over-clusters, so it is paired with MIRU-VNTR.</p>",
  "<p><b>Locus lặp trực tiếp (DR)</b> gồm các đoạn lặp ngắn giống nhau xen giữa các <b>spacer</b> riêng biệt. Các chủng khác nhau ở spacer nào còn hiện diện, chủ yếu do từng khối bị mất trong tiến hóa. PCR với mồi đặt ở đoạn lặp khuếch đại mọi spacer có mặt; sản phẩm lai với màng gắn 43 mẫu dò spacer. Mỗi spacer cho một chấm (1) hoặc ô trống (0), nên mỗi chủng trở thành mã nhị phân 43 chữ số, tra được trong cơ sở dữ liệu như SITVITWEB.</p><p>Kỹ thuật nhanh, cần ít DNA, làm được trực tiếp từ bệnh phẩm, và nhận diện dòng tốt. Vì chỉ đọc một locus nhỏ nên nó gộp cụm quá mức, do đó thường đi cùng MIRU-VNTR.</p>",
  why=("It links a strain to a lineage or family (Beijing, EAI, LAM) in one simple test.",
       "Nó gắn một chủng với dòng hay họ (Beijing, EAI, LAM) chỉ bằng một xét nghiệm đơn giản."),
  ex=[E("An isolate hybridises with spacers 35 to 43 only, spacers 1 to 34 being blank. How many positions are 1 in its 43-digit code, and which well-known family shows this pattern?",
        "Một chủng chỉ lai với spacer 35 đến 43, còn spacer 1 đến 34 trống. Mã 43 chữ số có bao nhiêu vị trí bằng 1, và họ nào nổi tiếng với mẫu này?",
        "Spacers 35 to 43 are 43 − 35 + 1 = 9 positions, so nine digits are 1 and 34 are 0. This deletion of spacers 1 to 34 is the classical signature of the Beijing family (lineage 2).",
        "Spacer 35 đến 43 là 43 − 35 + 1 = 9 vị trí, vậy chín chữ số là 1 và 34 chữ số là 0. Mất spacer 1 đến 34 là dấu hiệu kinh điển của họ Beijing (dòng 2).")],
  refs=[PM(9157152), PM(23029091)])

S(24, "MIRU-VNTR typing", "Định típ MIRU-VNTR", "v3",
  "<p><b>MIRU-VNTR</b> counts tandem repeats at several separate loci. PCR amplifies each locus; the product length gives the repeat number. The numbers are written in a fixed order, giving a code of 12, 15 or 24 characters. The 15-locus set is the proposed routine standard and the 24-locus set gives higher resolution.</p><p>In the table, rows with identical codes form clusters. Cluster 1 and cluster 2 differ at only two positions, so they are close relatives but not the same genotype. Dashes are loci without a result; they should not be read as a difference without repeating the PCR.</p>",
  "<p><b>MIRU-VNTR</b> đếm số lần lặp liên tiếp tại nhiều locus riêng rẽ. PCR khuếch đại từng locus; độ dài sản phẩm cho biết số lần lặp. Các số được ghi theo thứ tự cố định, tạo mã 12, 15 hoặc 24 ký tự. Bộ 15 locus được đề xuất làm chuẩn thường quy, bộ 24 locus cho độ phân giải cao hơn.</p><p>Trong bảng, các hàng có mã giống hệt nhau tạo thành cụm. Cụm 1 và cụm 2 chỉ khác nhau ở hai vị trí, nên họ hàng gần nhưng không cùng kiểu gen. Dấu gạch là locus không có kết quả; không được coi là khác biệt nếu chưa làm lại PCR.</p>",
  why=("It gives portable digital genotypes with higher resolution than spoligotyping.",
       "Cho kiểu gen dạng số dễ trao đổi, độ phân giải cao hơn spoligotyping."),
  ex=[E("Cluster 1 is 224325143324233534423473 and cluster 2 is 224325143324234534423463. At which positions do they differ, and are they one cluster?",
        "Cụm 1 là 224325143324233534423473, cụm 2 là 224325143324234534423463. Chúng khác ở vị trí nào và có cùng một cụm không?",
        "Position 15 (3 versus 4) and position 23 (7 versus 6). With a definition requiring identical patterns they are two clusters. The two-locus difference suggests a shared recent ancestor, which WGS could resolve.",
        "Vị trí 15 (3 so với 4) và vị trí 23 (7 so với 6). Theo định nghĩa cụm yêu cầu mẫu giống hệt, đây là hai cụm. Khác hai locus gợi ý tổ tiên chung gần, WGS có thể làm rõ."),
     E("Why does adding loci from 12 to 24 lower the clustering rate?",
        "Vì sao tăng từ 12 lên 24 locus làm giảm tỷ lệ gộp cụm?",
        "More loci give more chances to detect a difference, so isolates that only looked identical at 12 loci are split. This removes false clusters and therefore lowers the apparent share of recent transmission.",
        "Nhiều locus hơn thì nhiều cơ hội phát hiện khác biệt hơn, nên các chủng chỉ giống nhau ở 12 locus sẽ bị tách ra. Cụm giả bị loại, tỷ lệ lây truyền gần đây biểu kiến giảm xuống.")],
  refs=[PM(17005759), PM(23029091)])

S(25, "Whole-genome sequencing", "Giải trình tự toàn bộ gen", "v3",
  "<p>WGS compares isolates across the 4.4 million bp genome, mainly by <b>single nucleotide polymorphisms</b> (SNPs). Two human-adapted MTB strains differ on average by about 1,200 SNPs, yet recently linked cases differ by very few: one study found a rate of about 0.5 SNP per genome per year, and most household or same-patient pairs differed by 5 SNPs or fewer. That contrast is what makes WGS so sharp for outbreaks.</p><p>The figure shows sequencing by synthesis: fluorescent, reversibly terminated nucleotides are added one cycle at a time and imaged; paired-end reads come from both ends of each fragment. The laser wording (530 and 660 nm, two cameras) appears to describe another Illumina instrument; MiSeq documentation describes LED excitation.</p>",
  "<p>WGS so sánh các chủng trên toàn bộ 4,4 triệu cặp base, chủ yếu qua <b>đa hình đơn nucleotide</b> (SNP). Hai chủng MTB ở người trung bình khác nhau khoảng 1.200 SNP, nhưng các ca mới liên quan khác nhau rất ít: một nghiên cứu ước tính tốc độ khoảng 0,5 SNP mỗi bộ gen mỗi năm, và đa số cặp mẫu cùng bệnh nhân hoặc cùng hộ khác nhau không quá 5 SNP. Chính sự tương phản đó khiến WGS rất sắc bén khi điều tra ổ dịch.</p><p>Hình minh họa giải trình tự bằng tổng hợp: nucleotide gắn huỳnh quang, kết thúc thuận nghịch, được thêm từng chu kỳ rồi chụp ảnh; đọc hai đầu (paired-end) nghĩa là đọc từ cả hai phía của mỗi đoạn. Mô tả laser (530 và 660 nm, hai camera) có vẻ thuộc một máy Illumina khác; tài liệu MiSeq mô tả nguồn kích thích bằng LED.</p>",
  why=("One data set answers transmission, lineage and many resistance questions at once.",
       "Một bộ dữ liệu trả lời cùng lúc câu hỏi về lây truyền, dòng và nhiều câu hỏi kháng thuốc."),
  ex=[E("Two strains differ by 1,200 SNPs. What fraction of a 4.4 million bp genome is that? Can they belong to the same recent transmission chain?",
        "Hai chủng khác nhau 1.200 SNP. Tỷ lệ này là bao nhiêu trên bộ gen 4,4 triệu bp? Chúng có thể cùng một chuỗi lây gần đây không?",
        "1,200 / 4,400,000 = 0.027%. No. At about 0.5 SNP per genome per year, recently linked cases differ by only a handful of SNPs.",
        "1.200 / 4.400.000 = 0,027%. Không. Với khoảng 0,5 SNP mỗi bộ gen mỗi năm, các ca mới liên quan chỉ khác nhau vài SNP.")],
  refs=[PM(25453224), PM(23158499), "https://knowledge.illumina.com/instrumentation/miseq/instrumentation-miseq-reference_material-list/000003757"])

S(26, "Reading a WGS variant table", "Đọc bảng biến thể WGS", "v3",
  "<p>Each row is a variant position in H37Rv coordinates, with its gene, the reference and alternative alleles, the effect (synonymous, non-synonymous, intergenic) and the base found in clusters I, II, IIIA, IIIB and IIIC. Grey cells carry the alternative allele. Read down the columns: some variants are shared by I and II, many are private to I or to II, and a block at the bottom is shared by the three III subgroups.</p><p>Synonymous SNPs keep the amino acid, so they are useful neutral markers; non-synonymous ones may change function. The slide does not name the study behind this table.</p>",
  "<p>Mỗi hàng là một vị trí biến thể theo tọa độ H37Rv, gồm gen, allele tham chiếu và thay thế, hệ quả (đồng nghĩa, sai nghĩa, ngoài gen) và base ở các cụm I, II, IIIA, IIIB, IIIC. Ô xám mang allele thay thế. Đọc theo cột: một số biến thể chung cho I và II, nhiều biến thể riêng của I hoặc II, và khối dưới cùng chung cho cả ba phân nhóm III.</p><p>SNP đồng nghĩa giữ nguyên axit amin nên là dấu chuẩn trung tính tốt; SNP sai nghĩa có thể làm đổi chức năng. Slide không ghi nghiên cứu nguồn của bảng.</p>",
  why=("This is what WGS output looks like when used to separate clusters.",
       "Đây là dạng kết quả WGS khi dùng để tách các cụm."),
  ex=[E("In the visible table, 3 rows are alternative in both I and II, 13 only in I, 15 only in II, and 6 in all of IIIA to IIIC. How many SNPs separate cluster I from cluster II, and do they look like one recent transmission chain?",
        "Trong phần bảng nhìn thấy, 3 hàng có allele thay thế ở cả I và II, 13 hàng chỉ ở I, 15 hàng chỉ ở II, và 6 hàng ở cả IIIA đến IIIC. Cụm I và cụm II cách nhau bao nhiêu SNP, có giống một chuỗi lây gần đây không?",
        "Shared variants do not separate them, so the distance is 13 + 15 = 28 SNPs. This is far above the 5 SNPs seen in most linked pairs, so I and II are unlikely to be one recent chain.",
        "Biến thể chung không phân tách hai cụm, nên khoảng cách là 13 + 15 = 28 SNP. Con số này cao hơn nhiều mức 5 SNP ở đa số cặp có liên quan, nên I và II khó là cùng một chuỗi lây gần đây.")],
  refs=[PM(23158499), PM(9634230)])

S(27, "Interpreting clustered and unique isolates", "Diễn giải chủng gộp cụm và chủng đơn lẻ", "v3",
  "<p>The logic of molecular epidemiology. Type every isolate, then split them. <b>Clustered</b> isolates (same genotype in two or more patients) point to <b>recent transmission</b>, in hospitals, households or the community. <b>Unique</b> isolates point mainly to <b>reactivation</b> of an infection acquired long ago, or to strains imported from elsewhere. In a San Francisco study, RFLP clustering showed that nearly a third of new cases came from recent infection, while contact tracing had linked only a small part of them.</p><p><b>Likely error on the slide</b>: <i>Endogenous strains</i> is drawn as a branch of clustered isolates. Endogenous disease means reactivation, which normally goes with unique isolates. Clusters can also arise without recent transmission, for instance when a strain is common (endemic) in an area or the method has low resolution. <i>Hoursehold</i> should read <i>Household</i>.</p>",
  "<p>Logic của dịch tễ học phân tử. Định típ mọi chủng rồi chia nhóm. Chủng <b>gộp cụm</b> (cùng kiểu gen ở từ hai bệnh nhân) gợi ý <b>lây truyền gần đây</b>, trong bệnh viện, hộ gia đình hoặc cộng đồng. Chủng <b>đơn lẻ</b> chủ yếu gợi ý <b>tái hoạt</b> nhiễm khuẩn mắc từ lâu, hoặc chủng du nhập. Một nghiên cứu ở San Francisco cho thấy qua gộp cụm RFLP rằng gần một phần ba ca mới là do nhiễm gần đây, trong khi truy vết tiếp xúc chỉ liên kết được một phần nhỏ.</p><p><b>Nhiều khả năng slide sai</b>: <i>Endogenous strains</i> (chủng nội sinh) được vẽ là nhánh của chủng gộp cụm. Bệnh nội sinh nghĩa là tái hoạt, thường đi với chủng đơn lẻ. Cụm cũng có thể xuất hiện mà không có lây gần đây, ví dụ khi một chủng phổ biến (lưu hành) tại địa phương hoặc phương pháp có độ phân giải thấp. <i>Hoursehold</i> phải là <i>Household</i>.</p>",
  why=("This one diagram is how a genotype becomes a public-health conclusion.",
       "Chính sơ đồ này biến một kiểu gen thành kết luận y tế công cộng."),
  ex=[E("Of 100 isolates, 40 fall into 10 clusters and 60 are unique. Using the n minus one method (one source case per cluster), what proportion is due to recent transmission?",
        "Trong 100 chủng, 40 chủng thuộc 10 cụm và 60 chủng đơn lẻ. Theo phương pháp n trừ một (mỗi cụm có một ca nguồn), tỷ lệ do lây gần đây là bao nhiêu?",
        "(40 − 10) / 100 = 30%. Each cluster's first case is assumed to be reactivation; the remaining 30 are secondary cases. Incomplete sampling would make this an underestimate.",
        "(40 − 10) / 100 = 30%. Ca đầu của mỗi cụm được coi là tái hoạt; 30 ca còn lại là ca thứ phát. Lấy mẫu không đầy đủ sẽ làm ước tính này thấp hơn thực tế.")],
  refs=[PM(7910661), PM(13679530), PM(23158499)])

S(28, "Global lineages of M. tuberculosis", "Các dòng M. tuberculosis trên thế giới", "v3",
  "<p>The tree (Coscolla and Gagneux 2014) shows the MTB complex. Human-adapted lineages: <b>1</b> Indo-Oceanic (EAI), <b>2</b> East Asian (includes Beijing), <b>3</b> East African-Indian (CAS), <b>4</b> Euro-American (LAM, Haarlem, T and others), <b>5</b> and <b>6</b> West African, <b>7</b> Ethiopia. Lineages 2, 3 and 4 share the TbD1 deletion and are often called modern. Labels such as RD9 or RD105 are large deletions used as irreversible markers.</p><p>Lineages 2 and 4 are the most widespread. Update: lineages 8 and 9 have been described since this figure. Spelling: <i>M. canettii</i>, <i>M. orygis</i>.</p>",
  "<p>Cây phát sinh (Coscolla và Gagneux 2014) thể hiện phức hợp MTB. Các dòng thích nghi ở người: <b>1</b> Ấn Độ Dương (EAI), <b>2</b> Đông Á (gồm Beijing), <b>3</b> Đông Phi và Ấn Độ (CAS), <b>4</b> Âu Mỹ (LAM, Haarlem, T và các họ khác), <b>5</b> và <b>6</b> Tây Phi, <b>7</b> Ethiopia. Dòng 2, 3, 4 cùng mất đoạn TbD1 và thường gọi là dòng hiện đại. Các nhãn như RD9, RD105 là mất đoạn lớn dùng làm dấu chuẩn không đảo ngược.</p><p>Dòng 2 và 4 lan rộng nhất. Cập nhật: sau hình này đã mô tả thêm dòng 8 và 9. Chính tả đúng: <i>M. canettii</i>, <i>M. orygis</i>.</p>",
  why=("Lineage affects virulence, transmission and resistance patterns, and Viet Nam carries lineages 1, 2 and 4.",
       "Dòng ảnh hưởng độc lực, lây truyền và kiểu kháng thuốc; Việt Nam lưu hành các dòng 1, 2 và 4."),
  ex=[E("Match each family to its lineage number: Beijing, EAI, CAS, LAM.",
        "Ghép mỗi họ với số dòng: Beijing, EAI, CAS, LAM.",
        "Beijing: lineage 2. EAI: lineage 1. CAS: lineage 3. LAM: lineage 4.",
        "Beijing: dòng 2. EAI: dòng 1. CAS: dòng 3. LAM: dòng 4.")],
  refs=[PM(25453224), PM(32518235), PM(33555243)])

S(29, "Spoligotypes in northern Vietnam", "Spoligotype ở miền Bắc Việt Nam", "v2",
  "<p>This comes from Nguyen VA and colleagues, PLoS One 2012, on 221 isolates from the northern delta. Beijing and EAI each made up 38.5%. Spoligotyping gave 53 patterns; 15 of them, covering 21 isolates, were absent from SITVITWEB and named nvn1 to nvn15. The network shows EAI (blue) and Beijing (red) as two large, separate groups.</p><p>The study associated the local EAI4-VNM sub-lineage with older patients, and Beijing with younger urban patients and high clustering, which the authors read as Beijing gradually replacing the local lineage. That is an inference from a cross-sectional sample.</p>",
  "<p>Dữ liệu của Nguyen VA và cộng sự, PLoS One 2012, trên 221 chủng ở đồng bằng Bắc Bộ. Beijing và EAI mỗi nhóm chiếm 38,5%. Spoligotyping cho 53 mẫu; 15 mẫu trong đó, gồm 21 chủng, không có trong SITVITWEB và được đặt tên nvn1 đến nvn15. Sơ đồ mạng cho thấy EAI (xanh) và Beijing (đỏ) là hai nhóm lớn tách biệt.</p><p>Nghiên cứu thấy phân dòng địa phương EAI4-VNM liên quan người cao tuổi, còn Beijing liên quan người trẻ ở đô thị và tỷ lệ gộp cụm cao; tác giả diễn giải là Beijing đang dần thay thế dòng địa phương. Đây là suy luận từ mẫu cắt ngang.</p>",
  ex=[E("15 of 53 spoligotypes, covering 21 of 221 isolates, were new to the database. Express both as percentages and explain why they differ.",
        "15 trong 53 spoligotype, gồm 21 trong 221 chủng, chưa có trong cơ sở dữ liệu. Tính cả hai tỷ lệ và giải thích vì sao khác nhau.",
        "15 / 53 = 28% of patterns but 21 / 221 = 9.5% of isolates. The new patterns are mostly single isolates, while the common patterns are already catalogued.",
        "15 / 53 = 28% số mẫu nhưng 21 / 221 = 9,5% số chủng. Các mẫu mới đa phần chỉ có một chủng, còn mẫu phổ biến đã được ghi nhận sẵn.")],
  refs=[PM(23029091)])

# ---------------------------------------------------------------- evolution of resistance
S(30, "Part 2: evolution of drug resistance", "Phần 2: tiến hóa kháng thuốc", "v2",
  "<p>From here the question changes from <i>who infected whom</i> to <i>how resistance arose</i>. Keep one fact in mind: in MTB, clinically important resistance comes mainly from <b>chromosomal mutations</b> (and small insertions or deletions) selected by drug exposure, then passed on vertically. It is not driven by plasmid transfer as in many bacteria of Lecture 1.</p>",
  "<p>Từ đây câu hỏi chuyển từ <i>ai lây cho ai</i> sang <i>kháng thuốc hình thành thế nào</i>. Cần nhớ: ở MTB, kháng thuốc có ý nghĩa lâm sàng chủ yếu do <b>đột biến trên nhiễm sắc thể</b> (kể cả chèn, mất đoạn nhỏ) được chọn lọc khi tiếp xúc thuốc, rồi truyền dọc cho thế hệ sau. Nó không do truyền plasmid như ở nhiều vi khuẩn trong Bài 1.</p>",
  refs=[PM(24962424), PM(27784885)])

S(31, "A history of anti-TB drugs and regimens", "Lịch sử thuốc và phác đồ chống lao", "v2",
  "<p>The timeline carries a lesson. The first randomised trial used <b>streptomycin alone</b> and resistance emerged, which established the rule of combination therapy. Regimens then shortened as better drugs arrived: 24 months (streptomycin, PAS, isoniazid), 18 months with ethambutol, 9 to 12 months with rifampicin, 6 to 8 months with pyrazinamide.</p><p>The codes at the right are now named drugs: TMC-207 is bedaquiline (FDA 2012), OPC-67683 is delamanid (EU 2014), PA-824 is pretomanid (FDA 2019). The question mark over a 2 to 4 month regimen is partly answered: WHO now lists a 4-month regimen for susceptible TB and 6-month regimens for MDR/RR-TB.</p>",
  "<p>Dòng thời gian mang một bài học. Thử nghiệm ngẫu nhiên đầu tiên chỉ dùng <b>streptomycin đơn độc</b> và kháng thuốc xuất hiện, từ đó hình thành nguyên tắc phối hợp thuốc. Phác đồ ngắn dần khi có thuốc tốt hơn: 24 tháng (streptomycin, PAS, isoniazid), 18 tháng với ethambutol, 9 đến 12 tháng với rifampicin, 6 đến 8 tháng với pyrazinamide.</p><p>Các mã bên phải nay đã có tên: TMC-207 là bedaquiline (FDA 2012), OPC-67683 là delamanid (EU 2014), PA-824 là pretomanid (FDA 2019). Dấu hỏi về phác đồ 2 đến 4 tháng đã được trả lời một phần: WHO hiện có phác đồ 4 tháng cho lao nhạy thuốc và phác đồ 6 tháng cho MDR/RR-TB.</p>",
  ex=[E("Why does monotherapy select resistance while a four-drug combination usually does not?",
        "Vì sao đơn trị liệu chọn lọc ra kháng thuốc còn phối hợp bốn thuốc thường thì không?",
        "A large bacillary population already contains rare mutants resistant to any one drug; a single drug kills the rest and lets them grow. Resistance to several drugs at once needs several independent mutations in the same cell, and the chance is roughly the product of the individual rates, so it is far rarer. Irregular intake recreates monotherapy in effect.",
        "Quần thể vi khuẩn lớn đã có sẵn các đột biến hiếm kháng một thuốc bất kỳ; dùng một thuốc sẽ diệt phần còn lại và để chúng phát triển. Kháng đồng thời nhiều thuốc cần nhiều đột biến độc lập trong cùng một tế bào, xác suất xấp xỉ tích các tần số riêng nên rất hiếm. Uống thuốc không đều thực chất tái tạo đơn trị liệu.")],
  refs=[PM(24962424), PM(20488518), WHOMOD4])

S(32, "Phenotypic drug susceptibility testing", "Kháng sinh đồ kiểu hình", "v3",
  "<p><b>Phenotypic DST</b> asks directly whether the bacteria grow with the drug. Sputum is cultured, the MTB isolate is then exposed to the drug in medium at a set <b>critical concentration</b>: growth means resistant, inhibition means susceptible. Because it measures behaviour, it can detect resistance whatever the mechanism. Its drawbacks are that it needs two rounds of culture, weeks of time and a biosafety laboratory, and results for some drugs are variable.</p>",
  "<p><b>Kháng sinh đồ kiểu hình</b> hỏi trực tiếp: vi khuẩn có mọc khi có thuốc không? Đờm được nuôi cấy, sau đó chủng MTB được cấy vào môi trường chứa thuốc ở một <b>nồng độ tới hạn</b>: mọc là kháng, bị ức chế là nhạy. Vì đo hành vi nên phát hiện được kháng thuốc bất kể cơ chế. Nhược điểm là cần hai lần nuôi cấy, mất nhiều tuần, cần phòng an toàn sinh học, và kết quả với một số thuốc dao động.</p>",
  why=("It remains the phenotypic reference against which every molecular test is judged.",
       "Đây vẫn là chuẩn kiểu hình để đánh giá mọi xét nghiệm phân tử."),
  ex=[E("A molecular test finds no resistance mutation but the isolate grows on drug-containing medium. Give two explanations.",
        "Xét nghiệm phân tử không thấy đột biến kháng nhưng chủng vẫn mọc trên môi trường có thuốc. Nêu hai cách giải thích.",
        "(1) The resistance is caused by a mutation or mechanism the test does not cover. (2) The sample is mixed or contains a small resistant subpopulation below the test's detection level. A laboratory error should also be excluded by repeating.",
        "(1) Kháng thuốc do đột biến hoặc cơ chế mà xét nghiệm không bao phủ. (2) Mẫu lẫn nhiều quần thể, có phân quần thể kháng nhỏ dưới ngưỡng phát hiện. Cần làm lại để loại trừ sai sót phòng xét nghiệm.")],
  refs=[PM(24962424), PM(35373160)])

S(33, "Molecular detection of resistance", "Phát hiện kháng thuốc bằng phân tử", "v3",
  "<p><b>Genotypic DST</b> looks for the mutations instead of waiting for growth. The circle maps resistance-associated genes on the chromosome. Core pairs to know: rifampicin, <i>rpoB</i>; isoniazid, <i>katG</i> and the <i>inhA</i> promoter; fluoroquinolones, <i>gyrA/gyrB</i>; aminoglycosides, <i>rrs</i>; pyrazinamide, <i>pncA</i>; ethambutol, <i>embB</i>; streptomycin, <i>rpsL</i>; bedaquiline, <i>Rv0678</i> and <i>atpE</i>.</p><p>Three technologies: molecular beacons (fluorescent hairpin probes), line probe assays (hybridisation strips) and sequencing. WHO publishes a catalogue that grades which mutations really predict resistance, because not every variant in these genes matters.</p>",
  "<p><b>Kháng sinh đồ kiểu gen</b> tìm đột biến thay vì chờ vi khuẩn mọc. Vòng tròn là bản đồ các gen liên quan kháng thuốc trên nhiễm sắc thể. Các cặp cốt lõi: rifampicin, <i>rpoB</i>; isoniazid, <i>katG</i> và vùng khởi động <i>inhA</i>; fluoroquinolone, <i>gyrA/gyrB</i>; aminoglycoside, <i>rrs</i>; pyrazinamide, <i>pncA</i>; ethambutol, <i>embB</i>; streptomycin, <i>rpsL</i>; bedaquiline, <i>Rv0678</i> và <i>atpE</i>.</p><p>Ba công nghệ: molecular beacon (mẫu dò kẹp tóc phát huỳnh quang), lai mẫu dò trên băng (line probe assay) và giải trình tự. WHO công bố danh mục phân hạng đột biến nào thực sự dự đoán kháng thuốc, vì không phải biến thể nào ở các gen này cũng có ý nghĩa.</p>",
  why=("This gene-drug map underlies every rapid test in the next five slides and many exam questions.",
       "Bản đồ gen và thuốc này là nền của mọi xét nghiệm nhanh ở năm slide tiếp theo và nhiều câu hỏi thi."),
  ex=[E("Name the gene you would inspect first for resistance to rifampicin, isoniazid, moxifloxacin, amikacin and pyrazinamide.",
        "Nêu gen cần kiểm tra trước tiên đối với kháng rifampicin, isoniazid, moxifloxacin, amikacin và pyrazinamide.",
        "Rifampicin: rpoB. Isoniazid: katG, then the inhA promoter. Moxifloxacin: gyrA (and gyrB). Amikacin: rrs. Pyrazinamide: pncA.",
        "Rifampicin: rpoB. Isoniazid: katG, rồi vùng khởi động inhA. Moxifloxacin: gyrA (và gyrB). Amikacin: rrs. Pyrazinamide: pncA.")],
  refs=[PM(35373160), PM(24962424)])

S(34, "GeneXpert MTB/RIF", "GeneXpert MTB/RIF", "v3",
  "<p>Xpert is a cartridge that does sample processing, semi-nested real-time PCR of <i>rpoB</i> and detection in a closed system. <b>Molecular beacons</b> are hairpin probes: folded, the quencher silences the fluorophore; bound to their exact target, they open and glow. A mutation in the probed region disturbs binding, which signals rifampicin resistance.</p><p>In the pivotal 2010 study, one test detected 98.2% of smear-positive and 72.5% of smear-negative culture-positive TB, with 99.2% specificity, in under two hours. Those figures sit at the top of the slide's ranges. Remember that Xpert says nothing about isoniazid or other drugs.</p>",
  "<p>Xpert là hộp xét nghiệm tự xử lý mẫu, chạy real-time PCR bán lồng gen <i>rpoB</i> và phát hiện trong một hệ kín. <b>Molecular beacon</b> là mẫu dò hình kẹp tóc: khi gập, chất dập tắt làm chất huỳnh quang không sáng; khi gắn đúng đích, mẫu dò mở ra và phát sáng. Đột biến trong vùng khảo sát làm rối loạn sự gắn, báo hiệu kháng rifampicin.</p><p>Trong nghiên cứu nền tảng năm 2010, một lần xét nghiệm phát hiện 98,2% lao soi dương và 72,5% lao soi âm (cấy dương), độ đặc hiệu 99,2%, trong chưa đến hai giờ. Các số này nằm ở mức trên của các khoảng trên slide. Nhớ rằng Xpert không cho biết gì về isoniazid hay thuốc khác.</p>",
  why=("It moved diagnosis and rifampicin testing to peripheral laboratories.",
       "Nó đưa chẩn đoán và thử kháng rifampicin xuống phòng xét nghiệm tuyến cơ sở."),
  ex=[E("Xpert reports MTB detected, rifampicin resistance not detected. Can you conclude the strain is drug-susceptible?",
        "Xpert trả kết quả có MTB, không phát hiện kháng rifampicin. Có kết luận được chủng nhạy thuốc không?",
        "No. It only examines the rifampicin target region. Isoniazid resistance (katG, inhA) and all second-line resistance are not tested, and isoniazid resistance often arises before rifampicin resistance.",
        "Không. Xét nghiệm chỉ khảo sát vùng đích của rifampicin. Kháng isoniazid (katG, inhA) và mọi kháng thuốc hàng hai không được kiểm tra, mà kháng isoniazid thường xuất hiện trước kháng rifampicin.")],
  refs=[PM(20825313), PM(26418737)])

S(35, "Xpert MTB/RIF Ultra: what changed", "Xpert MTB/RIF Ultra: điểm mới", "v3",
  "<p>Three changes raise sensitivity and reliability: (1) extra <b>multi-copy targets</b>, IS6110 and IS1081, so there is more template per bacterium; (2) a larger reaction volume, 50 instead of 25 microlitres; (3) rifampicin resistance read by <b>melting-curve analysis</b>. The limit of detection for H37Rv fell to 15.6 CFU/ml from 112.6 with Xpert in the development study; the slide quotes 20 versus 130.</p><p>Fewer bacteria are needed for a positive result, which helps smear-negative and HIV-positive patients. ⚠️ CHƯA XÁC MINH: the example <i>rpoB 533 C to G</i>; the well-known codon 533 variant, Leu533Pro, is a T to C change (CTG to CCG), so check the notation with the lecturer.</p>",
  "<p>Ba thay đổi làm tăng độ nhạy và độ tin cậy: (1) thêm <b>đích nhiều bản sao</b> IS6110 và IS1081, nên mỗi vi khuẩn cho nhiều khuôn hơn; (2) thể tích phản ứng lớn hơn, 50 thay vì 25 microlit; (3) đọc kháng rifampicin bằng <b>phân tích đường nóng chảy</b>. Trong nghiên cứu phát triển, giới hạn phát hiện với H37Rv giảm còn 15,6 CFU/ml so với 112,6 của Xpert; slide nêu 20 so với 130.</p><p>Cần ít vi khuẩn hơn để cho kết quả dương, có lợi cho bệnh nhân soi âm và nhiễm HIV. ⚠️ CHƯA XÁC MINH: ví dụ <i>rpoB 533 C sang G</i>; biến thể nổi tiếng ở codon 533 là Leu533Pro, là thay đổi T sang C (CTG thành CCG), nên hỏi lại giảng viên về ký hiệu này.</p>",
  why=("It shows how assay design (target copy number, volume, readout) sets the detection limit.",
       "Cho thấy thiết kế xét nghiệm (số bản sao đích, thể tích, cách đọc) quyết định giới hạn phát hiện."),
  ex=[E("Why does targeting IS6110 improve detection, and why can it not be used to call rifampicin resistance?",
        "Vì sao nhắm IS6110 giúp phát hiện tốt hơn, và vì sao không dùng nó để gọi kháng rifampicin?",
        "IS6110 is often present in several copies per cell, so even few bacilli give enough template. It is unrelated to the rifampicin target; resistance is read from rpoB, a single-copy gene, so very low-load samples may be MTB-positive with an indeterminate resistance result. Strains with no IS6110 copies also exist, so rpoB and IS1081 remain useful.",
        "IS6110 thường có nhiều bản sao trong mỗi tế bào nên ít vi khuẩn vẫn đủ khuôn. Nó không liên quan đích của rifampicin; kháng thuốc đọc từ rpoB là gen một bản sao, nên mẫu rất ít vi khuẩn có thể dương tính MTB mà kết quả kháng thuốc không xác định. Cũng có chủng không có IS6110, vì vậy rpoB và IS1081 vẫn cần thiết.")],
  refs=[PM(28851844), PM(29198911)])

S(36, "Ultra: sensitivity gained, specificity lost", "Ultra: tăng độ nhạy, giảm độ đặc hiệu", "v3",
  "<p>Data from Dorman and colleagues (the journal is Lancet Infectious Diseases, 2018). Against culture, Ultra versus Xpert: all culture-positive 88% versus 83%; smear-negative 63% versus 46%; HIV-positive 90% versus 77%. Specificity fell from 98% to 96%, and in people with a previous TB episode from 98% to 93%.</p><p>The likely reason for the loss: a more sensitive test also picks up DNA left from dead bacilli after past treatment, which culture scores as negative. So a weak (trace) positive in a previously treated person needs clinical judgement.</p>",
  "<p>Số liệu của Dorman và cộng sự (tạp chí là Lancet Infectious Diseases, 2018). So với nuôi cấy, Ultra so với Xpert: mọi ca cấy dương 88% so với 83%; soi âm 63% so với 46%; HIV dương 90% so với 77%. Độ đặc hiệu giảm từ 98% còn 96%, và ở người từng mắc lao giảm từ 98% còn 93%.</p><p>Lý do khả dĩ: xét nghiệm nhạy hơn cũng bắt được DNA còn sót từ vi khuẩn đã chết sau đợt điều trị trước, trong khi nuôi cấy cho âm tính. Vì vậy kết quả dương yếu (trace) ở người đã từng điều trị cần cân nhắc lâm sàng.</p>",
  why=("It is the clearest example of the sensitivity-specificity trade-off in this course.",
       "Đây là ví dụ rõ nhất trong môn về đánh đổi giữa độ nhạy và độ đặc hiệu."),
  ex=[E("Test 1,000 people, of whom 100 have TB. Using sensitivity 83% and specificity 98% for Xpert, and 88% and 96% for Ultra, compute true positives, false positives and positive predictive value for each.",
        "Xét nghiệm 1.000 người, trong đó 100 người mắc lao. Với Xpert độ nhạy 83%, đặc hiệu 98%; Ultra 88% và 96%. Tính dương tính thật, dương tính giả và giá trị tiên đoán dương.",
        "Xpert: TP = 83, FP = 2% of 900 = 18, PPV = 83/101 = 82%. Ultra: TP = 88, FP = 4% of 900 = 36, PPV = 88/124 = 71%. Ultra finds 5 more true cases at the cost of 18 more false positives. The balance shifts with prevalence.",
        "Xpert: TP = 83, FP = 2% của 900 = 18, PPV = 83/101 = 82%. Ultra: TP = 88, FP = 4% của 900 = 36, PPV = 88/124 = 71%. Ultra tìm thêm 5 ca thật, đổi lại thêm 18 dương tính giả. Cán cân thay đổi theo tỷ lệ hiện mắc.")],
  refs=[PM(29198911)])

S(37, "Line probe assays for first-line drugs", "Xét nghiệm lai băng cho thuốc hàng một", "v3",
  "<p>A <b>line probe assay</b> amplifies the target genes and hybridises the product to a strip of probes. Each gene has wild-type and mutant probes: resistance is inferred when a <b>wild-type band disappears</b> or a <b>mutant band appears</b>. GenoType MTBDRplus reads <i>rpoB</i> (rifampicin) and <i>katG</i> and <i>inhA</i> (isoniazid), so it identifies MDR-TB directly. WHO endorsed it in 2008.</p><p>Barnard and colleagues, on smear-positive sputum: rifampicin 98.9% sensitivity and 99.4% specificity; isoniazid 94.2% and 99.7%. A later meta-analysis pooled 96.7% and 98.8% for rifampicin and 90.2% and 99.2% for isoniazid. The photograph on the slide shows a GeneXpert instrument, not the strip assay.</p>",
  "<p><b>Xét nghiệm lai băng</b> (line probe assay) khuếch đại gen đích rồi lai sản phẩm với băng gắn mẫu dò. Mỗi gen có mẫu dò kiểu dại và đột biến: suy ra kháng thuốc khi <b>mất băng kiểu dại</b> hoặc <b>xuất hiện băng đột biến</b>. GenoType MTBDRplus đọc <i>rpoB</i> (rifampicin), <i>katG</i> và <i>inhA</i> (isoniazid), nên xác định trực tiếp MDR-TB. WHO công nhận năm 2008.</p><p>Barnard và cộng sự, trên đờm soi dương: rifampicin độ nhạy 98,9%, đặc hiệu 99,4%; isoniazid 94,2% và 99,7%. Phân tích gộp sau đó cho 96,7% và 98,8% với rifampicin, 90,2% và 99,2% với isoniazid. Ảnh trên slide là máy GeneXpert, không phải xét nghiệm băng.</p>",
  why=("Unlike Xpert MTB/RIF, it also detects isoniazid resistance, usually the first step towards MDR.",
       "Khác Xpert MTB/RIF, nó còn phát hiện kháng isoniazid, thường là bước đầu tiên dẫn tới MDR."),
  ex=[E("A strip shows M. tuberculosis complex positive, one rpoB wild-type band missing with no mutant band, and katG MUT1 present with katG wild type absent. Interpret.",
        "Một băng cho: phức hợp MTB dương tính, thiếu một băng rpoB kiểu dại và không có băng đột biến nào, có băng katG MUT1 và mất băng katG kiểu dại. Diễn giải.",
        "Rifampicin resistance is inferred from the missing rpoB wild-type band (the exact mutation is not identified; sequencing can name it). katG MUT1 indicates isoniazid resistance. Together: MDR-TB.",
        "Suy ra kháng rifampicin do mất băng rpoB kiểu dại (chưa biết đột biến cụ thể; giải trình tự sẽ xác định). katG MUT1 cho thấy kháng isoniazid. Kết hợp lại: MDR-TB.")],
  refs=[PM(18202343), PM(28100546)])

S(38, "Line probe assay for second-line drugs", "Xét nghiệm lai băng cho thuốc hàng hai", "v3",
  "<p><b>MTBDRsl</b> extends the strip method to fluoroquinolones (<i>gyrA</i> on the strip shown) and second-line injectables (<i>rrs</i>). The pictured version also reads <i>embB</i> for ethambutol. Pooled results from the 2014 Cochrane review for testing on culture isolates: fluoroquinolones 83% sensitivity and 98% specificity; injectables 77% and 99.5%.</p><p>Read it as: a positive result is trustworthy, a negative one does not exclude resistance. The review was later updated, and injectables no longer define XDR-TB, so today the fluoroquinolone result is the more important one.</p>",
  "<p><b>MTBDRsl</b> mở rộng phương pháp băng sang fluoroquinolone (<i>gyrA</i> trên băng trong hình) và thuốc tiêm hàng hai (<i>rrs</i>). Phiên bản trong ảnh còn đọc <i>embB</i> cho ethambutol. Kết quả gộp của tổng quan Cochrane 2014 khi xét nghiệm trên chủng nuôi cấy: fluoroquinolone độ nhạy 83%, đặc hiệu 98%; thuốc tiêm 77% và 99,5%.</p><p>Cách hiểu: kết quả dương đáng tin, kết quả âm không loại trừ được kháng thuốc. Tổng quan này sau đó đã được cập nhật, và thuốc tiêm không còn định nghĩa XDR-TB, nên hiện nay kết quả fluoroquinolone quan trọng hơn.</p>",
  why=("It identifies pre-XDR-TB quickly, which changes the regimen.",
       "Xác định nhanh pre-XDR-TB, từ đó thay đổi phác đồ."),
  ex=[E("With 83% sensitivity for fluoroquinolone resistance, how many of 200 truly resistant isolates are expected to be missed?",
        "Với độ nhạy 83% cho kháng fluoroquinolone, trong 200 chủng thực sự kháng dự kiến bỏ sót bao nhiêu?",
        "Miss rate = 100% − 83% = 17%, so 0.17 × 200 = 34 isolates. A negative result should be checked by sequencing or phenotypic testing when suspicion is high.",
        "Tỷ lệ sót = 100% − 83% = 17%, vậy 0,17 × 200 = 34 chủng. Khi nghi ngờ cao, kết quả âm cần được kiểm lại bằng giải trình tự hoặc kháng sinh đồ kiểu hình.")],
  refs=[PM(25353401), WHOXDR])

S(39, "Stepwise evolution of MDR to XDR", "Tiến hóa từng bước từ MDR đến XDR", "v3",
  "<p>A dated tree of isolates from KwaZulu-Natal (Cohen and colleagues, 2015). The x-axis is years; coloured dots on branches mark when a resistance mutation was acquired; the columns at the right record each isolate's mutations. Follow the path to the shaded Tugela Ferry XDR clone: <b>A</b> katG S315T and a gidB deletion (about 1957), <b>B</b> inhA promoter, <b>C</b> embB M306V, <b>D</b> rpoB L452P and pncA (about 1984), <b>E</b> rpoB D435G, rrs 1400 and gyrA A90V (about 1995). The outbreak was recognised in 2005.</p><p>Two conclusions: resistance accumulates <b>stepwise over decades</b>, and <b>isoniazid resistance usually comes first</b> (46 events, against 2 where rifampicin came first).</p>",
  "<p>Cây phát sinh có định niên đại của các chủng ở KwaZulu-Natal (Cohen và cộng sự, 2015). Trục ngang là năm; chấm màu trên nhánh đánh dấu lúc thu nhận đột biến kháng; các cột bên phải ghi đột biến của từng chủng. Theo đường đến dòng XDR Tugela Ferry tô xám: <b>A</b> katG S315T và mất đoạn gidB (khoảng 1957), <b>B</b> vùng khởi động inhA, <b>C</b> embB M306V, <b>D</b> rpoB L452P và pncA (khoảng 1984), <b>E</b> rpoB D435G, rrs 1400 và gyrA A90V (khoảng 1995). Ổ dịch được phát hiện năm 2005.</p><p>Hai kết luận: kháng thuốc tích lũy <b>từng bước qua nhiều thập kỷ</b>, và <b>kháng isoniazid thường đến trước</b> (46 lần, so với 2 lần rifampicin đến trước).</p>",
  why=("It shows that an XDR outbreak can be the end of a long history, not a sudden event.",
       "Cho thấy một ổ dịch XDR có thể là kết cục của quá trình dài, không phải biến cố đột ngột."),
  ex=[E("Using the dates 1957, 1984, 1995 and the 2005 outbreak, how long before the outbreak was each step, and why would a rifampicin-only rapid test have missed the first step?",
        "Dùng các mốc 1957, 1984, 1995 và ổ dịch 2005, mỗi bước xảy ra trước ổ dịch bao lâu, và vì sao xét nghiệm nhanh chỉ kiểm rifampicin sẽ bỏ sót bước đầu?",
        "48, 21 and 10 years (the paper rounds to 50, 20 and 10). The first step is isoniazid and streptomycin resistance, in katG and gidB, while the rifampicin test reads only rpoB.",
        "48, 21 và 10 năm (bài báo làm tròn 50, 20, 10). Bước đầu là kháng isoniazid và streptomycin ở katG và gidB, còn xét nghiệm rifampicin chỉ đọc rpoB.")],
  refs=[PM(26418737)])

S(40, "Resistance in the Beijing family", "Kháng thuốc trong họ Beijing", "v3",
  "<p>The figure matches Merker and colleagues, eLife 2018, on MDR isolates from Karakalpakstan, Uzbekistan. Left: the tree; middle: resistance markers for first and second-line drugs; right: compensatory mutations and a <b>transmission index</b> (number of other isolates within 10 SNPs). The <b>Central Asian outbreak (CAO)</b> clade of lineage 2 dates to about 1974.</p><p>Compare its block with the rest: nearly uniform resistance markers, compensatory mutations and dark transmission shading. In the study 96.0% of CAO isolates had at least one close neighbour, against 48.4% of other Beijing isolates. So the success is not of every Beijing strain, but of particular clades. (<i>Bejing</i> on the slide should read <i>Beijing</i>.)</p>",
  "<p>Hình khớp với bài của Merker và cộng sự, eLife 2018, về các chủng MDR ở Karakalpakstan, Uzbekistan. Trái: cây phát sinh; giữa: dấu chuẩn kháng thuốc hàng một và hàng hai; phải: đột biến bù trừ và <b>chỉ số lây truyền</b> (số chủng khác cách không quá 10 SNP). Nhánh <b>ổ dịch Trung Á (CAO)</b> thuộc dòng 2 có niên đại khoảng 1974.</p><p>So khối này với phần còn lại: dấu chuẩn kháng gần như đồng loạt, có đột biến bù trừ và sắc lây truyền đậm. Trong nghiên cứu, 96,0% chủng CAO có ít nhất một chủng láng giềng gần, so với 48,4% ở các chủng Beijing khác. Vậy thành công không thuộc về mọi chủng Beijing mà thuộc một số nhánh cụ thể. (<i>Bejing</i> trên slide phải là <i>Beijing</i>.)</p>",
  why=("It links resistance, compensation and transmission in one picture.",
       "Liên kết kháng thuốc, bù trừ và lây truyền trong một hình."),
  ex=[E("166 of 173 CAO isolates and 31 of 64 other Beijing isolates had a transmission index of at least 1. Compute both percentages. Does this prove compensatory mutations cause transmission?",
        "166 trên 173 chủng CAO và 31 trên 64 chủng Beijing khác có chỉ số lây truyền ít nhất bằng 1. Tính hai tỷ lệ. Điều này có chứng minh đột biến bù trừ gây lây truyền không?",
        "166/173 = 96.0%; 31/64 = 48.4%. It is an association, not proof: CAO strains also differ in history, resistance profile and the setting that selected them.",
        "166/173 = 96,0%; 31/64 = 48,4%. Đây là mối liên quan, không phải chứng minh: chủng CAO còn khác về lịch sử, phổ kháng thuốc và bối cảnh chọn lọc.")],
  refs=[PM(30373719), PM(24464101)])

S(41, "MDR evolution in South Africa (LAM)", "Tiến hóa MDR ở Nam Phi (LAM)", "v2",
  "<p>The same KwaZulu-Natal tree as slide 39, now labelled: these are <b>LAM</b> strains (the paper says LAM4), part of lineage 4. Use it to separate two processes. The long shared trunk and the large shaded clone are <b>transmission</b> of an already resistant strain. The scattered dots on short outer branches are <b>new acquisition</b> in individual patients. The study counted 56 independent origins of MDR and 9 of XDR, so both processes feed the epidemic.</p>",
  "<p>Vẫn là cây KwaZulu-Natal như slide 39, nay có chú thích: đây là các chủng <b>LAM</b> (bài báo ghi LAM4), thuộc dòng 4. Dùng hình để tách hai quá trình. Thân chung dài và dòng lớn tô xám là <b>lây truyền</b> một chủng đã kháng sẵn. Các chấm rải rác ở nhánh ngoài ngắn là <b>thu nhận mới</b> ở từng bệnh nhân. Nghiên cứu đếm được 56 lần MDR và 9 lần XDR xuất hiện độc lập, nên cả hai quá trình đều nuôi dịch.</p>",
  ex=[E("On a dated tree, how do you tell acquired resistance from transmitted resistance?",
        "Trên cây phát sinh có niên đại, làm sao phân biệt kháng thuốc thu nhận với kháng thuốc lây truyền?",
        "A mutation on an internal branch shared by many descendants was acquired once and then transmitted. A mutation on a single terminal branch was acquired in that lineage recently, probably during that patient's treatment.",
        "Đột biến nằm trên nhánh trong và được nhiều hậu duệ cùng mang là thu nhận một lần rồi lây đi. Đột biến chỉ ở một nhánh tận cùng là mới thu nhận trong dòng đó, có lẽ trong quá trình điều trị của chính bệnh nhân ấy.")],
  refs=[PM(26418737), PM(26597127)])

S(42, "A long MDR outbreak in Argentina", "Ổ dịch MDR kéo dài ở Argentina", "v3",
  "<p>Eldholm and colleagues (2015) sequenced 252 isolates of the Argentine outbreak strain called <b>M</b>. The tree dates the steps: katG S315T and a gidB frameshift by about 1970, rpoB S450L (so MDR) by 1973, embB G406A by 1977, pncA Q10P and rrs 1401A>G by 1979. The strain therefore had a broad resistance profile about 15 years before the outbreak was noticed in the 1990s among HIV-related MDR-TB.</p><p><b>Error on the slide</b>: these are not LAM strains. The paper places M in sub-lineage 4.1.2.1, the <b>Haarlem</b> family (still lineage 4). The other prominent Argentine MDR strain, Ra, belongs to sub-lineage 4.3, the LAM group, which may explain the mix-up.</p>",
  "<p>Eldholm và cộng sự (2015) giải trình tự 252 chủng của chủng gây ổ dịch ở Argentina tên là <b>M</b>. Cây định niên đại từng bước: katG S315T và đột biến lệch khung gidB khoảng 1970, rpoB S450L (tức đã MDR) năm 1973, embB G406A năm 1977, pncA Q10P và rrs 1401A>G năm 1979. Vậy chủng đã có phổ kháng rộng khoảng 15 năm trước khi ổ dịch được nhận ra vào thập niên 1990 trong nhóm MDR-TB liên quan HIV.</p><p><b>Slide sai</b>: đây không phải chủng LAM. Bài báo xếp M vào phân dòng 4.1.2.1, họ <b>Haarlem</b> (vẫn thuộc dòng 4). Chủng MDR nổi bật còn lại ở Argentina, tên Ra, thuộc phân dòng 4.3 (nhóm LAM), có thể là nguyên nhân gây nhầm.</p>",
  why=("A second, independent example that resistant strains can transmit for decades.",
       "Ví dụ độc lập thứ hai cho thấy chủng kháng thuốc có thể lây truyền hàng chục năm."),
  ex=[E("The strain was MDR by 1973. Which mutations made it MDR?",
        "Chủng đã MDR từ 1973. Những đột biến nào làm nó thành MDR?",
        "katG S315T (isoniazid, acquired earlier) plus rpoB S450L (rifampicin). The gidB, embB, pncA and rrs changes add other resistances but are not part of the MDR definition.",
        "katG S315T (isoniazid, có từ trước) cộng rpoB S450L (rifampicin). Các thay đổi ở gidB, embB, pncA và rrs thêm kháng thuốc khác nhưng không thuộc định nghĩa MDR.")],
  refs=[PM(25960343), PM(31628738), PM(32337252)])

S(43, "Mutation patterns in lineage 2 and lineage 4", "Kiểu đột biến ở dòng 2 và dòng 4", "v3",
  "<p>Columns are resistance and RNA polymerase genes, rows are isolates, coloured cells are mutations; the tree is blue for lineage 2 (Beijing) and red for lineage 4. The layout and the Clade A and Clade B labels correspond to Casali and colleagues (2014), 1,000 isolates from Samara, Russia; the slide gives no citation.</p><p>Lineage 2 carries far more coloured cells, concentrated in two large clades where almost every member shares the same mutations, the signature of <b>clonal expansion</b>. In that study, MDR was found in 87% of the two major clades. Clade B often has <i>rpoA/rpoC</i> compensation; clade A rarely does and instead carries an <i>rpoB</i> E761D change proposed to compensate.</p>",
  "<p>Cột là các gen kháng thuốc và gen RNA polymerase, hàng là chủng, ô màu là đột biến; cây màu xanh là dòng 2 (Beijing), màu đỏ là dòng 4. Bố cục và nhãn Clade A, Clade B tương ứng với Casali và cộng sự (2014), 1.000 chủng ở Samara, Nga; slide không trích nguồn.</p><p>Dòng 2 có nhiều ô màu hơn hẳn, tập trung trong hai nhánh lớn mà gần như mọi thành viên mang cùng đột biến, dấu hiệu của <b>bành trướng dòng vô tính</b>. Trong nghiên cứu đó, MDR chiếm 87% ở hai nhánh chính. Clade B thường có bù trừ ở <i>rpoA/rpoC</i>; clade A hiếm có và thay vào đó mang thay đổi <i>rpoB</i> E761D được cho là bù trừ.</p>",
  ex=[E("Why is a solid vertical block of the same colour different evidence from scattered short dashes?",
        "Vì sao một khối dọc đặc cùng màu là bằng chứng khác với các vạch ngắn rải rác?",
        "A solid block means many related isolates share one mutation, inherited from a common ancestor and then transmitted. Scattered dashes are independent acquisitions in individual isolates. Counting mutated isolates alone would confuse the two.",
        "Khối đặc nghĩa là nhiều chủng họ hàng cùng mang một đột biến, thừa hưởng từ tổ tiên chung rồi lan truyền. Vạch rải rác là các lần thu nhận độc lập ở từng chủng. Chỉ đếm số chủng có đột biến sẽ lẫn hai trường hợp.")],
  refs=[PM(24464101), PM(30373719)])

S(44, "Compensatory mutations", "Đột biến bù trừ", "v3",
  "<p>Resistance usually costs fitness: an altered RNA polymerase may transcribe less well. A <b>compensatory mutation</b> restores fitness while keeping resistance. It can lie in the same gene (a second change in <i>rpoB</i>) or in another one (<i>rpoA</i>, <i>rpoC</i>). Comas and colleagues showed that such strains compete better and are common among MDR isolates. Genetic background matters too: the cost of a given mutation depends on the strain carrying it.</p><p><b>Error on the slide</b>: <i>Ser315Leu</i> is listed under rpoB. Position 315 is the classic <b>katG</b> isoniazid site (Ser315Thr). The intended rifampicin mutation is Ser531Leu (E. coli numbering) = <b>Ser450Leu</b> in M. tuberculosis numbering. Likewise 526 = 445 and 516 = 435. Among the listed examples, rpoA Thr187Ala, Val183Ala and rpoC Val483Gly appear in published data; the other specific pairs and rpoC changes are ⚠️ CHƯA XÁC MINH.</p>",
  "<p>Kháng thuốc thường phải trả giá bằng độ thích nghi: RNA polymerase bị biến đổi có thể phiên mã kém hơn. <b>Đột biến bù trừ</b> khôi phục độ thích nghi mà vẫn giữ tính kháng. Nó có thể nằm cùng gen (thay đổi thứ hai trong <i>rpoB</i>) hoặc ở gen khác (<i>rpoA</i>, <i>rpoC</i>). Comas và cộng sự cho thấy các chủng như vậy cạnh tranh tốt hơn và phổ biến trong chủng MDR. Nền di truyền cũng quan trọng: cái giá của một đột biến tùy thuộc chủng mang nó.</p><p><b>Slide sai</b>: <i>Ser315Leu</i> được liệt kê dưới rpoB. Vị trí 315 là vị trí kinh điển của <b>katG</b> kháng isoniazid (Ser315Thr). Đột biến kháng rifampicin mà slide muốn nói là Ser531Leu (đánh số theo E. coli) = <b>Ser450Leu</b> theo đánh số M. tuberculosis. Tương tự 526 = 445 và 516 = 435. Trong các ví dụ, rpoA Thr187Ala, Val183Ala và rpoC Val483Gly có trong dữ liệu công bố; các cặp đột biến và thay đổi rpoC còn lại ⚠️ CHƯA XÁC MINH.</p>",
  why=("It explains why resistance does not necessarily fade when drug pressure falls.",
       "Giải thích vì sao kháng thuốc không nhất thiết biến mất khi áp lực thuốc giảm."),
  ex=[E("Convert rpoB His526Tyr, Asp516Val and Ser531Leu from E. coli numbering to M. tuberculosis numbering.",
        "Chuyển rpoB His526Tyr, Asp516Val và Ser531Leu từ đánh số E. coli sang đánh số M. tuberculosis.",
        "Subtract 81 in this region: His445Tyr, Asp435Val, Ser450Leu. Always state which numbering you use.",
        "Trong vùng này trừ 81: His445Tyr, Asp435Val, Ser450Leu. Luôn nêu rõ hệ đánh số đang dùng."),
     E("Explain why a compensatory mutation in rpoC does not by itself make a strain rifampicin-resistant.",
        "Vì sao đột biến bù trừ ở rpoC tự nó không làm chủng kháng rifampicin?",
        "Rifampicin binds the β subunit encoded by rpoB. Changes in rpoA or rpoC repair the function of the altered polymerase; resistance comes from the rpoB mutation they accompany.",
        "Rifampicin gắn vào tiểu đơn vị β do rpoB mã hóa. Thay đổi ở rpoA hoặc rpoC sửa chữa chức năng của polymerase đã biến đổi; tính kháng đến từ đột biến rpoB đi kèm.")],
  refs=[PM(22179134), PM(27664776), PM(16809538), PM(23208709)])

S(45, "Epistasis", "Tương tác gen (epistasis)", "v3",
  "<p><b>Epistasis</b> means the effect of one mutation depends on other mutations or on the genetic background. The triangle names the three partners: background, resistance mutations and compensatory mutations. The circular map (Trauner and colleagues, 2014) draws putative interactions, for instance <i>rpoB</i> with <i>rpoC</i> or <i>rpoA</i>, <i>katG</i> with <i>ahpC</i>, and <i>rpoB</i> with <i>gyrA</i>.</p><p>Effects can compensate a fitness cost, raise the resistance level or help strains become transmissible. Borrell and colleagues showed in a model organism, <i>M. smegmatis</i>, that some rifampicin and ofloxacin double mutants were fitter than expected. Many lines on the map are hypotheses still to be tested.</p>",
  "<p><b>Epistasis</b> nghĩa là tác động của một đột biến phụ thuộc vào đột biến khác hoặc nền di truyền. Tam giác nêu ba thành phần: nền di truyền, đột biến kháng thuốc và đột biến bù trừ. Bản đồ vòng (Trauner và cộng sự, 2014) vẽ các tương tác giả định, ví dụ <i>rpoB</i> với <i>rpoC</i> hoặc <i>rpoA</i>, <i>katG</i> với <i>ahpC</i>, và <i>rpoB</i> với <i>gyrA</i>.</p><p>Tương tác có thể bù chi phí thích nghi, tăng mức độ kháng hoặc giúp chủng lây truyền được. Borrell và cộng sự cho thấy trên vi khuẩn mô hình <i>M. smegmatis</i> rằng một số đột biến kép rifampicin và ofloxacin thích nghi hơn dự đoán. Nhiều đường nối trên bản đồ vẫn là giả thuyết cần kiểm chứng.</p>",
  why=("Fitness of a drug-resistant strain cannot be predicted from single mutations alone.",
       "Không thể dự đoán độ thích nghi của chủng kháng thuốc chỉ từ từng đột biến riêng lẻ."),
  ex=[E("Relative fitness is 0.80 for mutant A and 0.90 for mutant B. Under a multiplicative model, what is expected for the double mutant? The measured value is 0.95. Interpret.",
        "Độ thích nghi tương đối của đột biến A là 0,80 và của B là 0,90. Theo mô hình nhân, đột biến kép dự kiến bao nhiêu? Giá trị đo được là 0,95. Diễn giải.",
        "Expected 0.80 × 0.90 = 0.72. Observed 0.95 is well above it, so there is positive epistasis: the two mutations offset each other's cost, and the double mutant is even fitter than either single mutant. These numbers are illustrative.",
        "Dự kiến 0,80 × 0,90 = 0,72. Giá trị đo 0,95 cao hơn nhiều, vậy có epistasis dương: hai đột biến bù chi phí cho nhau, đột biến kép còn thích nghi hơn cả hai đột biến đơn. Các số chỉ để minh họa.")],
  refs=[PM(24962424), PM(24481187)])

S(46, "Key takeaways: section opener", "Điểm chính: slide mở phần", "v1",
  "<p>A divider before the summary. Try to state the main chain from memory first: airborne spread, infection versus disease, resistance definitions, typing methods, resistance genes, then stepwise and compensatory evolution. Then compare with the next slide.</p>",
  "<p>Slide chuyển sang phần tổng kết. Hãy thử tự nêu mạch chính trước: lây qua không khí, nhiễm so với bệnh, định nghĩa kháng thuốc, phương pháp định típ, gen kháng thuốc, rồi tiến hóa từng bước và bù trừ. Sau đó đối chiếu với slide kế tiếp.</p>")

S(47, "Summary of main points", "Tổng kết các ý chính", "v2",
  "<p>The six points summarise the clinical half: cause, airborne spread, the infection and disease spectrum, resistance, HIV, and the need for coordinated action. Two points need refinement.</p><p>Point 4 names inadequate treatment only. That is how resistance is <i>acquired</i>, but a modelling study estimates that most incident MDR-TB comes from <b>transmission</b> of already resistant strains. <i>On the rise</i> should also be read with care: WHO estimated 465,000 MDR/RR cases for 2019 and 370,000 rifampicin-resistant cases for 2025. The molecular half of the lecture adds: genotyping traces transmission, and compensatory mutations let resistant strains persist.</p>",
  "<p>Sáu ý tóm tắt nửa lâm sàng: tác nhân, lây qua không khí, phổ nhiễm và bệnh, kháng thuốc, HIV, và yêu cầu phối hợp hành động. Có hai ý cần bổ sung.</p><p>Ý 4 chỉ nêu điều trị không đầy đủ. Đó là cách kháng thuốc được <i>thu nhận</i>, nhưng một nghiên cứu mô hình ước tính phần lớn ca MDR-TB mới là do <b>lây truyền</b> chủng đã kháng sẵn. Cụm <i>đang gia tăng</i> cũng cần đọc thận trọng: WHO ước tính 465.000 ca MDR/RR năm 2019 và 370.000 ca kháng rifampicin năm 2025. Nửa phân tử của bài bổ sung: định típ gen truy vết lây truyền, và đột biến bù trừ giúp chủng kháng thuốc tồn tại.</p>",
  ex=[E("A programme perfects treatment of drug-susceptible TB but does not test for resistance. Will MDR-TB disappear? Explain.",
        "Một chương trình điều trị rất tốt lao nhạy thuốc nhưng không xét nghiệm kháng thuốc. MDR-TB có biến mất không? Giải thích.",
        "Unlikely. It reduces new acquisition, but existing MDR strains keep spreading from patients who are not recognised and receive an ineffective regimen. Rapid resistance testing and an effective MDR/RR regimen are needed to cut transmission.",
        "Khó. Việc đó giảm kháng thuốc mới thu nhận, nhưng các chủng MDR sẵn có tiếp tục lây từ những bệnh nhân không được phát hiện và dùng phác đồ không hiệu quả. Cần xét nghiệm kháng thuốc nhanh và phác đồ MDR/RR hiệu quả để cắt lây truyền.")],
  refs=[PM(26597127), WHO20, WHO26])
