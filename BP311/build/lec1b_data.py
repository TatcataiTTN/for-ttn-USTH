# -*- coding: utf-8 -*-
"""Lecture 1 walkthrough, slides 45-87."""


def PM(*ids):
    return ["https://pubmed.ncbi.nlm.nih.gov/%s/" % i for i in ids]


def X(q_en, q_vi, s_en, s_vi):
    return {"q": [q_en, q_vi], "sol": [s_en, s_vi]}


def S(n, t_en, t_vi, lvl, en, vi, why=None, ex=None, refs=None):
    d = {"n": n, "title": [t_en, t_vi], "lvl": lvl, "en": en, "vi": vi,
         "ex": ex or [], "refs": refs or []}
    if why:
        d["why"] = list(why)
    return d


SLIDES = []

# ---------------------------------------------------------------- 45-54
SLIDES += [
S(45, "Mechanisms of acquired antibiotic resistance", "Cơ chế kháng kháng sinh mắc phải", "v3",
"<p>Acquired resistance means that a bacterium which used to be killed or inhibited by a drug is no longer affected by it. You should keep it apart from intrinsic resistance, which is a property that the whole species already has before any exposure.</p>"
"<p>The slide gives two routes. The first is a <b>mutation</b> in the cell's own DNA, which daughter cells inherit at division (vertical transfer). The second is <b>new DNA</b> carried by mobile genetic elements and received from another cell (horizontal gene transfer, HGT). One route edits genes that are already there; the other imports ready-made genes, often several at once.</p>"
"<p>In both cases the antibiotic mainly acts as a filter: it removes susceptible cells and leaves the resistant ones to grow.</p>",
"<p>Kháng thuốc mắc phải là khi vi khuẩn trước đây bị kháng sinh tiêu diệt hoặc ức chế nay không còn bị ảnh hưởng. Chúng ta cần phân biệt hiện tượng này với kháng tự nhiên (intrinsic), là đặc tính mà cả loài đã có sẵn trước khi tiếp xúc với thuốc.</p>"
"<p>Slide nêu hai con đường. Con đường thứ nhất là <b>đột biến</b> ngay trên ADN của tế bào, được truyền cho tế bào con khi phân chia (truyền dọc). Con đường thứ hai là nhận <b>ADN mới</b> nằm trên các yếu tố di truyền vận động từ một tế bào khác (truyền gen ngang, HGT). Một bên sửa gen đã có, bên kia nhập cả gen làm sẵn, thường vài gen cùng lúc.</p>"
"<p>Ở cả hai trường hợp, kháng sinh chủ yếu đóng vai trò bộ lọc: nó loại tế bào nhạy và để tế bào kháng tiếp tục sinh sôi.</p>",
why=("Every later example in this lecture, from CRE to VRSA, is one of these two routes or a combination of them.",
     "Mọi ví dụ phía sau của bài, từ CRE đến VRSA, đều là một trong hai con đường này hoặc kết hợp cả hai."),
ex=[X("A susceptible <em>E. coli</em> strain becomes ciprofloxacin resistant through a change in <em>gyrA</em>, and later ampicillin resistant after receiving a plasmid carrying <em>bla</em><sub>TEM</sub>. Classify each event.",
      "Một chủng <em>E. coli</em> nhạy trở nên kháng ciprofloxacin do thay đổi ở <em>gyrA</em>, sau đó kháng ampicillin khi nhận plasmid mang <em>bla</em><sub>TEM</sub>. Hãy phân loại từng sự kiện.",
      "The <em>gyrA</em> change is mutational resistance: a chromosomal target gene was altered and it passes vertically. The <em>bla</em><sub>TEM</sub> plasmid is acquisition by HGT: a new gene arrived from another cell, and it can move again.",
      "Thay đổi ở <em>gyrA</em> là kháng do đột biến: gen đích trên nhiễm sắc thể bị biến đổi và truyền theo chiều dọc. Plasmid mang <em>bla</em><sub>TEM</sub> là kháng do truyền gen ngang: một gen mới đến từ tế bào khác và còn có thể di chuyển tiếp.")],
refs=PM(27227291, 25435309)),

S(46, "Genetic mutations", "Đột biến gen", "v3",
"<p>Read the cartoon from left to right. One susceptible cell multiplies into billions; a few daughters carry a mutation; when the drug is applied, the susceptible majority dies; the survivors rebuild a population that is now resistant. The mutation is already present before the drug selects it.</p>"
"<p>The lower part gives the arithmetic. A genome of about 10<sup>7</sup> bases multiplied by about 10<sup>-10</sup> mutations per base per replication gives about 10<sup>-3</sup> mutations per genome per replication, roughly one new mutation in every thousand cell divisions.</p>"
"<p>We can check this against measured data. <em>E. coli</em> K-12 has about 4.6 million base pairs, so 10<sup>7</sup> is a generous round figure. Whole-genome sequencing of mutation accumulation lines nevertheless found about 10<sup>-3</sup> mutations per genome per generation, the same order as the slide.</p>",
"<p>Đọc hình từ trái sang phải. Một tế bào nhạy nhân lên thành hàng tỷ; một số ít tế bào con mang đột biến; khi có thuốc, đa số tế bào nhạy chết; những tế bào sống sót dựng lại một quần thể nay đã kháng thuốc. Đột biến đã có sẵn trước khi thuốc chọn lọc nó.</p>"
"<p>Phần dưới của slide trình bày phép tính. Bộ gen khoảng 10<sup>7</sup> base nhân với khoảng 10<sup>-10</sup> đột biến trên mỗi base mỗi lần sao chép cho ra khoảng 10<sup>-3</sup> đột biến trên mỗi bộ gen mỗi lần sao chép, tức cỡ một đột biến mới sau mỗi một nghìn lần phân bào.</p>"
"<p>Ta có thể đối chiếu phép tính này với số đo thực. <em>E. coli</em> K-12 có khoảng 4,6 triệu cặp base, nên 10<sup>7</sup> là con số làm tròn hơi rộng. Dù vậy, giải trình tự toàn bộ gen của các dòng tích lũy đột biến vẫn cho khoảng 10<sup>-3</sup> đột biến trên mỗi bộ gen mỗi thế hệ, cùng bậc độ lớn với slide.</p>",
why=("A rare event per cell becomes a near certainty in a large population, which explains why high bacterial loads and long exposure favour resistance.",
     "Sự kiện hiếm trên từng tế bào trở nên gần như chắc chắn trong quần thể lớn, điều này giải thích vì sao tải lượng vi khuẩn cao và phơi nhiễm kéo dài tạo thuận lợi cho kháng thuốc."),
ex=[X("Using the slide's values (10<sup>-10</sup> per base per replication), estimate how many mutants at one specific base appear during 10<sup>11</sup> cell divisions. Then estimate the total number of new mutations across all genomes.",
      "Dùng giá trị trên slide (10<sup>-10</sup> mỗi base mỗi lần sao chép), ước lượng số đột biến tại một vị trí base cụ thể xuất hiện qua 10<sup>11</sup> lần phân bào. Sau đó ước lượng tổng số đột biến mới trên toàn bộ các bộ gen.",
      "At one specific base, we expect 10<sup>11</sup> x 10<sup>-10</sup> = 10 mutation events. Across the whole genome, we expect 10<sup>11</sup> x 10<sup>-3</sup> = 10<sup>8</sup> mutation events. These figures are orders of magnitude only, and not every change at a site gives resistance.",
      "Tại một base cụ thể, ta dự kiến có 10<sup>11</sup> x 10<sup>-10</sup> = 10 sự kiện đột biến. Trên toàn bộ gen, con số này là 10<sup>11</sup> x 10<sup>-3</sup> = 10<sup>8</sup> sự kiện đột biến. Các giá trị này chỉ cho biết bậc độ lớn, và không phải thay đổi nào tại vị trí đó cũng gây kháng.")],
refs=PM(22991466, 1831267) + ["https://www.ncbi.nlm.nih.gov/nuccore/U00096.3"]),

S(47, "Mechanisms of mutational resistance", "Các cơ chế kháng thuốc do đột biến", "v3",
"<p>The slide lists five ways in which a mutation can protect a cell. For each one, you should ask what happens to the meeting between drug and target.</p>"
"<ul><li><b>Target modification</b>: the drug binds poorly, for example changes in <em>gyrA</em> and <em>parC</em> against quinolones.</li>"
"<li><b>Decreased uptake</b>: loss or alteration of outer membrane porins lets less drug into Gram-negative cells.</li>"
"<li><b>Efflux overexpression</b>: a mutation in a regulator switches a pump up and the drug is expelled.</li>"
"<li><b>Changed metabolic pathway</b>: the cell alters the process the drug depends on, so blocking it matters less.</li>"
"<li><b>Target overproduction</b>: so much target is made that the usual drug concentration cannot occupy it all, for example extra dihydrofolate reductase against trimethoprim.</li></ul>"
"<p>Enzymatic destruction of the drug is not on this list, although it is a major resistance mechanism, mostly through acquired genes. Mutations can still raise the output of a chromosomal enzyme such as AmpC.</p>",
"<p>Slide liệt kê năm cách mà một đột biến có thể bảo vệ tế bào. Với mỗi cách, bạn hãy tự hỏi cuộc gặp giữa thuốc và đích bị thay đổi ra sao.</p>"
"<ul><li><b>Biến đổi đích</b>: thuốc gắn kém, ví dụ thay đổi ở <em>gyrA</em> và <em>parC</em> đối với quinolone.</li>"
"<li><b>Giảm hấp thu thuốc</b>: mất hoặc biến đổi porin màng ngoài làm thuốc vào tế bào Gram âm ít hơn.</li>"
"<li><b>Tăng biểu hiện bơm đẩy</b>: đột biến ở gen điều hòa làm bơm hoạt động mạnh và tống thuốc ra ngoài.</li>"
"<li><b>Thay đổi con đường chuyển hóa</b>: tế bào đổi quá trình mà thuốc dựa vào, nên việc bị chặn ít quan trọng hơn.</li>"
"<li><b>Sản xuất thừa đích</b>: đích được tạo nhiều đến mức nồng độ thuốc thông thường không chiếm hết, ví dụ tăng dihydrofolate reductase đối với trimethoprim.</li></ul>"
"<p>Danh sách không có cơ chế enzyme phá hủy thuốc, dù đây là cơ chế kháng rất quan trọng, chủ yếu qua các gen thu nhận. Đột biến vẫn có thể làm tăng sản lượng một enzyme mã hóa trên nhiễm sắc thể như AmpC.</p>",
why=("The list tells you where to look in a genome: target genes, porin genes and regulators of pumps.",
     "Danh sách này chỉ cho ta nơi cần tìm trong bộ gen: gen đích, gen porin và gen điều hòa bơm đẩy."),
ex=[X("A genome shows no acquired resistance gene, yet the isolate resists several unrelated drug classes. Which mutational mechanisms on the slide would you check first, and why?",
      "Một bộ gen không có gen kháng thu nhận nào, nhưng chủng phân lập lại kháng nhiều nhóm thuốc không liên quan. Bạn kiểm tra cơ chế đột biến nào trên slide trước, và vì sao?",
      "I would first check efflux overexpression and reduced uptake, because a single change in a regulator or a porin can affect drugs of different classes. I would then examine the target genes drug by drug. A gene search alone would miss these, since they are changes in existing genes and in expression.",
      "Trước hết, ta nên kiểm tra việc tăng bơm đẩy và giảm hấp thu, vì chỉ một thay đổi ở gen điều hòa hoặc porin đã có thể ảnh hưởng đến thuốc thuộc nhiều nhóm. Sau đó, ta xét các gen đích theo từng thuốc. Nếu chỉ dò gen kháng thu nhận thì ta sẽ bỏ sót những cơ chế này, vì chúng là thay đổi trên gen sẵn có và trên mức biểu hiện.")],
refs=PM(27227291, 25435309)),

S(48, "Acquisition of resistance genes by HGT", "Thu nhận gen kháng qua truyền gen ngang", "v3",
"<p>The slide separates two things that students often mix. The <b>vehicles</b> are the mobile genetic elements: plasmids, prophages, pathogenicity islands, transposons and integrons. The <b>routes between cells</b> are transformation, transduction and conjugation.</p>"
"<p>Transposons and integrons work mainly <b>inside</b> a cell. They move genes between DNA molecules, for instance from the chromosome onto a plasmid, and the plasmid can then take them to a new host. Strictly speaking this intracellular step is not horizontal transfer between organisms, although the slide lists it under HGT.</p>"
"<p>The consequence is cumulative: a susceptible strain becomes resistant, and a strain resistant to one drug can collect further determinants and become multidrug resistant.</p>",
"<p>Slide tách hai khái niệm sinh viên hay nhầm. <b>Phương tiện chở gen</b> là các yếu tố di truyền vận động: plasmid, prophage, đảo gây bệnh, transposon và integron. <b>Con đường đi giữa các tế bào</b> là biến nạp, tải nạp và tiếp hợp.</p>"
"<p>Transposon và integron hoạt động chủ yếu <b>bên trong</b> một tế bào. Chúng chuyển gen giữa các phân tử ADN, chẳng hạn từ nhiễm sắc thể lên plasmid, rồi plasmid mang gen sang vật chủ mới. Nói chặt chẽ, bước nội bào này chưa phải truyền ngang giữa các sinh vật, dù slide xếp nó vào HGT.</p>"
"<p>Hệ quả mang tính tích lũy: chủng nhạy trở thành kháng, và chủng kháng một thuốc có thể gom thêm yếu tố kháng để thành đa kháng.</p>",
why=("Multidrug resistance often travels as one package, so using one drug can keep resistance to others in the population.",
     "Đa kháng thường di chuyển thành một gói, nên dùng một thuốc có thể duy trì cả khả năng kháng thuốc khác trong quần thể."),
ex=[X("Sort into vehicle or transfer route: conjugation, integron, plasmid, transduction, transposon, transformation.",
      "Xếp vào nhóm phương tiện hay con đường truyền: tiếp hợp, integron, plasmid, tải nạp, transposon, biến nạp.",
      "The integron, the plasmid and the transposon are vehicles, which means they are DNA elements. Conjugation, transduction and transformation are routes between cells.",
      "Integron, plasmid và transposon là phương tiện, tức là các yếu tố ADN. Tiếp hợp, tải nạp và biến nạp là các con đường truyền giữa các tế bào.")],
refs=PM(30068738, 26925045)),

S(49, "Mobile genetic elements", "Các yếu tố di truyền vận động", "v2",
"<p>The text defines a <b>transposable element</b>: DNA that can change position within a genome or move to another genome. Note that the title is broader than the sentence. Transposable elements are one family of mobile genetic elements; plasmids and integrative conjugative elements are mobile too.</p>"
"<p>The diagram shows how these categories overlap. The large circle represents <b>genomic islands</b>, which are blocks of chromosomal DNA acquired horizontally. Integrated plasmids, prophages, integrons, integrative conjugative elements and conjugative transposons can be part of such islands. IS elements, the smallest transposable units, are drawn outside the circle.</p>",
"<p>Câu chữ trên slide định nghĩa <b>yếu tố chuyển vị</b> (transposable element): đoạn ADN có thể đổi vị trí trong một bộ gen hoặc sang bộ gen khác. Lưu ý tiêu đề rộng hơn câu định nghĩa. Yếu tố chuyển vị chỉ là một họ trong các yếu tố di truyền vận động; plasmid và yếu tố tiếp hợp tích hợp cũng vận động được.</p>"
"<p>Sơ đồ cho thấy sự chồng lấn. Vòng lớn là <b>đảo bộ gen</b> (genomic island), những khối ADN nhiễm sắc thể thu nhận theo chiều ngang. Plasmid tích hợp, prophage, integron, yếu tố tiếp hợp tích hợp và transposon tiếp hợp có thể nằm trong các đảo này. Yếu tố IS, đơn vị chuyển vị nhỏ nhất, được vẽ ngoài vòng.</p>",
refs=PM(15100694, 16138100, 30068738)),

S(50, "Plasmid-mediated antibiotic resistance", "Kháng kháng sinh qua plasmid", "v2",
"<p>A plasmid is a DNA molecule, usually circular, that replicates independently of the chromosome. When you follow the map, you can see that the <b>origin of replication</b> lets it copy itself; a <b>promoter</b> starts transcription; <b>terminators</b> end it; the variable regions hold accessory genes, and resistance genes sit there.</p>"
"<p>One label on this map needs care. The dark blue segment is called core genome. For a plasmid the usual term is <b>backbone</b>, the genes for replication, maintenance and, in some plasmids, transfer. Core genome normally refers to the genes shared by all strains of a species.</p>"
"<p>Not every plasmid can move by itself. Conjugative plasmids carry the transfer machinery; others depend on a helper element.</p>",
"<p>Plasmid là phân tử ADN, thường dạng vòng, tự sao chép độc lập với nhiễm sắc thể. Khi đi theo bản đồ, ta thấy <b>điểm khởi đầu sao chép</b> giúp nó tự nhân bản; <b>promoter</b> khởi động phiên mã; <b>vùng kết thúc</b> dừng phiên mã; các vùng biến đổi chứa gen phụ trợ, và gen kháng nằm ở đó.</p>"
"<p>Trên hình có một nhãn mà ta cần đọc cẩn thận. Đoạn xanh đậm ghi là core genome. Với plasmid, thuật ngữ thường dùng là <b>khung</b> (backbone), gồm các gen sao chép, duy trì và ở một số plasmid là gen chuyển giao. Core genome vốn chỉ tập gen chung của mọi chủng trong một loài.</p>"
"<p>Không phải plasmid nào cũng tự di chuyển được. Plasmid tiếp hợp mang bộ máy chuyển giao; loại khác phải nhờ yếu tố trợ giúp.</p>",
refs=PM(30068738, 16138100)),

S(51, "Prophages", "Prophage", "v2",
"<p>A temperate phage can inject its DNA and, instead of killing the cell at once, integrate into the chromosome. That resident copy is a <b>prophage</b> and it is inherited with the chromosome. Under stress it can leave and start producing phage particles again.</p>"
"<p>The arrows show three kinds of interaction: the bacterium influences the prophage, the prophage influences the bacterium, and two prophages in one cell can regulate each other.</p>"
"<p>Prophages matter for transfer because new particles can carry extra genes to the next host. In <em>S. aureus</em> they are well known for carrying virulence genes such as the Panton-Valentine leukocidin genes.</p>",
"<p>Phage ôn hòa có thể bơm ADN vào tế bào và, thay vì giết ngay, tích hợp vào nhiễm sắc thể. Bản sao thường trú đó là <b>prophage</b>, được di truyền cùng nhiễm sắc thể. Khi gặp stress, nó có thể tách ra và lại tạo hạt phage.</p>"
"<p>Các mũi tên chỉ ba kiểu tương tác: vi khuẩn tác động lên prophage, prophage tác động lên vi khuẩn, và hai prophage trong cùng tế bào điều hòa lẫn nhau.</p>"
"<p>Prophage quan trọng với truyền gen vì hạt phage mới có thể mang thêm gen sang vật chủ kế tiếp. Ở <em>S. aureus</em>, chúng nổi tiếng vì mang gen độc lực như gen Panton-Valentine leukocidin.</p>",
refs=PM(30809245, 20668911)),

S(52, "Transposons", "Transposon", "v2",
"<p>A transposon carries the genes needed for its own movement and often passenger genes such as resistance determinants. The yellow ends mark the boundaries recognised during transposition.</p>"
"<p>In the <b>cut-and-paste</b> mechanism, the element leaves the donor site and inserts into the target, so the number of copies does not increase. In the <b>copy-and-paste</b> mechanism (replicative transposition), one copy stays at the donor site and another appears at the target. In both cases the target sequence is interrupted, which can inactivate a gene or change the expression of a neighbour.</p>"
"<p>A transposon can jump from a chromosome to a plasmid and back. Tn<em>1546</em>, which carries the <em>vanA</em> vancomycin resistance cluster, returns on slide 84.</p>",
"<p>Transposon mang các gen cần cho việc di chuyển của chính nó và thường kèm gen hành khách như yếu tố kháng thuốc. Hai đầu màu vàng đánh dấu ranh giới được nhận diện khi chuyển vị.</p>"
"<p>Trong cơ chế <b>cắt và dán</b>, yếu tố rời vị trí cho và chèn vào đích, nên số bản sao không tăng. Trong cơ chế <b>sao chép và dán</b> (chuyển vị sao chép), một bản ở lại vị trí cũ và một bản khác xuất hiện ở đích. Cả hai cách đều làm gián đoạn trình tự đích, có thể bất hoạt một gen hoặc làm đổi biểu hiện của gen bên cạnh.</p>"
"<p>Transposon có thể nhảy từ nhiễm sắc thể sang plasmid và ngược lại. Tn<em>1546</em>, mang cụm gen kháng vancomycin <em>vanA</em>, sẽ trở lại ở slide 84.</p>",
ex=[X("After a transposition event, a resistance gene is present on both the chromosome and a plasmid of the same cell. Which mechanism on the slide explains this?",
      "Sau một sự kiện chuyển vị, gen kháng có mặt cả trên nhiễm sắc thể lẫn plasmid của cùng một tế bào. Cơ chế nào trên slide giải thích được?",
      "Copy-and-paste (replicative) transposition explains this result, because the donor copy is kept. Cut-and-paste alone would only move the single copy.",
      "Cơ chế chuyển vị sao chép và dán giải thích được kết quả này, vì bản ở vị trí cho được giữ lại. Cơ chế cắt và dán đơn thuần chỉ dời bản duy nhất sang chỗ khác.")],
refs=PM(30113080, 30068738, 19506057)),

S(53, "Integrons", "Integron", "v3",
"<p>An integron is a gene capture platform. It has three essential parts: <em>intI</em>, the gene for the integron integrase; <em>attI</em>, the site where cassettes are added; and a promoter, <em>Pc</em>. A <b>gene cassette</b> is a small gene, usually without its own promoter, joined to a recombination site called <em>attC</em>.</p>"
"<p>Read the figure from top to bottom. A circular cassette recombines between its <em>attC</em> and <em>attI</em> and enters the array next to <em>Pc</em>. The double arrows mean that the reaction is reversible: cassettes can also be cut out and reshuffled. Because transcription starts at <em>Pc</em>, cassettes near it are usually expressed more strongly.</p>"
"<p>The slide says an integron cannot promote self-replication. The practical point is that it is not a self-moving unit: it spreads when it sits inside a transposon or on a plasmid.</p>",
"<p>Integron là một nền tảng bắt giữ gen. Nó có ba thành phần thiết yếu: <em>intI</em>, gen mã hóa integrase của integron; <em>attI</em>, vị trí gắn thêm cassette; và promoter <em>Pc</em>. Một <b>gene cassette</b> là gen nhỏ, thường không có promoter riêng, gắn với một vị trí tái tổ hợp gọi là <em>attC</em>.</p>"
"<p>Đọc hình từ trên xuống. Cassette dạng vòng tái tổ hợp giữa <em>attC</em> của nó và <em>attI</em>, rồi đi vào dãy ở sát <em>Pc</em>. Mũi tên hai chiều nghĩa là phản ứng thuận nghịch: cassette cũng có thể bị cắt ra và sắp xếp lại. Do phiên mã bắt đầu từ <em>Pc</em>, cassette gần nó thường được biểu hiện mạnh hơn.</p>"
"<p>Slide ghi integron không thể thúc đẩy tự sao chép. Ý thực tiễn là nó không phải đơn vị tự di chuyển: nó lan truyền khi nằm trong transposon hoặc trên plasmid.</p>",
why=("Integrons let one cell build an array of resistance genes and reorder it, a direct route to multidrug resistance.",
     "Integron cho phép một tế bào dựng nên dãy gen kháng và sắp xếp lại dãy đó, con đường trực tiếp dẫn đến đa kháng."),
ex=[X("Name the role of <em>intI</em>, <em>attI</em>, <em>attC</em> and <em>Pc</em>. Why does the position of a cassette matter?",
      "Nêu vai trò của <em>intI</em>, <em>attI</em>, <em>attC</em> và <em>Pc</em>. Vì sao vị trí của cassette lại quan trọng?",
      "<em>intI</em> encodes the integrase; <em>attI</em> is the integron's insertion site; <em>attC</em> is the site carried by each cassette; <em>Pc</em> drives transcription of the array. Expression tends to fall with distance from <em>Pc</em>, so moving a cassette toward the front can raise resistance.",
      "<em>intI</em> mã hóa integrase; <em>attI</em> là vị trí chèn của integron; <em>attC</em> là vị trí đi kèm mỗi cassette; <em>Pc</em> phiên mã cả dãy. Mức biểu hiện thường giảm khi xa <em>Pc</em>, nên đưa cassette lên đầu dãy có thể làm tăng mức kháng.")],
refs=PM(16845431, 24847022)),

S(54, "Major pathways of horizontal gene transfer", "Các con đường chính của truyền gen ngang", "v3",
"<p><b>(a) Transformation</b>: a donor cell releases DNA, often when it lyses, and a competent recipient takes up the naked DNA and recombines it into its genome.</p>"
"<p><b>(b) Transduction</b>: a phage packs bacterial DNA by mistake or along with its own genome, leaves the donor and injects it into the next cell. No contact between donor and recipient is needed.</p>"
"<p><b>(c) Conjugation</b>: the cells are in direct contact and DNA passes from donor to recipient through a dedicated transfer system. Plasmids and conjugative transposons travel this way, so whole sets of resistance genes can cross at once, sometimes between species.</p>"
"<p>You can test your understanding by asking whether DNase in the medium would block the transfer. DNase destroys free DNA, so it mainly blocks transformation, while phage capsids and cell contact protect DNA in the other two routes.</p>",
"<p><b>(a) Biến nạp</b>: tế bào cho giải phóng ADN, thường khi bị ly giải, và tế bào nhận ở trạng thái khả nạp thu lấy ADN trần rồi tái tổ hợp vào bộ gen.</p>"
"<p><b>(b) Tải nạp</b>: phage đóng gói nhầm ADN vi khuẩn hoặc đóng kèm bộ gen của nó, rời tế bào cho và bơm vào tế bào tiếp theo. Tế bào cho và nhận không cần tiếp xúc.</p>"
"<p><b>(c) Tiếp hợp</b>: hai tế bào tiếp xúc trực tiếp và ADN đi từ tế bào cho sang tế bào nhận qua một hệ thống chuyển giao chuyên biệt. Plasmid và transposon tiếp hợp đi theo đường này, nên cả bộ gen kháng có thể sang cùng lúc, đôi khi giữa các loài khác nhau.</p>"
"<p>Bạn có thể tự kiểm tra bằng câu hỏi liệu thêm DNase vào môi trường có chặn được sự truyền hay không. DNase phá ADN tự do nên chủ yếu chặn biến nạp, còn vỏ phage và tiếp xúc tế bào che chở ADN ở hai đường kia.</p>",
why=("The three routes are a classic exam item and explain how resistance crosses strain and species boundaries.",
     "Ba con đường này là câu hỏi thi kinh điển và giải thích cách tính kháng vượt ranh giới chủng và loài."),
ex=[X("Resistance moves from strain A to strain B across a filter that stops cells but lets particles through, and DNase has no effect. Which route is it?",
      "Tính kháng chuyển từ chủng A sang chủng B qua màng lọc giữ lại tế bào nhưng cho hạt nhỏ đi qua, và DNase không có tác dụng. Đó là con đường nào?",
      "The route is transduction. The filter excludes conjugation, which needs contact, and DNase resistance argues against transformation because the DNA is protected inside a phage particle.",
      "Đó là con đường tải nạp. Màng lọc loại trừ tiếp hợp vốn cần tiếp xúc, còn việc DNase không tác dụng cho thấy không phải biến nạp vì ADN được che trong hạt phage.")],
refs=PM(26925045, 30068738)),
]

# ---------------------------------------------------------------- 55-62
SLIDES += [
S(55, "Molecular methods for detecting resistant bacteria", "Phương pháp phân tử phát hiện vi khuẩn kháng thuốc", "v1",
"<p>This slide opens a new section. So far the lecture has explained how resistance arises and moves. The next slides ask how we can detect it, that is, which genes and mutations a sample or an isolate carries.</p>",
"<p>Slide mở phần mới. Đến đây bài giảng đã giải thích tính kháng phát sinh và lan truyền ra sao. Các slide tiếp theo hỏi cách phát hiện nó: một mẫu bệnh phẩm hay một chủng phân lập mang gen và đột biến nào.</p>"),

S(56, "DNA-based methods for AMR diagnostics", "Phương pháp dựa trên ADN trong chẩn đoán kháng thuốc", "v3",
"<p>The slide groups the methods into three families, which run from narrow to broad.</p>"
"<ul><li><b>Amplification</b>: PCR copies a chosen target; multiplex PCR amplifies several targets in one tube; RT-PCR starts from RNA by reverse transcription; LAMP amplifies at one constant temperature, so it needs no thermal cycler.</li>"
"<li><b>Hybridization</b>: a labelled or immobilised probe binds its complementary sequence. Line probe assays use strips and are widely used for tuberculosis; DNA microarrays test many probes in parallel.</li>"
"<li><b>Sequencing</b>: we can read targeted genes, the whole genome of one isolate, or all the DNA in a sample. The last approach is metagenomics, which the slide misspells as metagnomics.</li></ul>"
"<p>You should remember that all of these methods share one limit, which is that they detect only the genotype. A gene that is present may not be expressed, and a probe or primer cannot find a mechanism nobody designed it for. Susceptibility testing measures the phenotype.</p>",
"<p>Slide chia các phương pháp thành ba họ, xếp từ hẹp đến rộng.</p>"
"<ul><li><b>Khuếch đại</b>: PCR nhân bản một đích đã chọn; multiplex PCR khuếch đại nhiều đích trong một ống; RT-PCR bắt đầu từ ARN qua phiên mã ngược; LAMP khuếch đại ở một nhiệt độ cố định nên không cần máy luân nhiệt.</li>"
"<li><b>Lai</b>: mẫu dò đánh dấu hoặc cố định gắn với trình tự bổ sung. Line probe assay dùng que thử, được dùng rộng rãi cho lao; microarray ADN thử nhiều mẫu dò song song.</li>"
"<li><b>Giải trình tự</b>: ta có thể đọc các gen đích, toàn bộ gen của một chủng, hoặc toàn bộ ADN trong mẫu. Cách cuối cùng là metagenomics, mà slide viết nhầm thành metagnomics.</li></ul>"
"<p>Bạn cần nhớ rằng mọi phương pháp này có chung một giới hạn là chỉ phát hiện được kiểu gen. Gen có mặt chưa chắc được biểu hiện, và mồi hay mẫu dò không tìm được cơ chế mà người ta chưa thiết kế cho nó. Thử độ nhạy kháng sinh mới đo kiểu hình.</p>",
why=("Choosing a method is a trade between speed, cost and breadth.",
     "Chọn phương pháp là đánh đổi giữa tốc độ, chi phí và độ bao phủ."),
ex=[X("Pick a method for: (a) checking one known carbapenemase gene in a clinic with no thermal cycler; (b) finding previously unknown resistance determinants in an outbreak isolate.",
      "Chọn phương pháp cho: (a) kiểm tra một gen carbapenemase đã biết tại phòng khám không có máy luân nhiệt; (b) tìm yếu tố kháng chưa biết ở một chủng gây dịch.",
      "For case (a), I would choose LAMP, because it is isothermal and targeted. For case (b), I would choose whole-genome sequencing, ideally together with susceptibility testing, because targeted assays only find what they were designed for. A truly new gene may still need functional testing.",
      "Với trường hợp (a), ta chọn LAMP vì phương pháp này khuếch đại đẳng nhiệt và nhắm đích. Với trường hợp (b), ta chọn giải trình tự toàn bộ gen, tốt nhất là kèm thử độ nhạy, vì xét nghiệm nhắm đích chỉ tìm thấy thứ đã thiết kế sẵn. Gen hoàn toàn mới có thể vẫn cần thử chức năng.")],
refs=PM(30886350, 10871386, 32644060)),

S(57, "Sample collection and sequencing", "Thu mẫu và giải trình tự", "v2",
"<p>The wheel on the left lists where resistance genes are sampled: humans, farm animals, industrial waste, agriculture and health-care facilities.</p>"
"<p>The figure then compares two workflows. In the <b>culture-independent</b> one (metagenomics), DNA is extracted from the whole community, turned into a library, sequenced and quality filtered. The reads come from a mixture, so it is hard to tell which organism carries which gene.</p>"
"<p>In the <b>culture-dependent</b> one (isolate genomics), pure cultures are grown on selective media first. Each genome is clean and linked to a living strain that can be tested, but organisms that do not grow are missed.</p>",
"<p>Vòng tròn bên trái liệt kê nơi lấy mẫu gen kháng: người, vật nuôi, chất thải công nghiệp, nông nghiệp và cơ sở y tế.</p>"
"<p>Tiếp theo, hình so sánh hai quy trình. Quy trình <b>không qua nuôi cấy</b> (metagenomics) tách ADN của cả cộng đồng vi sinh vật, tạo thư viện, giải trình tự và lọc chất lượng. Các đoạn đọc đến từ hỗn hợp nên khó biết sinh vật nào mang gen nào.</p>"
"<p>Quy trình <b>qua nuôi cấy</b> (genomics chủng phân lập) nuôi thuần trên môi trường chọn lọc trước. Mỗi bộ gen sạch và gắn với một chủng sống có thể đem thử, nhưng các sinh vật không mọc sẽ bị bỏ sót.</p>",
ex=[X("Why might a resistance gene found by metagenomics in wastewater be absent from every isolate cultured from the same sample?",
      "Vì sao một gen kháng tìm thấy bằng metagenomics trong nước thải lại không có ở bất kỳ chủng nào nuôi cấy được từ cùng mẫu?",
      "The carrier may not grow on the chosen media or under the chosen conditions, or it may be rare. Metagenomics reads DNA directly, but by itself it does not show which host carries the gene or whether that host is alive.",
      "Vật chủ mang gen có thể không mọc trên môi trường hay điều kiện đã chọn, hoặc rất hiếm. Metagenomics đọc ADN trực tiếp, nhưng tự nó không cho biết vật chủ nào mang gen và vật chủ đó còn sống hay không.")],
refs=PM(30886350)),

S(58, "Bioinformatics workflow", "Quy trình tin sinh học", "v3",
"<p>In the <b>assembly-based</b> approach, clean reads are assembled <em>de novo</em> into contigs, genes are predicted, then compared with a reference database (CARD, ResFinder or Resfams) using BLAST or hmmscan. It is computationally heavy and needs good coverage, but it can find divergent genes and keeps the genomic context, such as nearby mobile elements.</p>"
"<p>In the <b>read-based</b> approach, reads are mapped straight to reference alleles with Bowtie or BWA, and coverage and variants are estimated. It is fast and can pick up genes at low abundance, but it depends on the database, loses the context and can give false positives from spurious mapping.</p>"
"<p>Downstream, samples are compared by ordination (PC1 against PC2), clustered in a heat map, linked in gene networks, or summarised as a presence and absence profile.</p>",
"<p>Trong cách <b>dựa trên lắp ráp</b>, các đoạn đọc sạch được lắp <em>de novo</em> thành contig, dự đoán gen, rồi so với cơ sở dữ liệu tham chiếu (CARD, ResFinder hoặc Resfams) bằng BLAST hoặc hmmscan. Cách này tốn tài nguyên và cần độ phủ tốt, nhưng tìm được gen khác biệt và giữ được bối cảnh bộ gen, như các yếu tố vận động lân cận.</p>"
"<p>Trong cách <b>dựa trên đoạn đọc</b>, máy tính ánh xạ thẳng đoạn đọc lên các allele tham chiếu bằng Bowtie hoặc BWA, rồi ước lượng độ phủ và biến thể. Cách này nhanh, bắt được gen có độ phong phú thấp, nhưng phụ thuộc cơ sở dữ liệu, mất bối cảnh và có thể dương tính giả do ánh xạ nhầm.</p>"
"<p>Ở phân tích hạ nguồn, các mẫu được so bằng phép phân bố tọa độ (PC1 theo PC2), gom cụm trên bản đồ nhiệt, nối thành mạng gen, hoặc tóm tắt thành hồ sơ có hay không có gen.</p>",
why=("The choice between the two approaches decides what you can and cannot claim from the same sequencing data.",
     "Lựa chọn giữa hai cách quyết định điều bạn được và không được kết luận từ cùng một bộ dữ liệu."),
ex=[X("You need to know whether a resistance gene sits next to an insertion sequence. Which approach, and why?",
      "Bạn cần biết một gen kháng có nằm cạnh một trình tự chèn hay không. Chọn cách nào, vì sao?",
      "I would choose the assembly-based approach, because contigs preserve neighbouring sequences. Read mapping reports each reference gene separately. Short reads can still break assemblies at repeats, so long reads may be needed.",
      "Ta nên chọn cách lắp ráp, vì contig giữ lại trình tự lân cận. Ánh xạ đoạn đọc chỉ báo từng gen tham chiếu riêng rẽ. Đoạn đọc ngắn vẫn có thể làm đứt contig ở vùng lặp, nên có khi cần đoạn đọc dài.")],
refs=PM(30886350)),

S(59, "Functional metagenomics", "Metagenomics chức năng", "v2",
"<p>This method asks what a piece of DNA can <b>do</b>, not only what it resembles. Metagenomic DNA from each source is cut into fragments of about 2 to 5 kb, ligated into an expression vector and transformed into an indicator strain. Plating on antibiotic keeps only clones whose insert gives resistance.</p>"
"<p>The selected fragments are barcoded, pooled and sequenced, then separated by sample again, assembled in iterations and annotated with BLAST or HMM searches.</p>"
"<p>Its strength is the discovery of resistance genes unlike anything in the databases. Its weakness is that a gene which the indicator host cannot express will not be detected.</p>",
"<p>Phương pháp này hỏi một đoạn ADN <b>làm được gì</b>, không chỉ giống cái gì. ADN metagenome của từng nguồn được cắt thành đoạn khoảng 2 đến 5 kb, gắn vào vector biểu hiện và biến nạp vào chủng chỉ thị. Cấy trên môi trường có kháng sinh chỉ giữ lại dòng mà đoạn chèn tạo tính kháng.</p>"
"<p>Các đoạn được chọn được gắn mã vạch, gộp lại và giải trình tự, sau đó tách lại theo mẫu, lắp ráp lặp nhiều vòng và chú giải bằng tìm kiếm BLAST hoặc HMM.</p>"
"<p>Điểm mạnh là phát hiện được gen kháng không giống gì trong cơ sở dữ liệu. Điểm yếu là gen mà vật chủ chỉ thị không biểu hiện được sẽ không bị phát hiện.</p>",
refs=PM(30886350, 40860446)),

S(60, "Resistance gene resources", "Cơ sở dữ liệu gen kháng", "v2",
"<p>A search result is only as good as its reference, and the slide lists five resources. <b>ARDB</b> is an early curated database that is now archived, so it is best treated as historical. <b>ResFinder</b> identifies acquired resistance genes in genome data, which gives a kind of in silico antibiogram. <b>CARD</b> is a curated database organised by an ontology, and it covers both genes and resistance mutations. <b>ARG-ANNOT</b> is another such resource. <b>KmerResistance</b> matches short subsequences (k-mers) from reads against resistance gene databases.</p>"
"<p>Strictly, ResFinder and KmerResistance are tools with associated databases rather than databases alone. You should always report the database name and version with your results.</p>",
"<p>Chất lượng của kết quả dò tìm phụ thuộc vào dữ liệu tham chiếu, và slide liệt kê năm tài nguyên. <b>ARDB</b> là cơ sở dữ liệu thời đầu nay đã được lưu trữ, nên ta chỉ nên xem nó như tư liệu lịch sử. <b>ResFinder</b> xác định gen kháng thu nhận trong dữ liệu bộ gen, giống như một kháng sinh đồ trên máy tính. <b>CARD</b> là cơ sở dữ liệu được tuyển chọn và tổ chức theo bản thể học, gồm cả gen lẫn đột biến kháng. <b>ARG-ANNOT</b> là một tài nguyên cùng loại. <b>KmerResistance</b> so các chuỗi con ngắn (k-mer) từ đoạn đọc với cơ sở dữ liệu gen kháng.</p>"
"<p>Nói chặt chẽ, ResFinder và KmerResistance là công cụ đi kèm cơ sở dữ liệu chứ không chỉ là cơ sở dữ liệu. Khi báo cáo kết quả, bạn luôn cần ghi tên và phiên bản cơ sở dữ liệu.</p>",
refs=PM(18832362, 22782487, 36263822, 24145532, 27365186, 30886350)),

S(61, "Assembly-based detection tools", "Công cụ phát hiện dựa trên lắp ráp", "v2",
"<p>You do not need to memorise the table, but you should learn what separates the tools. <b>ResFinder</b> looks for acquired genes and <b>PointFinder</b> for chromosomal point mutations. <b>RGI</b> uses CARD detection models, covering both genes and target mutations. <b>AMRFinder</b> combines the NCBI reference gene set with hidden Markov models. <b>ARG-ANNOT</b> runs local BLAST comparisons. <b>ARGs-OAP</b> is a pipeline for metagenomic data.</p>"
"<p>Two points need caution. <b>ARIBA</b> is listed here, yet it genotypes directly from short reads, using local assembly, so it is a hybrid. The links are historical: the old ResFinder address on the cge.cbs.dtu.dk server did not respond when checked, and versions and URLs change, so use the current page of each project.</p>",
"<p>Không cần học thuộc bảng; hãy học điểm khác nhau giữa các công cụ. <b>ResFinder</b> tìm gen thu nhận, <b>PointFinder</b> tìm đột biến điểm trên nhiễm sắc thể. <b>RGI</b> dùng các mô hình phát hiện của CARD, gồm cả gen và đột biến đích. <b>AMRFinder</b> kết hợp bộ gen tham chiếu của NCBI với mô hình Markov ẩn. <b>ARG-ANNOT</b> so trình tự bằng BLAST cục bộ. <b>ARGs-OAP</b> là quy trình cho dữ liệu metagenome.</p>"
"<p>Hai điều cần lưu ý. <b>ARIBA</b> được xếp ở đây nhưng thực ra định kiểu trực tiếp từ đoạn đọc ngắn bằng lắp ráp cục bộ, nên là công cụ lai. Các đường dẫn đã cũ: địa chỉ ResFinder trên máy chủ cge.cbs.dtu.dk không phản hồi khi kiểm tra, và phiên bản cùng địa chỉ luôn thay đổi, nên hãy dùng trang hiện hành của từng dự án.</p>",
ex=[X("An isolate is ciprofloxacin resistant, but a search for acquired genes returns nothing. Which kind of tool from the table should be run next?",
      "Một chủng kháng ciprofloxacin nhưng dò gen thu nhận không ra gì. Nên chạy tiếp loại công cụ nào trong bảng?",
      "The next step is to run a tool that reports target mutations, such as PointFinder or RGI. Quinolone resistance is often due to chromosomal changes that a gene presence search cannot show.",
      "Ta nên chạy tiếp một công cụ báo cáo đột biến đích, chẳng hạn PointFinder hoặc RGI. Kháng quinolone thường do thay đổi trên nhiễm sắc thể mà phép dò có hay không có gen không thể hiện.")],
refs=PM(30886350, 22782487, 29091202, 36263822, 31427293, 29177089, 24145532)),

S(62, "Read-based detection tools", "Công cụ phát hiện dựa trên đoạn đọc", "v1",
"<p>This table lists tools that work from reads. <b>SRST2</b> maps reads to curated allele databases. <b>SEAR</b> screens reads in a cloud compatible pipeline. <b>ShortBRED</b> uses short peptide markers for protein families in metagenomes. <b>KmerResistance</b> compares k-mers. <b>GROOT</b> maps reads to graphs of related reference genes. <b>DeepARG</b> (written DeepArgs on the slide) predicts resistance genes with deep learning.</p>"
"<p>Two entries do not fit the heading neatly: <b>SSTAR</b> is a BLASTN based predictor for genome sequences, and <b>PATRIC</b> is a web resource, since merged into BV-BRC (bv-brc.org).</p>",
"<p>Bảng này liệt kê các công cụ làm việc trực tiếp từ đoạn đọc. <b>SRST2</b> ánh xạ đoạn đọc lên cơ sở dữ liệu allele được tuyển chọn. <b>SEAR</b> sàng lọc đoạn đọc trong quy trình chạy được trên đám mây. <b>ShortBRED</b> dùng dấu chuẩn peptide ngắn cho các họ protein trong metagenome. <b>KmerResistance</b> so k-mer. <b>GROOT</b> ánh xạ đoạn đọc lên đồ thị các gen tham chiếu họ hàng. <b>DeepARG</b> (slide ghi DeepArgs) dự đoán gen kháng bằng học sâu.</p>"
"<p>Hai mục không khớp hẳn với tiêu đề: <b>SSTAR</b> là công cụ dự đoán dựa trên BLASTN cho trình tự bộ gen, còn <b>PATRIC</b> là tài nguyên web, nay đã sáp nhập vào BV-BRC (bv-brc.org).</p>",
refs=PM(25422674, 26197475, 26682918, 27303709, 29762644, 29391044, 36350631, 30886350)),
]

# ---------------------------------------------------------------- 63-73
SLIDES += [
S(63, "Molecular epidemiology and evolution of resistance", "Dịch tễ học phân tử và tiến hóa kháng thuốc", "v1",
"<p>This slide opens a new section. The tools just described are now used to follow resistant clones and genes through time and across countries, first in Gram-negative and then in Gram-positive bacteria.</p>",
"<p>Slide mở phần mới. Các công cụ vừa nêu giờ được dùng để theo dõi dòng vi khuẩn và gen kháng theo thời gian và giữa các quốc gia, trước hết ở vi khuẩn Gram âm, sau đó Gram dương.</p>"),

S(64, "Gram-negative bacteria: Enterobacteriaceae", "Vi khuẩn Gram âm: Enterobacteriaceae", "v1",
"<p>This slide opens the section on Gram-negative bacteria. Enterobacteriaceae include <em>Escherichia coli</em> and <em>Klebsiella pneumoniae</em>. The recurring theme of the next slides is beta-lactamases, enzymes that destroy beta-lactam antibiotics, and the plasmids that carry their genes.</p>",
"<p>Slide mở phần mới. Họ Enterobacteriaceae gồm <em>Escherichia coli</em> và <em>Klebsiella pneumoniae</em>. Chủ đề xuyên suốt các slide sau là beta-lactamase, enzyme phá hủy kháng sinh beta-lactam, cùng các plasmid mang gen của chúng.</p>"),

S(65, "Evolution of beta-lactamases", "Tiến hóa của beta-lactamase", "v3",
"<p>Read this as an arms race: each new drug is followed by enzymes that can destroy it.</p>"
"<ul><li><b>Penicillin, 1940s</b>: the matching enzyme is penicillinase. An enzyme destroying penicillin was reported as early as 1940.</li>"
"<li><b>1960s</b>: the broad-spectrum enzymes TEM-1, TEM-2 and SHV-1 appear, and plasmid-borne penicillinase in Enterobacteriaceae was described in 1965.</li>"
"<li><b>1980s</b>: after third-generation cephalosporins, extended-spectrum beta-lactamases (ESBL) and AmpC became prominent.</li>"
"<li><b>Carbapenems</b> came next, and they were followed by carbapenemases such as KPC, IMP, VIM and NDM.</li></ul>"
"<p>You should read three points carefully. The beta-lactamase inhibitors (clavulanate, sulbactam, tazobactam) reached practice later than the 1960s row suggests. NDM-1 was characterised in 2009, so it does not belong to the 1990s. In the last bracket NDM appears twice, MBL is the class that contains NDM, IMP and VIM, and AmpC is a cephalosporinase rather than a typical carbapenemase.</p>",
"<p>Hãy đọc slide như một cuộc chạy đua vũ trang: mỗi thuốc mới kéo theo enzyme phá được nó.</p>"
"<ul><li><b>Penicillin, thập niên 1940</b>: enzyme tương ứng là penicillinase. Enzyme phá penicillin đã được báo cáo từ năm 1940.</li>"
"<li><b>Thập niên 1960</b>: các enzyme phổ rộng TEM-1, TEM-2 và SHV-1 xuất hiện, còn penicillinase do plasmid mang ở Enterobacteriaceae được mô tả năm 1965.</li>"
"<li><b>Thập niên 1980</b>: sau cephalosporin thế hệ ba, beta-lactamase phổ mở rộng (ESBL) và AmpC trở nên nổi bật.</li>"
"<li><b>Sau đó, carbapenem</b> ra đời và kéo theo carbapenemase như KPC, IMP, VIM và NDM.</li></ul>"
"<p>Bạn cần đọc cẩn thận ba điểm sau. Các chất ức chế beta-lactamase (clavulanate, sulbactam, tazobactam) được dùng lâm sàng muộn hơn mốc 1960s mà hàng này gợi ý. NDM-1 được mô tả đặc điểm năm 2009 nên không thuộc thập niên 1990. Trong ngoặc cuối, NDM xuất hiện hai lần, MBL là lớp chứa NDM, IMP và VIM, còn AmpC là cephalosporinase chứ không phải carbapenemase điển hình.</p>",
why=("This timeline is the frame for ESBL and CRE, the two main problems of the next slides.",
     "Dòng thời gian này là khung để hiểu ESBL và CRE, hai vấn đề chính của các slide sau."),
ex=[X("Order the enzyme groups by the drug pressure that favoured them: carbapenemases, penicillinases, ESBLs, TEM-1 type broad-spectrum enzymes.",
      "Sắp xếp các nhóm enzyme theo áp lực thuốc đã chọn lọc chúng: carbapenemase, penicillinase, ESBL, enzyme phổ rộng kiểu TEM-1.",
      "The order starts with penicillinases, which were favoured by penicillin. TEM-1 type enzymes follow under wider penicillins and early cephalosporins, ESBLs then follow under third-generation cephalosporins, and carbapenemases come last under carbapenems. The existence of an enzyme may precede the drug; the drug changes how common it becomes.",
      "Thứ tự bắt đầu với penicillinase, được chọn lọc bởi penicillin. Tiếp theo là enzyme kiểu TEM-1 dưới áp lực của penicillin phổ rộng hơn và cephalosporin đời đầu, rồi đến ESBL dưới áp lực của cephalosporin thế hệ ba, và cuối cùng là carbapenemase dưới áp lực của carbapenem. Enzyme có thể tồn tại trước thuốc; thuốc làm thay đổi mức độ phổ biến của nó.")],
refs=PM(3055168, 5326330, 20065329, 16223952, 19770275, 17630334)),

S(66, "Beta-lactamase-producing Enterobacteriaceae", "Enterobacteriaceae sinh beta-lactamase", "v3",
"<p>The title says beta-lactamases resistant, but the intended meaning is Enterobacteriaceae that are resistant <b>because they produce</b> beta-lactamases. The important ones are often plasmid-encoded and therefore transferable among Gram-negative bacteria.</p>"
"<p>We can classify these enzymes by spectrum. Penicillinase has a narrow spectrum, TEM and SHV have a broad spectrum, and ESBLs have an extended spectrum. ESBLs hydrolyse third-generation cephalosporins and aztreonam but are inhibited by clavulanic acid. Classic ESBLs arise from TEM-1, TEM-2 or SHV-1 by amino acid changes around the active site, a nice case of mutation acting on a gene that already travels on a plasmid.</p>"
"<p>The slide needs two updates. The count of 70 TEM and 15 SHV types is old: a database survey in 2009 listed 150 numbered TEM enzymes, and 117 SHV variants had been assigned by 2010. And the CTX-M family, not derived from TEM or SHV, is a major ESBL group that this slide omits.</p>",
"<p>Tiêu đề ghi beta-lactamases resistant, nhưng ý muốn nói Enterobacteriaceae kháng thuốc <b>do sinh</b> beta-lactamase. Những enzyme quan trọng thường được mã hóa trên plasmid nên truyền được giữa các vi khuẩn Gram âm.</p>"
"<p>Ta có thể phân loại các enzyme này theo phổ tác dụng. Penicillinase có phổ hẹp, TEM và SHV có phổ rộng, còn ESBL có phổ mở rộng. ESBL thủy phân cephalosporin thế hệ ba và aztreonam nhưng bị acid clavulanic ức chế. ESBL kinh điển sinh ra từ TEM-1, TEM-2 hoặc SHV-1 do thay đổi acid amin quanh trung tâm hoạt động, một ví dụ đẹp về đột biến tác động lên gen vốn đã đi cùng plasmid.</p>"
"<p>Slide này cần được cập nhật ở hai điểm. Con số 70 loại TEM và 15 loại SHV đã cũ: một khảo sát cơ sở dữ liệu năm 2009 liệt kê 150 enzyme TEM đã đánh số, và đến năm 2010 đã có 117 biến thể SHV được gán tên. Ngoài ra họ CTX-M, không bắt nguồn từ TEM hay SHV, là một nhóm ESBL lớn mà slide bỏ sót.</p>",
why=("ESBL producers remove most penicillins and cephalosporins from the treatment options.",
     "Vi khuẩn sinh ESBL loại phần lớn penicillin và cephalosporin khỏi các lựa chọn điều trị."),
ex=[X("How does an ESBL differ from the TEM-1 enzyme it may come from, in substrate range and in origin?",
      "ESBL khác enzyme TEM-1 mà nó có thể bắt nguồn ở phổ cơ chất và nguồn gốc ra sao?",
      "TEM-1 is broad-spectrum and does not efficiently destroy third-generation cephalosporins. An ESBL variant has amino acid substitutions near the active site that extend hydrolysis to these drugs and aztreonam, while it usually stays inhibited by clavulanate.",
      "TEM-1 có phổ rộng nhưng không phá hiệu quả cephalosporin thế hệ ba. Biến thể ESBL có thay thế acid amin gần trung tâm hoạt động, mở rộng khả năng thủy phân sang các thuốc này và aztreonam, đồng thời thường vẫn bị clavulanate ức chế.")],
refs=PM(16223952, 19995920, 19698099, 20942904, 14693512)),

S(67, "Genetic routes to beta-lactamases", "Con đường di truyền tạo beta-lactamase", "v2",
"<p>The picture pairs three enzymes with three genetic events: penicillinase <em>blaZ</em> with transformation, the broad-spectrum <em>bla</em><sub>TEM</sub> with plasmid transfer, and TEM-related ESBLs with mutation. Read the last two as the key sequence: a gene spreads on a plasmid and then diversifies by point mutation.</p>"
"<p>The first column needs a caution. <em>blaZ</em> is the penicillinase gene of staphylococci, which are Gram-positive, and in <em>S. aureus</em> it is typically located on plasmids or transposons (see slide 80). The picture should therefore not be read as saying that <em>blaZ</em> spreads mainly by transformation, or that it belongs to Enterobacteriaceae.</p>",
"<p>Hình ghép ba enzyme với ba sự kiện di truyền: penicillinase <em>blaZ</em> với biến nạp, enzyme phổ rộng <em>bla</em><sub>TEM</sub> với truyền plasmid, và ESBL họ TEM với đột biến. Hãy đọc hai cột sau như trình tự then chốt: gen lan theo plasmid rồi đa dạng hóa nhờ đột biến điểm.</p>"
"<p>Cột đầu cần thận trọng. <em>blaZ</em> là gen penicillinase của tụ cầu, vốn Gram dương, và ở <em>S. aureus</em> nó thường nằm trên plasmid hoặc transposon (xem slide 80). Vì vậy không nên hiểu hình là <em>blaZ</em> lan chủ yếu bằng biến nạp, hay nó thuộc Enterobacteriaceae.</p>",
ex=[X("Which of the three events in the picture creates a new enzyme variant, and which only move an existing gene?",
      "Trong ba sự kiện trên hình, sự kiện nào tạo biến thể enzyme mới, sự kiện nào chỉ di chuyển gen sẵn có?",
      "Only mutation creates a new variant. Transformation and plasmid transfer move an existing gene into a new cell.",
      "Chỉ có đột biến tạo ra biến thể mới. Biến nạp và truyền plasmid chỉ đưa gen sẵn có sang tế bào mới.")],
refs=PM(16223952, 12727914, 30068738)),

S(68, "Carbapenem-resistant Enterobacteriaceae", "Enterobacteriaceae kháng carbapenem (CRE)", "v3",
"<p>Carbapenems are reserved for serious multidrug-resistant infections, so CRE are a major threat. Learn the carbapenemases by molecular class.</p>"
"<ul><li><b>Class A</b> (serine): IMI, NMC and SME are mostly chromosomal, whereas KPC and GES are carried on plasmids or other mobile elements. MNC on the slide appears to be a misprint of NMC.</li>"
"<li><b>Class B</b> (zinc metalloenzymes): this class includes IMP, VIM, SPM and NDM. These enzymes do not efficiently hydrolyse aztreonam. SPM is mainly known from <em>Pseudomonas aeruginosa</em>.</li>"
"<li><b>Class C</b>: AmpC is a cephalosporinase. It is not usually a true carbapenemase, though AmpC plus reduced drug entry can give carbapenem resistance.</li>"
"<li><b>Class D</b>: this class contains the OXA enzymes, including the OXA-48-like group.</li></ul>"
"<p>The claim that CRE are resistant to all penicillins, cephalosporins and carbapenems is too absolute. The pattern depends on the enzyme; OXA carbapenemases, for instance, hydrolyse extended-spectrum cephalosporins poorly or not at all. The real danger is that the same plasmids or strains often carry resistance to fluoroquinolones and aminoglycosides too.</p>",
"<p>Carbapenem được dành cho nhiễm trùng đa kháng nặng, nên CRE là mối đe dọa lớn. Hãy học carbapenemase theo lớp phân tử.</p>"
"<ul><li><b>Lớp A</b> (serine): IMI, NMC và SME chủ yếu nằm trên nhiễm sắc thể, trong khi KPC và GES nằm trên plasmid hoặc yếu tố vận động khác. MNC trên slide có vẻ là lỗi in của NMC.</li>"
"<li><b>Lớp B</b> (metalloenzyme cần kẽm): lớp này gồm IMP, VIM, SPM và NDM. Các enzyme này không thủy phân hiệu quả aztreonam. SPM được biết chủ yếu ở <em>Pseudomonas aeruginosa</em>.</li>"
"<li><b>Lớp C</b>: AmpC là cephalosporinase. Thông thường nó không phải carbapenemase thực thụ, dù AmpC cộng với giảm thuốc vào tế bào có thể gây kháng carbapenem.</li>"
"<li><b>Lớp D</b>: lớp này gồm các enzyme OXA, trong đó có nhóm giống OXA-48.</li></ul>"
"<p>Nhận định rằng CRE kháng tất cả penicillin, cephalosporin và carbapenem là quá tuyệt đối. Kiểu kháng phụ thuộc enzyme; chẳng hạn carbapenemase nhóm OXA thủy phân cephalosporin phổ mở rộng rất yếu hoặc không thủy phân. Nguy hiểm thực sự là cùng plasmid hay chủng đó thường mang cả kháng fluoroquinolone và aminoglycoside.</p>",
why=("The Ambler class predicts which drugs and inhibitors may still work.",
     "Lớp Ambler giúp dự đoán thuốc và chất ức chế nào còn có thể tác dụng."),
ex=[X("Assign KPC, NDM, AmpC and OXA-48 to molecular classes. Which needs zinc?",
      "Xếp KPC, NDM, AmpC và OXA-48 vào lớp phân tử. Enzyme nào cần kẽm?",
      "KPC belongs to class A, NDM to class B, AmpC to class C and OXA-48 to class D. Only class B (NDM here) is a zinc metalloenzyme; the other three use an active-site serine.",
      "KPC thuộc lớp A, NDM thuộc lớp B, AmpC thuộc lớp C và OXA-48 thuộc lớp D. Chỉ lớp B (ở đây là NDM) là metalloenzyme cần kẽm; ba enzyme còn lại dùng serine ở trung tâm hoạt động.")],
refs=PM(17630334, 19995920, 19136439, 31722889)),

S(69, "Global spread of KPC carbapenemases", "Sự lan rộng toàn cầu của carbapenemase KPC", "v2",
"<p>The map follows KPC from its first identification in the United States (isolate dated 1996) to other continents. Dark red marks places where KPC was endemic and predominant, such as the USA, Colombia, Brazil, Argentina, Italy, Greece, Poland, Israel and China. Green shades mark places where other carbapenemase types predominated, for instance India.</p>"
"<p>It comes from a review published in 2013, so treat it as a historical snapshot, not the present distribution. A white area means that the map shows no information there, which is not the same as absence.</p>",
"<p>Bản đồ theo dõi KPC từ lần xác định đầu tiên tại Hoa Kỳ (chủng năm 1996) sang các châu lục khác. Màu đỏ sẫm là nơi KPC lưu hành và chiếm ưu thế, như Mỹ, Colombia, Brazil, Argentina, Ý, Hy Lạp, Ba Lan, Israel và Trung Quốc. Các sắc xanh lá là nơi loại carbapenemase khác chiếm ưu thế, ví dụ Ấn Độ.</p>"
"<p>Bản đồ lấy từ bài tổng quan công bố năm 2013, nên coi đó là ảnh chụp lịch sử, không phải phân bố hiện nay. Vùng trắng nghĩa là bản đồ không thể hiện thông tin ở đó, điều này khác với việc nơi đó không có vi khuẩn.</p>",
refs=PM(23969216, 22000347)),

S(70, "Distribution of metallo-beta-lactamases", "Phân bố của metallo-beta-lactamase", "v2",
"<p>Each colour represents one family of class B enzymes. IMP, VIM and NDM dots appear on most continents. SPM, GIM, SIM, AIM, KHM and DIM are shown in only one or two places; SPM, for example, is tied mainly to Brazil.</p>"
"<p>The slide gives no date or source, and a dot records detection, not frequency. Do not compare countries by counting dots, since surveillance effort differs.</p>",
"<p>Mỗi màu đại diện cho một họ enzyme lớp B. Chấm IMP, VIM và NDM có ở hầu hết các châu lục. SPM, GIM, SIM, AIM, KHM và DIM chỉ xuất hiện ở một hai nơi; chẳng hạn SPM gắn chủ yếu với Brazil.</p>"
"<p>Slide không ghi năm hay nguồn, và một chấm chỉ cho biết đã phát hiện, không cho biết tần suất. Đừng so sánh các nước bằng cách đếm chấm, vì mức độ giám sát khác nhau.</p>",
refs=PM(34129337, 22000347, 17630334)),

S(71, "Chromosomal integration of blaKPC", "Gen blaKPC tích hợp vào nhiễm sắc thể", "v2",
"<p>The starting cell carries <em>bla</em><sub>KPC</sub> inside transposon Tn<em>4401</em> on a plasmid. Two fates are drawn. On the left, Tn<em>4401</em> transposes to a second plasmid (isolate CAV1518). On the right, a larger block, Tn<em>4401</em> plus a 16 kb region, moves to the chromosome through IS<em>15</em>-&Delta;I; some descendants keep the plasmid copy (CAV1217) and others lose it (CAV1417).</p>"
"<p>This matters because a chromosomal gene is inherited stably even if the plasmid is lost. The study behind this figure also found that with a single chromosomal copy, one or both phenotypic carbapenemase tests could be negative.</p>",
"<p>Tế bào ban đầu mang <em>bla</em><sub>KPC</sub> trong transposon Tn<em>4401</em> trên plasmid. Hình vẽ hai số phận. Bên trái, Tn<em>4401</em> chuyển vị sang một plasmid thứ hai (chủng CAV1518). Bên phải, một khối lớn hơn, gồm Tn<em>4401</em> và vùng 16 kb, chuyển vào nhiễm sắc thể nhờ IS<em>15</em>-&Delta;I; một số hậu duệ giữ bản trên plasmid (CAV1217), số khác mất đi (CAV1417).</p>"
"<p>Điều này đáng quan tâm vì gen trên nhiễm sắc thể được di truyền ổn định kể cả khi mất plasmid. Nghiên cứu đứng sau hình này còn thấy khi chỉ có một bản trên nhiễm sắc thể, một hoặc cả hai xét nghiệm kiểu hình tìm carbapenemase có thể âm tính.</p>",
ex=[X("A laboratory relies only on a phenotypic carbapenemase test. What could it miss, and what would help?",
      "Một phòng xét nghiệm chỉ dựa vào thử kiểu hình carbapenemase. Họ có thể bỏ sót gì, và cách nào giúp ích?",
      "The laboratory could miss isolates with one chromosomal copy of <em>bla</em><sub>KPC</sub>. A molecular test for the gene, and long-read sequencing to show its location, would help.",
      "Phòng xét nghiệm có thể bỏ sót chủng chỉ có một bản <em>bla</em><sub>KPC</sub> trên nhiễm sắc thể. Xét nghiệm phân tử tìm gen, và giải trình tự đoạn dài để định vị gen, sẽ giúp ích.")],
refs=PM(28031204)),

S(72, "Evolution of a Klebsiella pneumoniae ST14 clone", "Tiến hóa của dòng Klebsiella pneumoniae ST14", "v2",
"<p>This figure gives a real-time view of evolution. It comes from a Korean surveillance study of 26 ST14 isolates collected over one year. The time axis runs downwards. The first isolate, KP617, carried two plasmids and 18 resistance genes; in the figure, numbers in brackets give genes and antibiotics resisted.</p>"
"<p>Later isolates gained more plasmids. In one branch, the insertion sequence IS<em>Ecp1</em> with <em>bla</em><sub>CTX-M-15</sub> jumped into the chromosomal gene <em>mgrB</em> and inactivated it, giving <b>colistin</b> resistance, while some plasmids and genes were lost.</p>"
"<p>Another branch also has the red insertion, plus a <em>phoP</em> mutation, yet is drawn as colistin susceptible. A secondary change in the PhoPQ system suppressing the effect of <em>mgrB</em> loss would explain this; such suppression has been reported for PhoQ, but whether this <em>phoP</em> change does it here is ⚠️ CHƯA XÁC MINH (not verified).</p>",
"<p>Đây là tiến hóa được quan sát theo thời gian thực, từ một nghiên cứu giám sát tại Hàn Quốc trên 26 chủng ST14 thu trong một năm. Trục thời gian đi từ trên xuống. Chủng đầu tiên, KP617, mang hai plasmid và 18 gen kháng; trên hình, số trong ngoặc là số gen và số kháng sinh bị kháng.</p>"
"<p>Các chủng sau nhận thêm plasmid. Ở một nhánh, trình tự chèn IS<em>Ecp1</em> cùng <em>bla</em><sub>CTX-M-15</sub> nhảy vào gen <em>mgrB</em> trên nhiễm sắc thể và bất hoạt nó, gây kháng <b>colistin</b>, đồng thời một số plasmid và gen bị mất.</p>"
"<p>Một nhánh khác cũng có đoạn chèn màu đỏ, thêm đột biến <em>phoP</em>, nhưng được vẽ là còn nhạy colistin. Một thay đổi thứ cấp trong hệ PhoPQ triệt tiêu hậu quả mất <em>mgrB</em> sẽ giải thích được điều này; kiểu triệt tiêu đó đã được báo cáo với PhoQ, còn việc đột biến <em>phoP</em> ở đây có làm vậy hay không thì ⚠️ CHƯA XÁC MINH.</p>",
why=("Resistance in one clone can change within months, so a single isolate is only a snapshot.",
     "Kiểu kháng của một dòng có thể thay đổi trong vài tháng, nên một chủng đơn lẻ chỉ là ảnh chụp nhất thời."),
ex=[X("KP25 carries fewer resistance genes (12) than KP617 (18) but resists more antibiotics. How is that possible?",
      "KP25 mang ít gen kháng (12) hơn KP617 (18) nhưng kháng nhiều kháng sinh hơn. Vì sao điều đó có thể xảy ra?",
      "Resistance does not depend on gene number alone. KP25 lost plasmids and genes but has an inactivated <em>mgrB</em>, a chromosomal change that adds colistin resistance, and it retained the genes that matter for the other classes.",
      "Mức kháng không chỉ phụ thuộc số gen. KP25 mất plasmid và gen nhưng có <em>mgrB</em> bị bất hoạt, một thay đổi trên nhiễm sắc thể bổ sung tính kháng colistin, và vẫn giữ các gen quan trọng cho những nhóm thuốc khác.")],
refs=PM(31128287, 31374222)),

S(73, "Tigecycline and carbapenem resistance together", "Đồng thời kháng tigecycline và carbapenem", "v2",
"<p>Two last-line options can be lost together. <em>tet</em>(X) genes encode an enzyme that chemically modifies tetracyclines, including tigecycline; <em>bla</em><sub>NDM-1</sub> encodes a metallo-carbapenemase.</p>"
"<p>You can follow the process by the numbers in the figure. (1) Recombination joins two <em>tet</em>(X) units carried with IS<em>CR2</em>. (2) The unit transposes into plasmids, one of which also picks up a shortened <em>bla</em><sub>NDM-1</sub> unit. (3) The plasmid spreads by conjugation. (4) The bacteria that carry it then expand as a clone. (5) Finally, the plasmid moves further by horizontal transmission among animals, humans and the environment.</p>"
"<p>The underlying study examined <em>Acinetobacter</em> from avian farms in China: 18 of 180 <em>tet</em>(X)-positive isolates also carried <em>bla</em><sub>NDM-1</sub>, mostly from waterfowl samples, and in six both genes lay on the same plasmid. The global arrows are a risk scenario rather than a traced route.</p>",
"<p>Hai lựa chọn cuối cùng có thể mất cùng lúc. Các gen <em>tet</em>(X) mã hóa enzyme biến đổi hóa học tetracycline, kể cả tigecycline; <em>bla</em><sub>NDM-1</sub> mã hóa một metallo-carbapenemase.</p>"
"<p>Bạn có thể theo dõi quá trình qua các số trên hình. (1) Tái tổ hợp nối hai đơn vị <em>tet</em>(X) đi cùng IS<em>CR2</em>. (2) Đơn vị này chuyển vị vào các plasmid, một plasmid còn nhận thêm đơn vị <em>bla</em><sub>NDM-1</sub> bị rút ngắn. (3) Plasmid lan truyền bằng tiếp hợp. (4) Sau đó, vi khuẩn mang plasmid nhân lên thành dòng. (5) Cuối cùng, plasmid tiếp tục truyền ngang giữa động vật, người và môi trường.</p>"
"<p>Nghiên cứu gốc khảo sát <em>Acinetobacter</em> từ trại gia cầm ở Trung Quốc: 18 trong 180 chủng dương tính <em>tet</em>(X) còn mang <em>bla</em><sub>NDM-1</sub>, chủ yếu từ mẫu thủy cầm, và ở sáu chủng hai gen nằm trên cùng plasmid. Các mũi tên toàn cầu là kịch bản rủi ro hơn là đường lây đã truy vết.</p>",
refs=PM(32122894, 31133751)),
]

# ---------------------------------------------------------------- 74-87
SLIDES += [
S(74, "Gram-positive bacteria: Staphylococcus aureus", "Vi khuẩn Gram dương: Staphylococcus aureus", "v1",
"<p>This slide opens the section on Gram-positive bacteria. <em>S. aureus</em> is both a common human coloniser and a serious pathogen, and it shows how virulence and resistance can be acquired by the same lineages.</p>",
"<p>Slide mở phần mới. <em>S. aureus</em> vừa thường trú trên người vừa là tác nhân gây bệnh nguy hiểm, và cho thấy độc lực cùng tính kháng có thể được cùng một dòng thu nhận.</p>"),

S(75, "Virulence determinants in S. aureus", "Các yếu tố độc lực của S. aureus", "v2",
"<p>You can sort these determinants into two groups. <b>Surface proteins</b> on the left (protein A, clumping factor, fibronectin, collagen and elastin binding proteins, and coagulase as drawn) help the cell attach and evade immunity. <b>Secreted proteins</b> on the right include toxins (TSST-1, enterotoxins, haemolysins), enzymes such as staphylokinase, and Panton-Valentine leukocidin.</p>"
"<p>In the centre is <b>agr</b>, the quorum sensing system. AgrB processes AgrD into a signal peptide (AIP). When AIP accumulates, it activates the sensor kinase AgrC, which leads to phosphorylation of AgrA. AgrA drives promoters P2 and P3; RNAIII from P3 raises the production of many exoproteins and lowers several colonisation factors. In short, the bacteria favour adhesion when cells are few, and they favour attack when cells are many.</p>",
"<p>Bạn có thể chia các yếu tố này thành hai nhóm. <b>Protein bề mặt</b> bên trái (protein A, clumping factor, các protein gắn fibronectin, collagen và elastin, cùng coagulase như hình vẽ) giúp tế bào bám dính và né miễn dịch. <b>Protein tiết</b> bên phải gồm độc tố (TSST-1, enterotoxin, hemolysin), enzyme như staphylokinase và Panton-Valentine leukocidin.</p>"
"<p>Ở giữa là <b>agr</b>, hệ thống cảm nhận mật độ (quorum sensing). AgrB xử lý AgrD thành peptide tín hiệu (AIP). Khi AIP tích lũy, nó hoạt hóa kinase cảm biến AgrC, dẫn đến phosphoryl hóa AgrA. AgrA khởi động promoter P2 và P3; RNAIII từ P3 làm tăng sản xuất nhiều protein ngoại tiết và giảm một số yếu tố định cư. Nói ngắn gọn, vi khuẩn ưu tiên bám dính khi mật độ tế bào thấp và ưu tiên tấn công khi mật độ tế bào cao.</p>",
ex=[X("What would you expect for toxin secretion and surface adhesins in an <em>agr</em>-defective mutant at high cell density?",
      "Ở mật độ tế bào cao, chủng đột biến hỏng <em>agr</em> sẽ tiết độc tố và biểu hiện protein bám ra sao?",
      "I would expect the mutant to secrete fewer toxins and exoenzymes and to display relatively more of several colonisation factors, because the switch driven by RNAIII does not occur.",
      "Chủng đột biến được dự đoán sẽ tiết ít độc tố và enzyme ngoại bào hơn, đồng thời biểu hiện tương đối nhiều hơn một số yếu tố định cư, vì không xảy ra chuyển đổi do RNAIII điều khiển.")],
refs=PM(26579084, 24336184)),

S(76, "Mobile genetic elements of S. aureus", "Yếu tố di truyền vận động ở S. aureus", "v2",
"<p>The slide lists plasmids, transposons, insertion sequences, prophages, pathogenicity islands and staphylococcal cassette chromosomes. These elements carry many virulence factors and resistance genes, including the gene that defines MRSA.</p>"
"<p>In the diagram, a phage injects DNA that integrates as a prophage and later leaves in particles carrying new genes. A plasmid can integrate into the chromosome or persist on its own, and transposons or insertion sequences shuttle segments between chromosome and plasmids (the numbered arrows).</p>",
"<p>Slide liệt kê plasmid, transposon, trình tự chèn, prophage, đảo gây bệnh và cassette nhiễm sắc thể tụ cầu. Các yếu tố này mang nhiều yếu tố độc lực và gen kháng, kể cả gen định nghĩa MRSA.</p>"
"<p>Trên sơ đồ, phage bơm ADN vào, ADN tích hợp thành prophage, sau đó rời đi trong các hạt mang gen mới. Plasmid có thể tích hợp vào nhiễm sắc thể hoặc tồn tại độc lập, còn transposon hay trình tự chèn chuyển các đoạn qua lại giữa nhiễm sắc thể và plasmid (các mũi tên đánh số).</p>",
refs=PM(20668911, 30068738)),

S(77, "Rise of resistance in S. aureus", "Sự gia tăng tính kháng ở S. aureus", "v3",
"<p>The chart shows two waves of resistance. <b>Penicillin resistance</b> rose from near zero in the 1940s, first in hospital strains, with community strains following years later along a similar curve. By the end of the chart both are above 90%.</p>"
"<p><b>Methicillin resistance</b> repeats the pattern. It appears first in hospital strains and later in community strains, which climb steeply after 2000.</p>"
"<p>The chart has no source and its values are best read as a schematic trend. In particular, the community MRSA curve ending near 65% is not a worldwide figure; MRSA frequency varies greatly between places. The title also misspells <em>Staphylococcus</em>.</p>",
"<p>Đồ thị cho thấy hai làn sóng kháng thuốc. <b>Kháng penicillin</b> tăng từ gần bằng không ở thập niên 1940, trước hết ở chủng bệnh viện, chủng cộng đồng theo sau nhiều năm với đường cong tương tự. Cuối đồ thị cả hai đều trên 90%.</p>"
"<p><b>Kháng methicillin</b> lặp lại khuôn mẫu đó. Nó xuất hiện ở chủng bệnh viện trước, sau đó mới đến chủng cộng đồng, và đường cộng đồng tăng dốc sau năm 2000.</p>"
"<p>Đồ thị không ghi nguồn và các giá trị nên được đọc như xu hướng sơ đồ. Đặc biệt, đường MRSA cộng đồng kết thúc gần 65% không phải số liệu toàn thế giới; tần suất MRSA rất khác nhau giữa các nơi. Tiêu đề cũng viết sai chính tả <em>Staphylococcus</em>.</p>",
why=("Resistance that starts in hospitals can later establish itself in the community.",
     "Tính kháng khởi phát trong bệnh viện về sau có thể bám trụ ngoài cộng đồng."),
ex=[X("What two features do the penicillin and methicillin curves share?",
      "Đường kháng penicillin và kháng methicillin có hai đặc điểm chung nào?",
      "Both curves appear first in hospital-acquired strains and later in community-acquired strains, and both keep rising once established. The community curve lags but can climb fast.",
      "Cả hai đường đều xuất hiện trước ở chủng mắc tại bệnh viện rồi mới đến chủng cộng đồng, và đều tiếp tục tăng sau khi đã hình thành. Đường cộng đồng đi sau nhưng có thể tăng rất nhanh.")],
refs=PM(19680247, 29849094)),

S(78, "Evolution of antibiotic resistance in S. aureus", "Tiến hóa tính kháng kháng sinh ở S. aureus", "v3",
"<p>You should remember the following sequence. Susceptible <em>S. aureus</em> first acquired penicillin resistance through penicillinase. Methicillin resistance (<b>MRSA</b>) was then reported from the 1960s. Later, under vancomycin use, strains with reduced susceptibility to vancomycin appeared.</p>"
"<p><b>VISA</b> (intermediate) was reported from Japan in 1997 and arises from changes in the organism's own cell wall. <b>VRSA</b> (high-level resistance) comes from acquiring <em>vanA</em>.</p>"
"<p>The slide needs two corrections. The first VRSA isolates in the United States date from <b>2002</b>, not 2000. And vancomycin-resistant enterococci (VRE) are a different genus: they do not evolve from MRSA. They were already reported in 1988, and they matter here as the donor of <em>vanA</em> to <em>S. aureus</em>.</p>",
"<p>Bạn cần nhớ trình tự sau. Trước hết, <em>S. aureus</em> nhạy trở nên kháng penicillin nhờ penicillinase. Sau đó, tính kháng methicillin (<b>MRSA</b>) được báo cáo từ thập niên 1960. Về sau, dưới áp lực dùng vancomycin, các chủng giảm nhạy với vancomycin xuất hiện.</p>"
"<p><b>VISA</b> (trung gian) được báo cáo từ Nhật Bản năm 1997, do thay đổi ở thành tế bào của chính vi khuẩn. Ngược lại, <b>VRSA</b> (kháng mức cao) hình thành do vi khuẩn thu nhận <em>vanA</em>.</p>"
"<p>Slide cần được chỉnh ở hai điểm. Các chủng VRSA đầu tiên tại Hoa Kỳ xuất hiện năm <b>2002</b>, không phải 2000. Và cầu khuẩn ruột kháng vancomycin (VRE) thuộc chi khác: chúng không tiến hóa từ MRSA. VRE đã được báo cáo từ năm 1988 và liên quan ở đây vì là nguồn cho <em>vanA</em> sang <em>S. aureus</em>.</p>",
why=("VISA and VRSA contrast two routes: mutation of the own cell wall against acquisition of a foreign gene cluster.",
     "VISA và VRSA đối lập hai con đường: đột biến thành tế bào của chính mình so với thu nhận cụm gen ngoại lai."),
ex=[X("Contrast VISA and VRSA in genetic origin and mechanism.",
      "So sánh VISA và VRSA về nguồn gốc di truyền và cơ chế.",
      "VISA arises from accumulated chromosomal changes, which produce an altered and thickened cell wall that traps vancomycin, and its resistance is intermediate. VRSA arises when <em>S. aureus</em> acquires <em>vanA</em> on Tn<em>1546</em> from <em>Enterococcus</em>. Its cell wall precursors then end in D-Ala-D-Lac, so vancomycin binds poorly and resistance is high-level.",
      "VISA hình thành do tích lũy các thay đổi trên nhiễm sắc thể, khiến thành tế bào biến đổi, dày lên và giữ chân vancomycin, nên mức kháng là trung gian. VRSA hình thành khi <em>S. aureus</em> thu nhận <em>vanA</em> trên Tn<em>1546</em> từ <em>Enterococcus</em>. Khi đó tiền chất thành tế bào tận cùng bằng D-Ala-D-Lac, vì vậy vancomycin gắn kém và vi khuẩn kháng ở mức cao.")],
refs=PM(9249217, 12139181, 12672861, 2968517, 29849094, 12727914, 19506057)),

S(79, "Worldwide prevalence of MRSA", "Tỷ lệ MRSA trên thế giới", "v1",
"<p>The colour scale runs from green (under 10%) to dark blue (70% and above) and shows the share of <em>S. aureus</em> that is methicillin resistant. On this map Nordic countries are in the lowest band, while the Americas and parts of East Asia are much higher. Grey areas are places with no data.</p>"
"<p>The slide shows no year or study design, so individual country values should not be quoted as current. However, the general message that geographical differences are large is well supported.</p>",
"<p>Thang màu chạy từ xanh lá (dưới 10%) đến xanh đen (từ 70% trở lên), biểu thị tỷ lệ <em>S. aureus</em> kháng methicillin. Trên bản đồ này các nước Bắc Âu ở dải thấp nhất, còn châu Mỹ và một phần Đông Á cao hơn nhiều. Các vùng màu xám là nơi không có dữ liệu.</p>"
"<p>Slide không ghi năm hay thiết kế nghiên cứu, nên không trích số của từng nước như số hiện hành. Tuy vậy, thông điệp chung rằng chênh lệch địa lý rất lớn thì có cơ sở vững.</p>",
refs=PM(29849094, 39299261)),

S(80, "Drug resistance mechanisms in S. aureus", "Cơ chế kháng thuốc ở S. aureus", "v3",
"<p>Each row of the table gives a drug, its resistance gene, the gene product, the mechanism and the location, where C means chromosome, Pl means plasmid and Tn means transposon. You can group the rows by mechanism as follows.</p>"
"<ul><li><b>Destroy or modify the drug</b>: <em>blaZ</em> encodes a beta-lactamase, <em>aac</em> and <em>aph</em> modify aminoglycosides, and <em>vat</em> modifies dalfopristin.</li>"
"<li><b>Change or replace the target</b>: <em>mecA</em> makes PBP2a, which binds beta-lactams poorly; mutations in <em>parC</em> and <em>gyrA</em> protect against quinolones; <em>dfrB</em> acts against trimethoprim; mutations in 23S rRNA cause linezolid resistance; and <em>erm</em> genes encode methylases that modify the ribosome.</li>"
"<li><b>Make a different building block</b>: the cell builds D-Ala-D-Lac instead of D-Ala-D-Ala, which gives vancomycin resistance.</li>"
"<li><b>Other</b>: overproduction of p-aminobenzoic acid leads to sulfonamide resistance, and in VISA a thickened wall traps vancomycin.</li></ul>"
"<p>The table needs two notes. The gene cell for the second glycopeptide row is empty: the missing entry is <em>vanA</em>. In the <em>mecA</em> row, reduced affinity for PBP should be read as the reduced affinity of PBP2a for beta-lactams.</p>",
"<p>Mỗi hàng của bảng cho biết thuốc, gen kháng, sản phẩm của gen, cơ chế và vị trí, trong đó C là nhiễm sắc thể, Pl là plasmid và Tn là transposon. Bạn có thể nhóm các hàng theo cơ chế như sau.</p>"
"<ul><li><b>Phá hủy hoặc biến đổi thuốc</b>: <em>blaZ</em> mã hóa beta-lactamase, <em>aac</em> và <em>aph</em> biến đổi aminoglycoside, còn <em>vat</em> biến đổi dalfopristin.</li>"
"<li><b>Thay đổi hoặc thay thế đích</b>: <em>mecA</em> tạo PBP2a gắn beta-lactam kém; đột biến <em>parC</em> và <em>gyrA</em> gây kháng quinolone; <em>dfrB</em> gây kháng trimethoprim; đột biến 23S rRNA gây kháng linezolid; còn các gen <em>erm</em> mã hóa methylase biến đổi ribosome.</li>"
"<li><b>Tạo đơn vị cấu trúc khác</b>: tế bào tạo D-Ala-D-Lac thay cho D-Ala-D-Ala, nhờ đó kháng được vancomycin.</li>"
"<li><b>Khác</b>: việc sản xuất thừa acid p-aminobenzoic gây kháng sulfonamide, còn ở VISA thì thành tế bào dày giữ chân vancomycin.</li></ul>"
"<p>Bảng này cần hai ghi chú. Ô gen ở hàng glycopeptide thứ hai bị bỏ trống: mục còn thiếu là <em>vanA</em>. Ở hàng <em>mecA</em>, cụm reduced affinity for PBP nên hiểu là PBP2a có ái lực thấp với beta-lactam.</p>",
why=("The table links each gene to a mechanism and to its ability to spread.",
     "Bảng này nối từng gen với cơ chế và với khả năng lan truyền của nó."),
ex=[X("Both <em>blaZ</em> and <em>mecA</em> give beta-lactam resistance. How do the mechanisms differ?",
      "<em>blaZ</em> và <em>mecA</em> đều gây kháng beta-lactam. Cơ chế khác nhau thế nào?",
      "<em>blaZ</em> encodes a beta-lactamase that hydrolyses the drug. <em>mecA</em> encodes PBP2a, an alternative transpeptidase that keeps building cell wall because it binds beta-lactams poorly. The first gene therefore attacks the drug, whereas the second replaces the target.",
      "<em>blaZ</em> mã hóa beta-lactamase thủy phân thuốc. <em>mecA</em> mã hóa PBP2a, một transpeptidase thay thế vẫn xây thành tế bào vì gắn beta-lactam kém. Như vậy, gen thứ nhất tấn công thuốc, còn gen thứ hai thay thế đích.")],
refs=PM(12727914, 29849094, 19506057)),

S(81, "Origin of hospital and community MRSA from MSSA", "Nguồn gốc MRSA bệnh viện và cộng đồng từ MSSA", "v3",
"<p>Start from one methicillin-susceptible background, sequence type 30 (ST30). The figure shows two branches that grow from it.</p>"
"<p>In the <b>hospital branch</b>, ST30 acquires SCC<em>mec</em> elements and gives rise to ST36-MRSA-II, the epidemic clone EMRSA-16.</p>"
"<p>In the <b>community branch</b>, ST30 acquires the PVL genes, giving the penicillin-resistant phage type 80/81 clone that caused outbreaks in the 1950s. Its descendants later took up the small SCC<em>mec</em> type IV and re-emerged as community MRSA, the Southwest Pacific (SWP) clone.</p>"
"<p>The key idea is that methicillin resistance and toxin genes are acquired separately, horizontally, on different elements.</p>",
"<p>Xuất phát từ một nền nhạy methicillin, kiểu trình tự 30 (ST30). Từ nền này, hình vẽ hai nhánh.</p>"
"<p>Ở <b>nhánh bệnh viện</b>, ST30 thu nhận các yếu tố SCC<em>mec</em> và sinh ra ST36-MRSA-II, dòng dịch EMRSA-16.</p>"
"<p>Ở <b>nhánh cộng đồng</b>, ST30 nhận gen PVL, thành dòng phage type 80/81 kháng penicillin từng gây dịch thập niên 1950. Hậu duệ của nó về sau nhận SCC<em>mec</em> type IV cỡ nhỏ và tái xuất dưới dạng MRSA cộng đồng, dòng Tây Nam Thái Bình Dương (SWP).</p>"
"<p>Ý chính là tính kháng methicillin và gen độc tố được thu nhận riêng rẽ, theo chiều ngang, trên các yếu tố khác nhau.</p>",
why=("It shows how virulence and resistance can combine in one successful clone.",
     "Slide cho thấy độc lực và tính kháng có thể hội tụ trong một dòng thành công."),
ex=[X("In the community branch, which gene set arrived first, PVL or SCC<em>mec</em>, and what did each contribute?",
      "Ở nhánh cộng đồng, bộ gen nào đến trước, PVL hay SCC<em>mec</em>, và mỗi bộ đóng góp gì?",
      "The PVL genes came first and contribute a leukocyte-killing toxin (virulence). SCC<em>mec</em> type IV came later and contributes methicillin resistance through <em>mecA</em>.",
      "Gen PVL đến trước và đóng góp độc tố diệt bạch cầu, tức là độc lực. SCC<em>mec</em> type IV đến sau và đóng góp tính kháng methicillin qua <em>mecA</em>.")],
refs=PM(15811459, 10698988)),

S(82, "Evolution of MRSA clones worldwide", "Tiến hóa các dòng MRSA trên thế giới", "v2",
"<p>Three paths lead away from an ST8 ancestor. On the <b>left</b>, acquisition of SCC<em>mec</em> IV gives USA500, which later gained toxin genes, PVL and the ACME element to become USA300. In the <b>middle</b>, SCC<em>mec</em> I and further changes give the archaic clone (ST250, strain COL), then the Iberian clone (ST247). On the <b>right</b>, a large chromosomal recombination between ST8 and ST30 founded ST239, the Portuguese/Brazilian and Chinese clones.</p>"
"<p>Genes marked with an asterisk appear to denote sequence changes; <em>yqiL</em> and <em>gmk</em> are among the genes used for sequence typing, so changes in them alter the ST number.</p>"
"<p>The study behind this work adds a nuance. The high virulence of USA300 was already present in USA500 and depended largely on expression of core genome genes, so acquired elements are not the whole story.</p>",
"<p>Ba con đường đi ra từ tổ tiên ST8. Ở nhánh <b>trái</b>, việc nhận SCC<em>mec</em> IV tạo ra USA500, dòng này sau đó nhận thêm gen độc tố, PVL và yếu tố ACME để thành USA300. Ở nhánh <b>giữa</b>, SCC<em>mec</em> I cùng các thay đổi khác tạo dòng cổ (ST250, chủng COL), rồi dòng Iberia (ST247). Ở nhánh <b>phải</b>, một đợt tái tổ hợp đoạn lớn trên nhiễm sắc thể giữa ST8 và ST30 lập ra ST239, gồm dòng Bồ Đào Nha/Brazil và dòng Trung Quốc.</p>"
"<p>Gen có dấu sao có vẻ chỉ thay đổi trình tự; <em>yqiL</em> và <em>gmk</em> thuộc các gen dùng để định kiểu trình tự, nên thay đổi ở chúng làm đổi số ST.</p>"
"<p>Nghiên cứu đứng sau hình này bổ sung một điểm tinh tế. Độc lực cao của USA300 đã có ở USA500 và phụ thuộc phần lớn vào biểu hiện gen lõi, nên yếu tố thu nhận không phải toàn bộ câu chuyện.</p>",
refs=PM(19293374, 14762000, 10698988)),

S(83, "SCCmec types", "Các kiểu SCCmec", "v3",
"<p>SCC<em>mec</em> is the mobile element that carries <em>mecA</em> and inserts near <em>orfX</em>. Two modules define its type: the <b><em>mec</em> complex</b> (<em>mecA</em> with regulators such as <em>mecR1</em> and <em>mecI</em>, or their truncated forms and insertion sequences) and the <b><em>ccr</em> complex</b>, recombinase genes that cut the element out and insert it.</p>"
"<p>The types also differ in size. Types II and III are large and carry extra resistance genes, for example <em>ermA</em> in type II, and are linked with hospital MRSA. Types IV and V are small and are typical of community MRSA. The slide shows types I to VIII; fifteen types have since been recognised. The unit printed as kpb means kb.</p>",
"<p>SCC<em>mec</em> là yếu tố vận động mang <em>mecA</em>, chèn gần gen <em>orfX</em>. Kiểu của nó được xác định bởi hai mô đun: <b>phức hợp <em>mec</em></b> (<em>mecA</em> cùng gen điều hòa như <em>mecR1</em>, <em>mecI</em>, hoặc dạng cụt và trình tự chèn) và <b>phức hợp <em>ccr</em></b>, các gen recombinase cắt yếu tố ra và chèn vào.</p>"
"<p>Các type cũng khác nhau về kích thước. Type II và III lớn, mang thêm gen kháng, ví dụ <em>ermA</em> ở type II, gắn với MRSA bệnh viện. Type IV và V nhỏ, điển hình cho MRSA cộng đồng. Slide vẽ type I đến VIII; đến nay đã công nhận mười lăm type. Đơn vị in là kpb nghĩa là kb.</p>",
why=("SCCmec typing is a standard tool to tell MRSA lineages apart in outbreak studies.",
     "Định type SCCmec là công cụ chuẩn để phân biệt các dòng MRSA khi điều tra dịch."),
ex=[X("Two MRSA isolates carry SCC<em>mec</em> II and SCC<em>mec</em> IV. Which is more suggestive of a hospital background, and can typing alone prove where it was acquired?",
      "Hai chủng MRSA mang SCC<em>mec</em> II và SCC<em>mec</em> IV. Chủng nào gợi ý nguồn bệnh viện hơn, và chỉ định type có chứng minh được nơi mắc không?",
      "SCC<em>mec</em> II is more suggestive of a hospital lineage. Typing alone cannot prove where the isolate was acquired, because the association is statistical and the boundary has blurred, so epidemiological data and typing of the chromosome (for example MLST or whole-genome sequencing) are also needed.",
      "SCC<em>mec</em> type II gợi ý dòng bệnh viện nhiều hơn. Tuy nhiên, chỉ định type không chứng minh được nơi mắc, vì liên hệ này mang tính thống kê và ranh giới đã mờ, nên cần thêm dữ liệu dịch tễ và định kiểu nhiễm sắc thể (ví dụ MLST hoặc giải trình tự toàn bộ gen).")],
refs=PM(19721075, 41220211, 42938712)),

S(84, "Emergence of VRSA", "Sự hình thành VRSA", "v3",
"<p>The process involves two partners. The donor is a glycopeptide-resistant <em>Enterococcus</em> that carries <em>vanA</em> on transposon Tn<em>1546</em> on a plasmid, and the recipient is an MRSA cell.</p>"
"<p><b>Step 1, conjugation</b>: in this step, the enterococcal plasmid enters <em>S. aureus</em>, which becomes vancomycin resistant. If the plasmid is maintained, the story ends there.</p>"
"<p><b>Step 2, transposition</b>: in this step, Tn<em>1546</em> jumps to a resident staphylococcal plasmid. The enterococcal plasmid can then be lost while resistance stays, because the gene now sits on a replicon that <em>S. aureus</em> keeps well.</p>"
"<p>The title says conjugation and <b>transformation</b>, but the figure shows conjugation and <b>transposition</b>. The word in the title appears to be an error.</p>",
"<p>Quá trình này có hai đối tác. Tế bào cho là một <em>Enterococcus</em> kháng glycopeptide mang <em>vanA</em> trên transposon Tn<em>1546</em> nằm trên plasmid, còn tế bào nhận là một MRSA.</p>"
"<p><b>Bước 1, tiếp hợp</b>: ở bước này, plasmid của cầu khuẩn ruột vào <em>S. aureus</em>, khiến nó kháng vancomycin. Nếu plasmid được duy trì thì quá trình dừng ở đó.</p>"
"<p><b>Bước 2, chuyển vị</b>: ở bước này, Tn<em>1546</em> nhảy sang một plasmid tụ cầu có sẵn. Khi đó plasmid của cầu khuẩn ruột có thể mất mà tính kháng vẫn còn, vì gen đã nằm trên replicon mà <em>S. aureus</em> giữ tốt.</p>"
"<p>Tiêu đề ghi tiếp hợp và <b>biến nạp</b> (transformation), nhưng hình vẽ tiếp hợp và <b>chuyển vị</b> (transposition). Từ trong tiêu đề có vẻ là lỗi.</p>",
why=("It joins the concepts of the lecture in one real case: conjugation, transposon, plasmid and a last-line drug.",
     "Slide gói các khái niệm của bài vào một ca thật: tiếp hợp, transposon, plasmid và một thuốc tuyến cuối."),
ex=[X("Why can an <em>S. aureus</em> cell remain vancomycin resistant after losing the plasmid it received from <em>Enterococcus</em>?",
      "Vì sao <em>S. aureus</em> vẫn kháng vancomycin sau khi mất plasmid nhận từ <em>Enterococcus</em>?",
      "The cell remains resistant because Tn<em>1546</em> carrying <em>vanA</em> had already transposed onto a resident staphylococcal plasmid before the donor plasmid was lost. The gene survives on the new replicon.",
      "Tế bào vẫn kháng vì Tn<em>1546</em> mang <em>vanA</em> đã chuyển vị sang plasmid tụ cầu có sẵn trước khi plasmid cho bị mất. Gen tồn tại trên replicon mới.")],
refs=PM(19506057, 14645850)),

S(85, "Core strategies to limit AMR", "Chiến lược cốt lõi hạn chế kháng thuốc", "v3",
"<p>The figure shows <b>One Health</b>: human, animal and environmental health are linked, so sectors and levels of society have to communicate, coordinate, collaborate and build capacity together. The label Indusvity is a misprint of inclusivity.</p>"
"<p>The slide then presents five strategies. Stewardship improves how antibiotics are chosen and used. Surveillance, using the molecular methods of this lecture, shows which clones and genes are spreading. New drugs replace lost options. Infection prevention, including hygiene and vaccination, reduces the need for antibiotics. Education changes behaviour.</p>"
"<p>These match the direction of the WHO global action plan on antimicrobial resistance, whose current edition covers 2026 to 2036.</p>",
"<p>Hình minh họa <b>Một Sức khỏe</b> (One Health): sức khỏe con người, động vật và môi trường gắn liền nhau, nên các ngành và các cấp xã hội phải trao đổi, phối hợp, hợp tác và cùng nâng cao năng lực. Nhãn Indusvity là lỗi in của inclusivity (tính bao trùm).</p>"
"<p>Tiếp theo, slide nêu năm chiến lược. Quản lý sử dụng kháng sinh cải thiện cách chọn và dùng thuốc. Giám sát, bằng các phương pháp phân tử trong bài, cho biết dòng và gen nào đang lan. Thuốc mới bù lại lựa chọn đã mất. Phòng ngừa nhiễm khuẩn, gồm vệ sinh và tiêm chủng, giảm nhu cầu dùng kháng sinh. Giáo dục thay đổi hành vi.</p>"
"<p>Các hướng này phù hợp với kế hoạch hành động toàn cầu về kháng thuốc của WHO, bản hiện hành cho giai đoạn 2026 đến 2036.</p>",
why=("No single measure works alone, because resistance moves between hosts and environments.",
     "Không biện pháp nào đủ một mình, vì tính kháng di chuyển giữa các vật chủ và môi trường."),
ex=[X("A hospital finds a rise in carbapenemase-producing <em>Klebsiella</em>. Give one action for each of surveillance, infection prevention and stewardship.",
      "Một bệnh viện thấy <em>Klebsiella</em> sinh carbapenemase tăng. Nêu một hành động cho mỗi mảng giám sát, phòng ngừa nhiễm khuẩn và quản lý kháng sinh.",
      "For surveillance, the hospital can sequence the isolates to see whether one clone or one plasmid is spreading. For infection prevention, it can screen and isolate carriers and reinforce hand hygiene. For stewardship, it can review carbapenem prescribing and de-escalate when susceptibility results allow.",
      "Về giám sát, bệnh viện có thể giải trình tự các chủng để biết một dòng hay một plasmid đang lan. Về phòng ngừa nhiễm khuẩn, bệnh viện có thể sàng lọc, cách ly người mang và tăng cường vệ sinh tay. Về quản lý kháng sinh, bệnh viện có thể rà soát chỉ định carbapenem và xuống thang khi kết quả kháng sinh đồ cho phép.")],
refs=["https://www.who.int/news-room/fact-sheets/detail/antimicrobial-resistance",
      "https://www.who.int/publications/i/item/9789241509763"]),

S(86, "Next-generation approaches against AMR", "Hướng tiếp cận thế hệ mới chống kháng thuốc", "v2",
"<p>The slide presents four directions, and most of them are still under development or evaluation.</p>"
"<ul><li><b>Phage therapy</b>: this approach uses viruses that lyse specific bacteria. The figure lists single phages, cocktails, engineered phages, phage enzymes and phage plus antibiotic. There are case reports of personalised cocktails for otherwise untreatable infections.</li>"
"<li><b>CRISPR-based antimicrobials</b>: Cas nucleases, for example delivered by phage, can be programmed to kill cells carrying a target gene or to destroy a resistance plasmid. Delivery is the main hurdle.</li>"
"<li><b>AI in discovery</b>: a deep learning screen identified halicin, active in laboratory and mouse experiments. It is not an approved drug.</li>"
"<li><b>Alternatives</b>: this group includes antibodies, probiotics, vaccines, peptides and immune modulators.</li></ul>",
"<p>Slide nêu bốn hướng tiếp cận, và phần lớn trong số đó còn đang được phát triển hoặc đánh giá.</p>"
"<ul><li><b>Liệu pháp phage</b>: hướng này dùng virus ly giải vi khuẩn đặc hiệu. Hình liệt kê phage đơn, hỗn hợp phage, phage cải biến, enzyme của phage và phage phối hợp kháng sinh. Đã có báo cáo ca bệnh dùng hỗn hợp cá thể hóa cho nhiễm trùng không còn thuốc chữa.</li>"
"<li><b>Kháng khuẩn dựa trên CRISPR</b>: nuclease Cas, chẳng hạn được phage đưa vào, có thể lập trình để giết tế bào mang gen đích hoặc phá plasmid kháng thuốc. Rào cản chính là khâu đưa vào tế bào.</li>"
"<li><b>AI trong tìm thuốc</b>: sàng lọc bằng học sâu đã tìm ra halicin, có hoạt tính trong thí nghiệm và trên chuột. Đây chưa phải thuốc được phê duyệt.</li>"
"<li><b>Giải pháp thay thế</b>: nhóm này gồm kháng thể, probiotic, vaccine, peptide và thuốc điều hòa miễn dịch.</li></ul>",
refs=PM(28807909, 25282355, 32084340, 26795692)),

S(87, "End of the lecture", "Kết thúc bài giảng", "v1",
"<p>This is the closing slide, and you can use it for a short self-check. Can you name the two routes of acquired resistance, the three pathways of horizontal transfer and the four beta-lactamase classes, and can you explain how VRSA arose?</p>",
"<p>Đây là slide kết thúc, và bạn có thể dùng nó để tự kiểm tra nhanh. Bạn có nêu được hai con đường kháng mắc phải, ba con đường truyền gen ngang, bốn lớp beta-lactamase, và giải thích VRSA hình thành thế nào không?</p>"),
]
