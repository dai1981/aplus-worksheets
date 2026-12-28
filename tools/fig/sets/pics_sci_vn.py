# -*- coding: utf-8 -*-
"""Vietnam (Chương trình GDPT 2018: Tự nhiên và Xã hội, Khoa học, Khoa học tự nhiên, Vật lí, Hoá học, Sinh học): drawings that other countries use too, with the words of
Vietnamese textbooks, own drawings (from the mountains to the islands, the two monsoons, a VAC garden, a revolving lantern, a đàn bầu, a shoulder pole, a limestone cave,
a saola, a clay pot with fish sauce, a dyke) and Vietnamese curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de pics_sci_ph pics_sci_fr pics_sci_id".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ trong không khí", "solar eclipse": "nhật thực", "lunar eclipse": "nguyệt thực", "right side": "bên phải", "left side": "bên trái"}
T = """vn-cothe = body | Cơ thể em
 head = đầu ~ nơi có mắt, tai, mũi và miệng
 neck = cổ ~ nối đầu với mình
 arm = cánh tay ~ từ vai đến cổ tay
 shoulder = vai ~ giúp cánh tay quay được
 chest = ngực ~ phồng lên khi em hít vào
 tummy = bụng ~ kêu ùng ục khi em đói
 elbow = khuỷu tay ~ chỗ cánh tay gập lại
 hand = bàn tay ~ cầm, nắm và sờ
 leg = chân ~ đỡ cơ thể và bước đi
 knee = đầu gối ~ chỗ chân gập lại
 foot = bàn chân ~ đặt trên mặt đất
vn-cay = plant | Các bộ phận của cây
 root = rễ ~ hút nước và giữ cây đứng vững
 stem = thân ~ nâng lá và đưa nước lên cao
 leaf = lá ~ dùng ánh sáng để tạo chất dinh dưỡng
 flower = hoa ~ sau này kết quả và cho hạt
vn-ca = fish | Cơ thể con cá
 tail = vây đuôi ~ đẩy cá tiến lên
 dor = vây lưng ~ giữ cho cá không bị nghiêng
 bod = vảy ~ bảo vệ cơ thể
 gill = mang ~ lấy oxygen hoà tan trong nước
 eye = mắt ~ nhìn, không có mi mắt
 mo = miệng ~ đớp thức ăn và nước
vn-chim = bird | Cơ thể con chim
 tail = đuôi ~ đổi hướng và giảm tốc khi bay
 leg = chân và móng ~ bám vào cành cây
 bod = lông vũ ~ giữ ấm cơ thể
 wing = cánh ~ nâng chim khi bay
 head = đầu ~ nơi có mắt và não
 beak = mỏ ~ mổ thức ăn, không có răng
vn-contrung = insect | Cơ thể côn trùng
 ant = râu ~ ngửi và dò đường
 leg = sáu chân ~ luôn có ba đôi
 abd = bụng ~ phần sau cùng
 tho = ngực ~ nơi chân và cánh gắn vào
 head = đầu ~ nơi có mắt và miệng
 wing = cánh ~ dùng để bay
vn-hoa = flower | Bông hoa cắt dọc
 sepal = lá đài ~ bao bọc hoa khi còn là nụ
 petal = cánh hoa ~ thu hút côn trùng
 fil = chỉ nhị ~ nâng bao phấn
 anther = bao phấn ~ tạo ra hạt phấn
 ovary = bầu nhuỵ ~ phát triển thành quả
 ovule = noãn ~ thành hạt sau khi thụ tinh
 style = vòi nhuỵ ~ nối đầu nhuỵ với bầu nhuỵ
 stigma = đầu nhuỵ ~ nơi hạt phấn bám vào
vn-hat = seed | Bên trong hạt đậu
 coat = vỏ hạt ~ bảo vệ bên trong
 food = lá mầm ~ chứa chất dự trữ cho cây non
 shoot = chồi mầm ~ mọc lên phía ánh sáng
 root = rễ mầm ~ chui ra khỏi hạt trước tiên
vn-tbdv = animalcell | Tế bào động vật
 cyto = tế bào chất ~ nơi diễn ra phần lớn hoạt động sống
 mem = màng tế bào ~ kiểm soát các chất ra vào
 nuc = nhân ~ chứa DNA, điều khiển tế bào
 mit = ti thể ~ hô hấp tế bào, tạo ATP
 rib = ribosome ~ nơi tổng hợp protein
vn-tbtv = plantcell | Tế bào thực vật
 wall = thành tế bào ~ bằng cellulose, giữ hình dạng tế bào
 cyto = tế bào chất ~ nơi diễn ra phần lớn hoạt động sống
 mem = màng tế bào ~ kiểm soát các chất ra vào
 vac = không bào ~ chứa nước và các chất hoà tan
 nuc = nhân ~ chứa DNA, điều khiển tế bào
 mit = ti thể ~ hô hấp tế bào, tạo ATP
 chl = lục lạp ~ nơi quang hợp
 rib = ribosome ~ nơi tổng hợp protein
vn-vikhuan = bacteria | Tế bào vi khuẩn
 flag = roi ~ giúp vi khuẩn di chuyển
 wall = thành tế bào ~ giữ hình dạng, bằng peptidoglycan
 mem = màng tế bào ~ kiểm soát các chất ra vào
 dna = DNA vòng ~ nằm ở vùng nhân, không có màng bao
 plas = plasmid ~ DNA nhỏ, dùng trong công nghệ gene
 rib = ribosome ~ nơi tổng hợp protein
vn-tim = heart | Tim cắt dọc
 vc = tĩnh mạch chủ ~ đưa máu nghèo oxygen về tim
 ao = động mạch chủ ~ đưa máu giàu oxygen đi khắp cơ thể
 pa = động mạch phổi ~ đưa máu nghèo oxygen lên phổi
 ra = tâm nhĩ phải ~ nhận máu từ cơ thể
 la = tâm nhĩ trái ~ nhận máu từ phổi
 rv = tâm thất phải ~ bơm máu lên phổi
 lv = tâm thất trái ~ bơm máu đi khắp cơ thể, thành dày nhất
vn-tieuhoa = digest | Đường đi của thức ăn
 mouth = miệng ~ nhai và trộn thức ăn với nước bọt
 oes = thực quản ~ đẩy thức ăn xuống dạ dày
 liver = gan ~ tiết dịch mật giúp tiêu hoá chất béo
 stom = dạ dày ~ co bóp, trộn thức ăn với dịch vị
 large = ruột già ~ hấp thụ lại nước
 small = ruột non ~ nơi hấp thụ phần lớn chất dinh dưỡng
 rect = trực tràng ~ chứa phân trước khi thải ra
vn-phoi = lungs | Hệ hô hấp
 nose = mũi ~ lọc bụi, làm ấm và làm ẩm không khí
 dia = cơ hoành ~ hạ xuống khi ta hít vào
 lung = phổi ~ nở ra khi lồng ngực rộng ra
 trach = khí quản ~ ống dẫn khí có các vòng sụn
 bron = phế quản ~ nhánh dẫn vào từng lá phổi
 alv = phế nang ~ nơi trao đổi oxygen và carbon dioxide
vn-mat = eye | Mắt nhìn từ bên cạnh
 vit = dịch thuỷ tinh ~ giữ hình dạng cầu mắt
 ret = màng lưới ~ nơi ảnh hiện lên, có tế bào cảm nhận ánh sáng
 nerve = dây thần kinh thị giác ~ đưa tín hiệu về não
 cor = giác mạc ~ lớp trong suốt phía trước
 iris = mống mắt ~ chỉnh độ rộng của đồng tử
 pup = đồng tử ~ lỗ cho ánh sáng đi vào
 lens = thể thuỷ tinh ~ phồng lên hay dẹt lại để ảnh rõ nét
vn-tai = ear | Bên trong tai
 outer = vành tai ~ hứng sóng âm
 canal = ống tai ~ dẫn âm vào trong
 drum = màng nhĩ ~ rung khi có âm truyền tới
 bones = chuỗi xương tai ~ khuếch đại rung động
 coch = ốc tai ~ biến rung động thành tín hiệu thần kinh
 nerve = dây thần kinh thính giác ~ đưa tín hiệu về não
vn-rang = tooth | Chiếc răng cắt dọc
 en = men răng ~ lớp ngoài, cứng nhất
 den = ngà răng ~ lớp dày dưới men răng
 pulp = tuỷ răng ~ có dây thần kinh và mạch máu
 gum = lợi ~ ôm và bảo vệ chân răng
vn-xuong = skeleton | Bộ xương người
 skull = xương sọ ~ bảo vệ não
 spine = cột sống ~ giữ người thẳng, bảo vệ tuỷ sống
 ribs = xương sườn ~ bảo vệ tim và phổi
 arm = xương tay ~ giúp ta nâng và ném
 pel = xương chậu ~ nối thân với chân
 fem = xương đùi ~ xương dài nhất cơ thể
 shin = xương cẳng chân ~ nằm giữa gối và cổ chân
vn-noron = neuron | Tế bào thần kinh (neuron)
 den = sợi nhánh ~ nhận tín hiệu từ tế bào khác
 ax = sợi trục ~ dẫn tín hiệu đi xa thân tế bào
 my = bao myelin ~ giúp tín hiệu truyền nhanh hơn
 body = thân neuron ~ chứa nhân
 end = tận cùng sợi trục ~ chuyển tín hiệu qua synapse
vn-la = leaf | Lát cắt ngang lá
 cut = lớp cutin ~ lớp sáp giảm mất nước
 up = biểu bì trên ~ lớp bảo vệ trong suốt
 pal = mô giậu ~ nhiều lục lạp nhất
 sp = mô xốp ~ có khoảng trống cho khí đi qua
 vein = gân lá ~ gồm mạch gỗ và mạch rây
 gu = tế bào hạt đậu ~ đóng mở khí khổng
 st = khí khổng ~ nơi CO₂ đi vào và hơi nước thoát ra
vn-traidat = earth | Các lớp của Trái Đất
 crust = vỏ ~ lớp ngoài mỏng, nơi ta sống
 man = lớp manti ~ lớp dày nhất
 out = nhân ngoài ~ kim loại lỏng, tạo từ trường Trái Đất
 in = nhân trong ~ rắn vì áp suất rất lớn
vn-nuoc = water | Vòng tuần hoàn của nước
 sea = biển ~ chứa phần lớn nước trên Trái Đất
 gw = nước ngầm ~ nguồn của giếng và mạch nước
 run = dòng chảy ~ đưa nước theo sông về biển
 eva = bay hơi ~ nước lỏng thành hơi nhờ nhiệt Mặt Trời
 con = ngưng tụ ~ hơi nước thành những giọt nhỏ trong mây
 pre = mưa ~ giọt nước nặng rơi xuống
vn-carbon = carbon | Vòng tuần hoàn carbon
 tree = quang hợp ~ lấy CO₂ từ không khí
 cow = hô hấp ~ trả CO₂ về không khí
 fac = đốt nhiên liệu ~ thải carbon đã tích trữ hàng triệu năm
 sea = biển ~ hấp thụ một phần CO₂
 dec = sinh vật phân giải ~ phân huỷ xác sinh vật
 coal = nhiên liệu hoá thạch ~ carbon nằm sâu dưới đất
vn-kihieu = symbols | Kí hiệu trong sơ đồ mạch điện
 cell = pin ~ nguồn điện một viên
 batt = bộ pin ~ nhiều pin mắc nối tiếp
 lamp = bóng đèn ~ biến điện năng thành quang năng
 so = công tắc mở ~ làm mạch hở
 motor = động cơ ~ biến điện năng thành chuyển động
 buz = chuông điện ~ biến điện năng thành âm thanh
vn-kihieu2 = symbols2 | Kí hiệu linh kiện và dụng cụ đo
 res = điện trở ~ cản trở dòng điện
 am = ampe kế ~ đo cường độ dòng điện, mắc nối tiếp
 vm = vôn kế ~ đo hiệu điện thế, mắc song song
 vr = biến trở ~ điện trở thay đổi được
 ldr = quang điện trở ~ điện trở giảm khi có ánh sáng
 di = diode ~ chỉ cho dòng điện đi một chiều
vn-nguyentu = atom | Bên trong nguyên tử
 shell = khoảng trống ~ chiếm hầu hết nguyên tử
 nuc = hạt nhân ~ rất nhỏ, chứa hầu hết khối lượng
 pro = proton ~ mang điện tích dương
 neu = neutron ~ không mang điện
 ele = electron ~ mang điện tích âm, ở vỏ nguyên tử
vn-song = wave | Sóng ngang
 cr = đỉnh sóng ~ điểm cao nhất
 tr = hõm sóng ~ điểm thấp nhất
 am = biên độ ~ độ lệch lớn nhất khỏi vị trí cân bằng
 wl = bước sóng ~ khoảng cách giữa hai đỉnh liền nhau
vn-dat = ca-soil | Các lớp đất
 lit = lớp lá rụng ~ lá, cành đang mục
 top = lớp đất mặt ~ sẫm màu, nhiều mùn
 worm = giun đất ~ làm đất tơi xốp
 sub = lớp đất dưới ~ nơi chất khoáng tích lại
 par = đá đang vỡ vụn ~ đang dần thành đất
 bed = đá gốc ~ đá cứng bên dưới
vn-xedap = ca-bike | Các máy đơn giản trên xe đạp
 whe = bánh xe ~ lăn nên giảm ma sát
 bra = tay phanh ~ đòn bẩy làm tăng lực của ngón tay
 sea = ốc yên xe ~ mặt phẳng nghiêng quấn quanh trục
 cha = xích ~ truyền lực từ đĩa ra líp
 rea = líp ~ quay theo xích
 fro = đĩa ~ quay theo bàn đạp
vn-nhamaynuoc = ca-treat | Từ sông đến vòi nước
 int = lưới chắn ~ giữ rác và cành cây
 coa = keo tụ ~ phèn làm cặn nhỏ dính lại
 set = bể lắng ~ cặn chìm xuống đáy
 fil = bể lọc ~ cát, sỏi giữ cặn còn lại
 dis = khử trùng ~ chlorine diệt vi khuẩn
 tap = nước sạch ~ dẫn đến từng nhà
vn-kich = ca-lift | Kích thuỷ lực ở tiệm sửa xe
 fl = chất lỏng ~ truyền áp suất theo mọi hướng
 sp = pit-tông nhỏ ~ bị ép bằng lực nhỏ
 fo = lực nhỏ ~ do người thợ tác dụng
 bp = pit-tông lớn ~ nhận lực lớn hơn nhiều
 car = ô tô ~ vật được nâng lên
vn-nhakinh = ca-green | Hiệu ứng nhà kính
 gas = khí nhà kính ~ hấp thụ một phần nhiệt từ Trái Đất
 land = mặt đất ~ nóng lên rồi toả nhiệt
 ice = băng tuyết ~ phản xạ nhiều ánh sáng
 sun = ánh sáng Mặt Trời ~ xuyên qua khí quyển
 ir = bức xạ hồng ngoại ~ nhiệt do mặt đất toả ra
 back = nhiệt quay lại ~ giữ Trái Đất ấm
 out = nhiệt thoát đi ~ ra ngoài vũ trụ
vn-nguyenphan = ca-mitosis | Bốn kì của nguyên phân
 pro = kì đầu ~ nhiễm sắc thể co xoắn và hiện rõ
 met = kì giữa ~ nhiễm sắc thể xếp thành một hàng
 ana = kì sau ~ các chromatid tách về hai cực
 tel = kì cuối ~ hai nhân mới hình thành
vn-kinhhienvi = ca-scope | Kính hiển vi quang học
 arm = thân kính ~ chỗ cầm khi di chuyển kính
 eye = thị kính ~ nơi đặt mắt quan sát
 obj = vật kính ~ gần mẫu vật nhất
 foc = ốc chỉnh ~ làm cho ảnh rõ nét
 sta = bàn kính ~ nơi đặt tiêu bản
 lig = nguồn sáng ~ chiếu sáng tiêu bản từ dưới lên
vn-nephron = ca-nephron | Một nephron của thận
 glo = cầu thận ~ nơi lọc máu
 bow = nang Bowman ~ hứng nước tiểu đầu
 pct = ống lượn gần ~ tái hấp thụ glucose và phần lớn nước
 loh = quai Henle ~ tái hấp thụ nước và muối
 dct = ống lượn xa ~ điều chỉnh muối và pH
 col = ống góp ~ đưa nước tiểu vào bể thận
vn-pin = ca-galv | Pin Galvani kẽm – đồng
 zns = dung dịch ZnSO₄ ~ nhận ion Zn²⁺ mới
 cus = dung dịch CuSO₄ ~ ion Cu²⁺ giảm dần
 an = anode kẽm (−) ~ nơi xảy ra oxi hoá
 cat = cathode đồng (+) ~ nơi xảy ra khử
 sb = cầu muối ~ giữ hai dung dịch trung hoà điện
 wir = dây dẫn ~ electron đi từ kẽm sang đồng
vn-baoquan = ca-energy | Ti thể và lục lạp
 mout = màng ngoài ~ bao bọc ti thể
 min = mào ~ nếp gấp của màng trong, nơi có chuỗi truyền electron
 mat = chất nền ti thể ~ nơi diễn ra chu trình Krebs
 cout = màng lục lạp ~ màng kép
 str = chất nền lục lạp (stroma) ~ nơi diễn ra pha tối
 gra = grana ~ chồng thylakoid, nơi diễn ra pha sáng
vn-rutherford = nz-foil | Thí nghiệm Rutherford
 src = nguồn hạt α ~ phát ra hạt mang điện dương
 foil = lá vàng ~ rất mỏng
 st = đường đi thẳng ~ cho thấy nguyên tử phần lớn rỗng
 small = đường hơi lệch ~ hạt đi gần hạt nhân
 back = đường bật lại ~ cho thấy hạt nhân nhỏ, mang điện dương
 scr = màn huỳnh quang ~ cho biết nơi hạt đến
vn-thuydien = nz-hydro | Nhà máy thuỷ điện
 lake = hồ chứa ~ nước ở cao có thế năng
 dam = đập ~ chắn nước, càng xuống dưới càng dày
 pen = ống dẫn ~ nước chảy xuống rất nhanh
 tur = tua-bin ~ nước làm quay
 gen = máy phát điện ~ biến chuyển động thành điện
 riv = sông ~ nhận nước đã qua tua-bin
vn-nhatthuc = in-eclipse | Nhật thực và nguyệt thực
 sun = Mặt Trời ~ nguồn sáng
 m1 = Mặt Trăng (không trăng) ~ che khuất Mặt Trời
 um = bóng Mặt Trăng ~ rơi trên Trái Đất
 e = Trái Đất ~ chắn ánh sáng khi có nguyệt thực
 m2 = Mặt Trăng (rằm) ~ nằm trong bóng Trái Đất
vn-hoplo = in-pinhole | Hộp tối có lỗ nhỏ
 can = nến ~ nguồn sáng
 ray = tia sáng ~ đi thẳng và bắt chéo ở lỗ
 box = hộp kín ~ giữ bên trong tối
 hole = lỗ nhỏ ~ lối duy nhất cho ánh sáng
 img = ảnh ~ lộn ngược trên giấy mờ
vn-namchamdien = in-emag | Đinh sắt thành nam châm điện
 nail = đinh sắt ~ lõi làm từ trường mạnh lên
 coil = cuộn dây ~ có từ trường khi dòng điện chạy qua
 clip = kẹp giấy ~ bị nam châm điện hút
 bat = pin ~ nguồn điện
 sw = công tắc ~ bật, tắt nam châm
vn-thancay = in-dicot | Lát cắt ngang thân cây non hai lá mầm
 epi = biểu bì ~ lớp bảo vệ ngoài cùng
 cor = vỏ ~ mô nằm giữa biểu bì và bó mạch
 pith = tuỷ ~ phần giữa thân
 phl = mạch rây ~ vận chuyển chất hữu cơ từ lá
 cam = tầng sinh mạch ~ phân chia làm thân to ra
 xyl = mạch gỗ ~ vận chuyển nước và khoáng từ rễ
vn-khangthe = in-antib | Kháng thể bắt kháng nguyên
 hvy = chuỗi nặng ~ hai chuỗi dài ở giữa
 lgt = chuỗi nhẹ ~ hai chuỗi ngắn phía ngoài
 bind = vị trí gắn kháng nguyên ~ chỉ khớp với một kháng nguyên
 ss = cầu disulfide ~ nối các chuỗi với nhau
 ag = kháng nguyên ~ phần của mầm bệnh bị nhận ra
vn-young = in-ydse | Thí nghiệm hai khe Young
 src = khe đơn ~ tạo ánh sáng kết hợp
 two = hai khe ~ thành hai nguồn sóng
 wav = vùng sóng chồng lên nhau ~ xảy ra giao thoa
 scr = màn ~ nơi thấy các vân
 br = vân sáng ~ hai sóng tăng cường nhau
 dk = vân tối ~ hai sóng triệt tiêu nhau
vn-biogas = in-biogas | Hầm biogas ở trại lợn
 mix = cửa nạp ~ nơi đổ phân và nước
 tank = bể phân giải ~ vi khuẩn phân giải khi không có oxygen
 dome = vòm chứa khí ~ khí tích lại ở đây
 gas = ống khí ~ dẫn methane đến bếp
 out = cửa ra ~ bã dùng làm phân bón
vn-lua = ph-rice | Cây lúa trên ruộng nước
 grain = bông lúa ~ mang các hạt thóc
 leaf = lá dài ~ nhận ánh sáng Mặt Trời
 stem = thân rỗng ~ đưa không khí xuống rễ ngập nước
 water = lớp nước ruộng ~ hạn chế cỏ dại
 root = rễ chùm ~ đặc điểm của cây một lá mầm
vn-dua = ph-niyog | Quả dừa bổ dọc
 husk = xơ dừa ~ nhẹ, giúp quả nổi trên nước
 shell = gáo dừa ~ cứng, bảo vệ bên trong
 meat = cùi dừa ~ nạo ra lấy nước cốt
 wat = nước dừa ~ chất dự trữ cho cây non
 emb = phôi ~ mọc thành cây qua lỗ ở gáo
vn-venbien = ph-coast | Từ rừng ngập mặn ra biển sâu
 man = rừng ngập mặn ~ rễ giữ bùn và cản sóng
 sea = thảm cỏ biển ~ nơi bò biển và rùa xanh kiếm ăn
 cor = rạn san hô ~ nơi ở của rất nhiều loài cá
 deep = biển sâu ~ ánh sáng hầu như không tới
vn-dongdat = ph-lindol | Các phần của một trận động đất
 fault = đứt gãy ~ mặt mà hai khối đá trượt
 foc = chấn tiêu ~ nơi phát sinh động đất dưới sâu
 epi = chấn tâm ~ điểm trên mặt đất ngay phía trên chấn tiêu
 wave = sóng địa chấn ~ lan ra mọi hướng
 house = ngôi nhà ở gần ~ rung mạnh nhất
vn-ngapman = sg-mangrove | Rừng ngập mặn lúc triều rút
 leaf = lá ~ một số loài thải bớt muối qua lá
 prop = rễ chống ~ đỡ cây trên bùn mềm
 breath = rễ thở ~ lấy không khí lúc triều rút
 skip = cá thòi lòi ~ bò được trên mặt bùn
 heron = con cò ~ bắt cá nhỏ và cua
 mud = bùn ~ nhiều mùn nhưng ít oxygen
vn-dambut = sg-hibiscus | Hoa dâm bụt cắt dọc
 petal = cánh hoa ~ to, đỏ, thu hút động vật thụ phấn
 sepal = lá đài ~ xanh, bảo vệ nụ
 ovary = bầu nhuỵ ~ chứa noãn
 style = vòi nhuỵ ~ dài, có ống nhị bao quanh
 anther = bao phấn ~ tạo ra hạt phấn
 stigma = đầu nhuỵ ~ năm chấm tròn ở tận cùng
vn-bong = sg-torch | Bóng của vật
 ray = ánh sáng ~ đi thẳng từ đèn pin
 scr = màn ~ nơi nhìn thấy bóng
 torch = đèn pin ~ nguồn sáng
 obj = vật cản sáng ~ không cho ánh sáng đi qua
 sh = bóng ~ vùng ánh sáng không tới
vn-mach = sg-circuit | Mạch điện đơn giản
 wire = dây dẫn ~ đường đi của dòng điện
 bulb = bóng đèn ~ sáng khi mạch kín
 sw = công tắc ~ đóng và mở mạch
 bat = pin ~ nguồn điện
vn-lucke = sg-spring | Lực kế lò xo
 spr = lò xo ~ dãn ra khi bị kéo
 ptr = kim chỉ ~ cho biết độ lớn của lực
 sca = thang đo ~ chia theo niutơn
 hook = móc ~ chỗ treo vật
 load = vật nặng ~ vật cần đo trọng lượng
vn-chungcat = sg-distil | Chưng cất nước muối
 flask = bình cầu ~ nơi đun sôi hỗn hợp
 ther = nhiệt kế ~ theo dõi nhiệt độ của hơi
 cond = ống sinh hàn ~ làm lạnh để hơi ngưng tụ
 rec = bình hứng ~ nhận nước cất
 heat = đèn đốt ~ cung cấp nhiệt
vn-sackymuc = sg-chroma | Tách màu mực bằng giấy
 paper = giấy lọc ~ nơi các màu chạy lên
 solv = dung môi ~ thấm lên, kéo theo màu
 start = vạch xuất phát ~ kẻ bằng bút chì
 front = mức dung môi ~ chỗ cao nhất dung môi tới
 one = mực một chất ~ chỉ có một vết
 mix = mực hỗn hợp ~ tách thành nhiều vết
vn-tucung = sg-female | Cơ quan sinh dục nữ nhìn từ phía trước
 duct = ống dẫn trứng ~ nơi thường xảy ra thụ tinh
 ov = buồng trứng ~ tạo trứng và hormone
 ut = tử cung ~ nơi thai phát triển
 cer = cổ tử cung ~ phần hẹp phía dưới tử cung
 vag = âm đạo ~ đường ra của em bé khi sinh
vn-maomach = sg-vessel | Máu đi qua các tế bào
 art = động mạch ~ đưa máu từ tim đi
 cap = mao mạch ~ thành chỉ dày một lớp tế bào
 vein = tĩnh mạch ~ đưa máu về tim
 cell = tế bào cơ thể ~ cần oxygen và glucose
 dif = khuếch tán ~ trao đổi chất giữa máu và tế bào
vn-thaukinh = sg-lens | Ảnh thật qua thấu kính hội tụ
 ax = trục chính ~ đi qua quang tâm
 obj = vật ~ đặt ngoài tiêu cự
 lens = thấu kính hội tụ ~ rìa mỏng, giữa dày
 ray = tia song song ~ ló ra đi qua tiêu điểm
 f = tiêu điểm ~ nơi các tia song song gặp nhau
 img = ảnh thật ~ ngược chiều, hứng được trên màn
vn-longruot = sg-villus | Một lông ruột của ruột non
 epi = lớp biểu mô mỏng ~ chỉ dày một lớp tế bào
 mic = vi nhung mao ~ làm tăng diện tích hấp thụ
 cap = mao mạch máu ~ nhận glucose và amino acid
 lac = mạch bạch huyết ~ nhận sản phẩm từ chất béo
vn-dongco = sg-motor | Động cơ điện một chiều
 n = cực bắc (N) ~ đường sức từ đi ra
 s = cực nam (S) ~ đường sức từ đi vào
 coil = khung dây ~ quay nhờ lực từ
 com = cổ góp ~ đổi chiều dòng điện sau mỗi nửa vòng
 br = chổi than ~ nối cổ góp đang quay với mạch
 bat = pin ~ nguồn điện một chiều
vn-bienap = sg-trans | Máy biến áp hạ áp
 core = lõi sắt ~ dẫn từ thông
 pri = cuộn sơ cấp ~ nhiều vòng dây hơn
 sec = cuộn thứ cấp ~ ít vòng dây hơn
 in = điện vào ~ lấy từ ổ 220 V
 load = điện thoại ~ dùng điện áp thấp
vn-madien = sg-cellz | Mạ đồng cho chiếc thìa
 sol = dung dịch CuSO₄ ~ chứa ion Cu²⁺
 an = anode đồng (+) ~ tan dần
 cat = thìa, cathode (−) ~ được phủ đồng
 bat = nguồn điện ~ làm phản ứng xảy ra
 ion = ion Cu²⁺ ~ đi về cathode
vn-locdau = sg-frac | Tháp chưng cất dầu mỏ
 gas = khí (LPG) ~ mạch carbon ngắn nhất, ra ở đỉnh tháp
 pet = xăng ~ nhiên liệu cho xe máy
 ker = dầu hoả ~ nhiên liệu cho máy bay
 die = dầu diesel ~ nhiên liệu cho xe tải, tàu thuyền
 lub = dầu nhờn ~ bôi trơn máy móc
 bit = nhựa đường ~ mạch dài nhất, ở đáy tháp
 cru = dầu thô ~ được nung nóng rồi đưa vào phía dưới
vn-than = sg-urin | Hệ bài tiết nước tiểu
 ven = tĩnh mạch thận ~ đưa máu đã lọc đi
 art = động mạch thận ~ đưa máu đến thận
 kid = thận ~ lọc máu
 ure = ống dẫn nước tiểu ~ dẫn nước tiểu xuống bóng đái
 bla = bóng đái ~ chứa nước tiểu
 uret = ống đái ~ thải nước tiểu ra ngoài
vn-thainhi = sg-plac | Em bé trong bụng mẹ
 ute = thành tử cung ~ có cơ, dãn ra được
 sac = túi ối ~ bao quanh thai
 flu = nước ối ~ che chở khi có va chạm
 pla = nhau thai ~ nơi trao đổi chất giữa mẹ và con
 cord = dây rốn ~ nối thai với nhau thai
 bab = thai nhi ~ lớn lên khoảng chín tháng
vn-diengio = ie-turbine | Tua-bin gió
 blade = cánh quạt ~ quay nhờ gió
 hub = trục cánh ~ nơi ba cánh gắn vào
 gear = hộp số ~ làm trục quay nhanh hơn
 shaft = trục quay ~ truyền chuyển động đến máy phát
 gen = máy phát điện ~ biến chuyển động thành điện
 tow = cột tháp ~ đưa cánh lên chỗ gió mạnh
 cab = dây cáp ~ dẫn điện đến lưới điện
vn-phago = id-fag | Phage bám trên vi khuẩn
 kap = vỏ capsid ~ lớp protein bảo vệ vật chất di truyền
 dna = nucleic acid ~ vật chất di truyền, DNA hoặc RNA
 leh = cổ ~ nối đầu với đuôi
 eko = bao đuôi ~ co lại để đẩy nucleic acid vào
 ser = sợi đuôi ~ nhận ra và bám vào vi khuẩn
 bak = tế bào chủ ~ vi khuẩn mà virus dùng để nhân lên
vn-nao = id-otak | Các phần chính của não
 bat = thân não ~ điều khiển nhịp tim và nhịp thở
 bes = đại não ~ suy nghĩ, trí nhớ, vận động có ý thức
 kec = tiểu não ~ giữ thăng bằng, phối hợp động tác
 sum = tuỷ sống ~ đường dẫn tín hiệu và trung khu phản xạ
vn-bep = id-dapur | Ba cách truyền nhiệt trong bếp
 api = ngọn lửa ~ nguồn nhiệt
 pan = thành nồi ~ nhiệt đi qua nhờ dẫn nhiệt
 air = nước chuyển động vòng ~ mang nhiệt đi nhờ đối lưu
 gag = quai nhựa ~ dẫn nhiệt kém nên không bỏng tay
 rad = bàn tay ~ nhận nhiệt nhờ bức xạ
"""
PIC = {}
for ln in T.strip("\n").split("\n"):
    if not ln.startswith(" "):
        a, t = ln.split(" | "); new, old = a.split(" = "); o = BASE[old]; w = {}; bg = o[1]
        for x, y in BG.items(): bg = bg.replace(">" + x + "<", ">" + y + "<")
        PIC[new] = [t, bg.replace("x='34'", "x='50'").replace("x='326'", "x='306'") if old == "heart" else bg, None, o[2], w]
    else:
        k, v = ln.strip().split(" = ", 1); n, d = v.split(" ~ "); w[k] = (n, d)
for n, p in PIC.items():
    miss = [a[0] for a in p[3] if a[1] and a[0] not in p[4]] + [k for k in p[4] if k not in [a[0] for a in p[3]]]
    if miss: raise SystemExit("%s: %s" % (n, miss))
    PIC[n] = (p[0], p[1], [((a[0],) + p[4][a[0]] + tuple(a[3:])) if a[0] in p[4] else a for a in p[3]])
SKY, SEA, GRS, BR, SAND, SKIN = "#eaf4fb", "#7fb8e6", "#8fbf6a", "#8b6a45", "#f0dca8", "#e3b48a"
# ---- from the Trường Sơn mountains to the islands
PIC["vn-diahinh"] = ("Từ núi ra đảo", R(0, 0, 360, 240, SKY, 0) + R(0, 184, 360, 56, SEA, 0), [
 ("nui", "núi", "cao, có đỉnh nhọn và sườn dốc", P("M0,196V88L26,56L52,92L74,64L118,140V196Z", "#7f9a78") + P("M26,56l-10,16l8,-3l6,8l6,-6ZM74,64l-9,14l8,-2l5,7l6,-6Z", "#fff", 1.4), 52, 42),
 ("cao", "cao nguyên", "cao nhưng bề mặt khá bằng phẳng", P("M104,196V126Q132,118 166,124L178,196Z", "#b88a5a") + "".join(P("M%d,122v-10m-5,4q5,-10 10,0" % x, "none", 2.4, "#3f7d46") for x in (120, 136, 152)), 146, 94),
 ("doi", "đồi", "thấp hơn núi, đỉnh tròn", P("M172,196Q196,140 224,196Z", "#a4c47c"), 200, 138),
 ("bang", "đồng bằng", "thấp và phẳng, trồng nhiều lúa", P("M216,240V190Q244,184 276,190L286,240Z", "#c9dc83") + "".join(P("M%d,200h16M%d,212h16" % (x, x + 5), "none", 2, "#5d9a4a") for x in (222, 246)), 246, 168),
 ("song", "sông", "nước chảy từ núi ra biển", P("M112,150Q150,176 176,200Q214,220 288,214V226Q206,232 166,210Q140,184 106,158Z", "#5aa0d6", 2), 150, 226),
 ("bien", "biển", "rộng mênh mông, nước mặn", P("M284,190H360V240H290Z", "#6aa9dc", 0) + P("M296,228q6,-4 12,0t12,0t12,0", "none", 2, "#fff"), 322, 226),
 ("dao", "đảo", "đất nổi, bốn phía là nước", P("M304,198Q322,172 346,198Q326,204 304,198Z", "#7fae5a") + P("M324,182v-14m0,0q-8,-4 -12,2m12,-2q8,-4 12,2", "none", 2.4, "#5c7a3a"), 326, 152)])
# ---- winter wind and summer wind (no map)
PIC["vn-giomua"] = ("Hai mùa gió ở nước ta", R(0, 0, 180, 240, "#dfe9f3", 0) + R(180, 0, 180, 240, "#fdf0d5", 0) + R(0, 196, 180, 44, "#b9c7a0", 0) + R(180, 196, 180, 44, "#8fbf6a", 0) + P("M180,0V240", "none", 2), [
 ("db", "gió mùa Đông Bắc", "thổi vào mùa đông, lạnh", P("M168,40Q130,48 92,74M172,72Q136,80 104,102", "none", 7, "#2f7fc0") + P("M98,62L78,84L104,86ZM110,90L90,112L116,114Z", "#2f7fc0", 1.4, "#2f7fc0"), 92, 24),
 ("ao", "áo ấm và khăn", "cần khi trời rét ở miền Bắc", E(48, 132, 12, 12, SKIN) + P("M30,196V162Q30,146 48,146Q66,146 66,162V196Z", "#c65f3a") + P("M36,146H60V154H36ZM54,154h8v20h-8Z", "#e9c46a"), 46, 112),
 ("kho", "ruộng vụ đông", "trồng rau ưa lạnh như su hào, bắp cải", "".join(E(x, 204, 11, 9, "#8fc98a") + P("M%d,204q6,-8 12,0" % (x - 6), "none", 1.6, "#4f8a4a") for x in (96, 124, 152)), 122, 228),
 ("tn", "gió mùa Tây Nam", "thổi vào mùa hè, nóng và ẩm", P("M192,166Q222,160 252,132M200,186Q236,180 270,154", "none", 7, "#d98a2b") + P("M244,126L268,116L262,142ZM262,148L286,138L280,164Z", "#d98a2b", 1.4, "#d98a2b"), 248, 212),
 ("may", "mây dông", "hơi ẩm bốc lên rồi ngưng tụ", P("M268,60Q262,40 282,38Q290,22 308,30Q330,24 334,44Q350,48 344,64Z", "#aab4c2"), 306, 18),
 ("mua", "mưa rào", "đem nước cho lúa, có khi gây ngập", P("M276,72l-6,16M296,72l-6,16M316,72l-6,16M336,72l-6,16M286,92l-6,16M306,92l-6,16M326,92l-6,16", "none", 4, "#2f7fc0"), 226, 84)])
# ---- a VAC farm: garden, pond, pig sty
PIC["vn-vac"] = ("Mô hình vườn – ao – chuồng (VAC)", R(0, 0, 360, 240, SKY, 0) + R(0, 128, 360, 112, "#cfe0a4", 0), [
 ("vuon", "vườn", "cho rau, quả; lá già làm thức ăn cho lợn, cá", "".join(P("M%d,150V112" % x, "none", 5, "#8b6a45") + E(x, 96, 20, 20, "#6aa35a") + "".join(E(x + a, 96 + b, 3.4, 3.4, "#f0a43a", 1) for a, b in ((-8, -4), (6, -8), (2, 8))) for x in (40, 86, 128)), 84, 58),
 ("ao", "ao", "nuôi cá; bùn ao bón cho vườn", E(108, 200, 88, 26, "#6aa9dc") + P("M80,200q14,-12 28,0q-14,12 -28,0ZM108,200l10,-7v14Z", "#e0713a", 1.8), 108, 232),
 ("chuong", "chuồng", "nuôi lợn, gà; phân đem ủ để bón vườn", P("M226,84L282,54L340,84Z", "#c65f3a") + R(236, 84, 94, 58, "#efe0c0") + R(248, 100, 70, 42, "#8b6a45") + E(284, 126, 20, 12, "#f3b6b0") + E(306, 122, 9, 9, "#f3b6b0") + E(313, 124, 3, 4, "#e08a88", 1), 284, 42),
 ("phan", "phân ủ hoai", "biến chất thải thành chất dinh dưỡng cho cây", P("M206,166Q184,150 160,140", "none", 6, "#8b5a2b") + P("M168,132L146,136L160,152Z", "#8b5a2b", 1.4, "#8b5a2b"), 228, 170),
 ("nuoc", "nước tưới", "lấy từ ao lên vườn", P("M36,178V160", "none", 6, "#2f7fc0") + P("M26,164L36,146L46,164Z", "#2f7fc0", 1.4, "#2f7fc0"), 40, 188),
 ("nguoi", "người làm vườn", "chăm sóc cả ba phần", E(248, 176, 9, 9, SKIN) + P("M232,174L248,158L264,174Z", "#e8d08a") + P("M238,222L242,188H254L258,222Z", "#5a7ab8"), 292, 198)])
# ---- a revolving lantern (đèn kéo quân)
PIC["vn-denkeoquan"] = ("Đèn kéo quân", R(0, 0, 360, 240, "#2f3a55", 0), [
 ("khung", "khung đèn", "bằng tre, dán giấy mờ", P("M118,60V206H242V60", "#fbe9b0") + P("M118,60H242M118,206H242M118,60V206M242,60V206M180,60V24M180,24l-8,-8M180,24l8,-8", "none", 5, "#b5803a"), 284, 190),
 ("nen", "ngọn nến", "làm nóng không khí", R(173, 172, 14, 30, "#fff") + E(180, 162, 6, 10, "#ffb72b", 1.6, "#e0801a"), 180, 220),
 ("khi", "không khí nóng", "nhẹ hơn nên bay lên: đối lưu", P("M160,150Q152,130 160,112M200,150Q208,130 200,112", "none", 5, "#e2572f") + P("M152,116L160,98L168,116ZM192,116L200,98L208,116Z", "#e2572f", 1.4, "#e2572f"), 66, 120),
 ("chong", "chong chóng giấy", "quay khi không khí nóng thổi qua", P("M180,80L140,68L148,88ZM180,80L220,68L212,88ZM180,80L172,64L190,64Z", "#e88a9a") + E(180, 80, 5, 5, "#333", 1), 286, 62),
 ("quan", "hình cắt giấy", "gắn với chong chóng nên quay theo", P("M134,172V146q6,-10 12,0v26ZM214,172V146q6,-10 12,0v26Z", "#4a3a5a"), 62, 172),
 ("bong", "bóng trên giấy", "chạy vòng quanh mặt đèn", HIT(180, 134, 14, 14) + P("M176,140v-10q4,-7 8,0v10Z", "#9a8a6a", 1.4), 284, 128)])
# ---- a đàn bầu, one string
PIC["vn-danbau"] = ("Đàn bầu, nhạc cụ một dây", R(0, 0, 360, 240, "#fbf6ea", 0), [
 ("than", "thân đàn", "hộp rỗng, làm âm vang to hơn", P("M40,172H326L336,196H30Z", "#b5733a") + P("M56,184H308", "none", 2, "#7f4d22"), 190, 214),
 ("day", "dây đàn", "chỉ có một dây; dao động tạo ra âm", P("M72,112L316,170", "none", 3, "#4a4a4a") + HIT(200, 143, 60, 14), 214, 118),
 ("can", "cần đàn", "uốn để căng hay chùng dây, đổi độ cao", P("M62,174Q68,110 40,46", "none", 6, "#8b5a2b"), 60, 34),
 ("bau", "vỏ quả bầu", "giúp khuếch đại âm", E(76, 100, 20, 16, "#e3b04b") + E(74, 78, 11, 9, "#e3b04b"), 132, 76),
 ("que", "que gảy", "làm cho dây dao động", P("M262,152L306,96", "none", 5, "#c98f4e"), 306, 82),
 ("nut", "điểm chạm tay", "chạm nhẹ vào nút để có âm bồi", E(236, 152, 9, 7, SKIN) + P("M240,146L270,120", "none", 9, SKIN), 262, 60)])
# ---- a shoulder pole as a lever
PIC["vn-donganh"] = ("Đòn gánh là một đòn bẩy", R(0, 0, 360, 240, SKY, 0) + R(0, 212, 360, 28, "#cfe0a4", 0), [
 ("don", "đòn gánh", "thanh tre quay quanh vai", P("M44,86Q180,66 320,90L320,96Q180,76 44,92Z", "#c99a4e"), 236, 56),
 ("vai", "vai (điểm tựa)", "đỡ cả hai bên", E(150, 86, 14, 8, "#d1495b"), 98, 60),
 ("nguoi", "người gánh", "đặt vai gần phía nặng hơn", E(150, 56, 13, 13, SKIN) + P("M126,54L150,30L174,54Z", "#e8d08a") + P("M134,150L138,94H162L166,150ZM138,150L132,212H146L150,166L156,212H170L162,150Z", "#5a7ab8"), 194, 168),
 ("nang", "thúng nặng", "treo gần vai: cánh tay đòn ngắn", P("M60,90L38,150M60,90L86,150", "none", 2.4) + P("M34,150H90L82,186H42Z", "#d9a24a") + P("M38,150Q62,128 86,150Z", "#f0dc9a"), 62, 202),
 ("nhe", "thúng nhẹ", "treo xa vai: cánh tay đòn dài", P("M308,92L290,150M308,92L328,150", "none", 2.4) + P("M286,150H332L326,178H292Z", "#d9a24a"), 304, 196)])
# ---- a limestone cave
PIC["vn-hangdong"] = ("Bên trong một hang đá vôi", R(0, 0, 360, 240, "#4a5568", 0) + P("M0,0H360V44Q300,30 262,50Q220,34 180,46Q130,30 92,50Q50,34 0,48Z", "#b9a98a") + P("M0,240V206Q90,194 180,204Q280,212 360,198V240Z", "#a59575"), [
 ("da", "đá vôi", "thành phần chính là CaCO₃", HIT(40, 22, 40, 20), 48, 24),
 ("nut", "khe nứt", "nước mưa có hoà tan CO₂ ngấm qua", P("M212,0L206,16L214,26L208,42", "none", 4, "#3a6ea5"), 262, 20),
 ("nhu", "nhũ đá", "mọc từ trần xuống", P("M106,46L118,122L130,44ZM140,42L146,82L156,42Z", "#e6d9ba"), 66, 92),
 ("mang", "măng đá", "mọc từ nền lên", P("M100,204L118,150L138,204Z", "#e6d9ba"), 62, 176),
 ("cot", "cột đá", "nhũ đá và măng đá gặp nhau", P("M226,44Q246,110 230,140Q228,170 218,208H276Q262,170 262,140Q250,104 268,48Z", "#e6d9ba"), 310, 128),
 ("ho", "sông ngầm", "chảy dưới lòng đất", E(300, 218, 46, 10, "#5aa0d6"), 178, 222)])
# ---- saola
PIC["vn-saola"] = ("Sao la, thú quý ở dãy Trường Sơn", R(0, 0, 360, 240, "#e6f2e2", 0) + R(0, 206, 360, 34, "#9fbf7a", 0), [
 ("sung", "hai sừng", "dài, gần như thẳng và song song", P("M92,66Q112,30 150,16L148,22Q118,40 102,70ZM102,70Q126,40 164,28L160,34Q130,50 112,76Z", "#5a4632"), 196, 28),
 ("mat", "đầu", "có những vệt trắng trên mặt", P("M112,70Q84,64 62,96Q48,110 56,118Q74,122 96,108L122,104Z", "#8a5a36") + P("M70,98l14,-8M80,106l14,-6", "none", 3.4, "#fff") + E(90, 86, 3.4, 3.4, "#222", 1), 48, 74),
 ("than", "thân", "lông nâu sẫm", P("M112,76Q140,92 170,94H266Q292,98 290,130Q282,156 250,156H176Q138,152 122,112Z", "#8a5a36"), 224, 122),
 ("chan", "chân", "nhỏ và khoẻ, đi trong rừng dốc", "".join(P("M%d,150L%d,206H%dL%d,150Z" % (x, x + 3, x + 13, x + 18), "#75492b") for x in (150, 176, 240, 264)), 214, 186),
 ("duoi", "đuôi", "ngắn, có ba màu", P("M288,108Q306,116 302,140L294,138Q296,120 284,116Z", "#c9a27a"), 326, 122),
 ("rung", "rừng rậm", "nơi ở; mất rừng và bẫy thú là mối đe doạ", P("M326,206V120M340,206V96", "none", 7, "#6b5138") + E(334, 84, 26, 30, "#4f8a4a"), 316, 44)])
# ---- a jar of dưa muối
PIC["vn-duamuoi"] = ("Hũ dưa cải muối", R(0, 0, 360, 240, "#fbf6ea", 0) + R(0, 214, 360, 26, "#c9a57a", 0), [
 ("hu", "hũ sạch", "rửa kĩ, để khô", P("M116,54H244V74Q266,88 266,118V196Q266,212 250,212H110Q94,212 94,196V118Q94,88 116,74Z", "#dcecf4"), 300, 196),
 ("nuoc", "nước muối", "ngăn nhiều vi khuẩn gây hỏng", P("M100,112H260V194Q260,206 248,206H112Q100,206 100,194Z", "#e9e2a0", 1.6), 300, 150),
 ("cai", "rau cải", "chứa đường cho vi khuẩn lactic", P("M118,150Q132,128 150,146Q168,126 186,146Q206,128 226,148Q238,170 222,190H134Q114,172 118,150Z", "#8fae3f") + P("M136,152v32M168,150v36M204,152v32", "none", 3, "#dfe9b0"), 178, 172),
 ("vi", "vỉ tre", "ép rau chìm, tránh nấm mốc", P("M112,124H248M120,118L240,132M120,132L240,118", "none", 5, "#c99a4e"), 56, 122),
 ("bot", "bọt khí", "do vi khuẩn sinh ra khi lên men", E(136, 104, 4, 4, "#fff", 1.6) + E(170, 100, 5, 5, "#fff", 1.6) + E(206, 104, 4, 4, "#fff", 1.6) + HIT(172, 102, 46, 9), 304, 94),
 ("nap", "nắp đậy", "hạn chế không khí vào", R(108, 38, 144, 18, "#7c9ab0", 2.4, 4), 180, 26)])
def _at(pic, **pos):
    t = PIC[pic]
    PIC[pic] = t[:2] + ([q[:4] + pos[q[0]] + tuple(q[6:]) if q[0] in pos else q for q in t[2]],) + tuple(t[3:])
_at("vn-tai", nerve=(276, 40), bones=(196, 72), canal=(118, 78))
_at("vn-mat", nerve=(270, 226))
_at("vn-noron", end=(296, 198))
_at("vn-carbon", tree=(68, 24), fac=(236, 50), dec=(196, 176), coal=(86, 212))
_at("vn-thancay", cam=(302, 34))
_at("vn-khangthe", ag=(56, 78))
_at("vn-nhatthuc", m1=(170, 34), m2=(296, 222), um=(240, 92))
_at("vn-diengio", shaft=(212, 118), gen=(258, 50), hub=(112, 50))
_at("vn-saola", duoi=(300, 164), rung=(300, 30))
_at("vn-vac", nguoi=(300, 214), phan=(196, 134))
_at("vn-donganh", vai=(84, 50), nguoi=(212, 168))
_at("vn-nhakinh", ir=(130, 158), sun=(66, 172))
_at("vn-young", wav=(210, 16))
_at("vn-kinhhienvi", lig=(80, 178))
_at("vn-duamuoi", nuoc=(306, 158), hu=(306, 200))
WEB = {
 "vn-dongruong": (["Lúa@grass; Cỏ", "Châu chấu; Chuột đồng; Ốc bươu@snail", "Ếch@frog; Vịt@duck", "Rắn@snake; Diều hâu@hawk"], "Lúa>Châuchấu Lúa>Chuộtđồng Lúa>Ốcbươu Cỏ>Châuchấu Châuchấu>Ếch Châuchấu>Vịt Ốcbươu>Vịt Ếch>Rắn Chuộtđồng>Rắn Chuộtđồng>Diềuhâu Rắn>Diềuhâu"),
 "vn-ngapmanweb": (["Lá đước@leaf; Tảo", "Cua@crab; Ốc@snail; Tôm@prawn", "Cá thòi lòi@fish; Cò@bird", "Cá sấu"], "Láđước>Cua Láđước>Tôm Tảo>Ốc Tảo>Tôm Cua>Cò Tôm>Cáthòilòi Ốc>Cáthòilòi Cáthòilòi>Cò Cò>Cásấu"),
 "vn-rungweb": (["Cây rừng@tree; Cỏ@grass", "Sâu@caterpillar; Hươu@deer; Sóc@squirrel", "Chim sâu@bird; Hổ", "Đại bàng@hawk"], "Câyrừng>Sâu Câyrừng>Sóc Cỏ>Hươu Sâu>Chimsâu Hươu>Hổ Chimsâu>Đạibàng Sóc>Đạibàng"),
 "vn-sanho": (["Tảo phù du@plankton; Rong biển@kelp", "Tôm tép nhỏ@shrimp; Cầu gai", "Cá cơm@fish; Tôm hùm@prawn", "Cá thu@fish; Cá mập@shark"], "Tảophùdu>Tômtépnhỏ Rongbiển>Cầugai Tômtépnhỏ>Cácơm Cầugai>Tômhùm Cácơm>Cáthu Tômhùm>Cámập Cáthu>Cámập"),
}
import pics_sci
C = """heating | thời gian → | nhiệt độ | Đun nóng nước đá liên tục. Đặt bóng vào lúc nước đá đang <b>tan</b>. ~ Khi đang tan, nhiệt độ giữ 0 °C: đoạn nằm ngang thứ nhất. | Đun nóng nước đá liên tục. Đặt bóng vào lúc nước đang <b>sôi</b>. ~ Khi đang sôi, nhiệt độ giữ 100 °C: đoạn nằm ngang thứ hai. | Đun nóng nước đá liên tục. Đặt bóng vào lúc tất cả đã là <b>nước lỏng</b> và đang nóng lên. ~ Giữa hai đoạn nằm ngang, tất cả là nước lỏng và nhiệt độ tăng.
cooling | thời gian → | nhiệt độ | Sáp nến lỏng đang nguội. Đặt bóng vào lúc sáp <b>đông đặc</b>. ~ Khi đông đặc nhiệt độ không đổi nên đồ thị nằm ngang. | Sáp nến lỏng đang nguội. Đặt bóng vào lúc sáp <b>đã rắn hoàn toàn</b>. ~ Sau đoạn nằm ngang, sáp rắn tiếp tục nguội.
logistic | thời gian → | số cá thể | Đặt bóng vào lúc quần thể <b>tăng nhanh nhất</b>. ~ Ở giữa đường cong dốc nhất: nhiều cá thể sinh sản và thức ăn còn đủ. | Đặt bóng vào lúc quần thể đạt <b>sức chứa</b> của môi trường. ~ Đường cong nằm ngang: số sinh gần bằng số chết.
exo | diễn biến phản ứng → | năng lượng | Đặt bóng vào <b>chất phản ứng</b>. ~ Chất phản ứng ở bên trái, lúc bắt đầu. | Đặt bóng vào đỉnh, nơi vượt qua <b>năng lượng hoạt hoá</b>. ~ Chiều cao từ chất phản ứng lên đỉnh là năng lượng hoạt hoá. | Đặt bóng vào <b>sản phẩm</b>. ~ Sản phẩm thấp hơn chất phản ứng. Nhiệt toả ra: phản ứng toả nhiệt.
endo | diễn biến phản ứng → | năng lượng | Đặt bóng vào <b>sản phẩm</b>. ~ Sản phẩm cao hơn chất phản ứng: phản ứng thu nhiệt. | Đặt bóng vào <b>đỉnh</b> của hàng rào năng lượng. ~ Chiều cao từ chất phản ứng lên đỉnh là năng lượng hoạt hoá.
enzyme | nhiệt độ (°C) | hoạt tính enzyme | Đặt bóng vào <b>nhiệt độ tối ưu</b> của enzyme người này. ~ Enzyme này hoạt động tốt nhất gần nhiệt độ cơ thể. | Đặt bóng vào chỗ enzyme <b>bị biến tính</b>. ~ Nhiệt độ cao làm hỏng hình dạng trung tâm hoạt động nên cơ chất không còn khớp. | Đặt bóng vào chỗ enzyme chậm vì <b>lạnh</b>. ~ Khi lạnh, enzyme và cơ chất ít va chạm. Enzyme không bị hỏng.
lightrate | cường độ ánh sáng → | cường độ quang hợp | Đặt bóng vào chỗ <b>ánh sáng</b> là yếu tố giới hạn. ~ Ở đây ánh sáng càng mạnh, quang hợp càng nhanh. | Đặt bóng vào chỗ <b>yếu tố khác</b> đang giới hạn. ~ Thêm ánh sáng cũng không nhanh hơn. Đang thiếu CO₂ hoặc nhiệt độ chưa phù hợp.
predprey | thời gian → | số cá thể | Xanh: chuột đồng. Đỏ: rắn. Trên đường xanh, đặt bóng vào lúc <b>chuột nhiều nhất</b>. ~ Không lâu sau, số rắn cũng đạt mức cao nhất. | Xanh: chuột đồng. Đỏ: rắn. Trên đường xanh, đặt bóng vào lúc <b>chuột ít nhất</b>. ~ Không lâu sau, rắn bị thiếu thức ăn.
equil | thời gian → | nồng độ | Xanh: chất phản ứng. Đỏ: sản phẩm. Đặt bóng vào lúc đã <b>cân bằng</b>. ~ Hai đường nằm ngang: tốc độ phản ứng thuận bằng tốc độ phản ứng nghịch. | Xanh: chất phản ứng. Đỏ: sản phẩm. Đặt bóng vào lúc phản ứng thuận <b>nhanh nhất</b>. ~ Lúc đầu có nhiều chất phản ứng nhất và đường cong dốc nhất.
rate | thời gian → | thể tích khí | Đặt bóng vào lúc phản ứng <b>nhanh nhất</b>. ~ Đường cong dốc nhất lúc đầu, khi còn nhiều chất phản ứng. | Đặt bóng vào lúc phản ứng <b>đã kết thúc</b>. ~ Đường cong nằm ngang: một chất phản ứng đã hết.
terminal | thời gian → | tốc độ | Một người nhảy dù. Đặt bóng vào lúc người ấy lần đầu rơi với <b>tốc độ không đổi</b>. ~ Lực cản của không khí bằng trọng lượng. | Một người nhảy dù. Đặt bóng vào lúc <b>dù mở</b>. ~ Tốc độ giảm mạnh vì lực cản lớn hơn trọng lượng nhiều.
action | thời gian (ms) | điện thế (mV) | Đặt bóng vào <b>điện thế nghỉ</b>. ~ Điện thế màng khoảng −70 mV. | Đặt bóng vào lúc ion natri <b>đi vào</b> (khử cực). ~ Kênh natri mở và điện thế tăng nhanh. | Đặt bóng vào lúc ion kali <b>đi ra</b> (tái phân cực). ~ Kênh kali mở và điện thế giảm.
glucose | thời gian → | đường huyết | Một người vừa ăn xong. Đặt bóng vào lúc cần <b>insulin</b> nhất. ~ Sau bữa ăn, đường huyết lên cao nhất. Insulin làm nó giảm. | Một người vừa ăn xong. Đặt bóng vào lúc đường huyết <b>trở lại bình thường</b>. ~ Cơ chế điều hoà đưa đường huyết về mức ban đầu.
keeling | năm | CO₂ trong không khí (ppm) | Đặt bóng vào lúc CO₂ lần đầu đạt khoảng <b>400 ppm</b>. ~ Số đo ở Mauna Loa đạt khoảng 400 ppm vào khoảng năm 2014–2015. | Đặt bóng vào lúc CO₂ khoảng <b>350 ppm</b>. ~ Đó là gần cuối những năm 1980. Năm 1960 chỉ khoảng 317 ppm.
bind | số nucleon → | năng lượng liên kết riêng | Đặt bóng vào hạt nhân <b>bền nhất</b>. ~ Đỉnh nằm gần sắt. | Đặt bóng vào hạt nhân toả năng lượng khi <b>nhiệt hạch</b>. ~ Các hạt nhân rất nhẹ kết hợp thì đi lên phần dốc của đường cong. | Đặt bóng vào hạt nhân toả năng lượng khi <b>phân hạch</b>. ~ Hạt nhân rất nặng vỡ thành các hạt nhân trung bình bền hơn.
titr | thể tích NaOH thêm vào → | pH | Chuẩn độ HCl bằng NaOH. Đặt bóng vào <b>điểm tương đương</b>. ~ Giữa bước nhảy pH, acid và base vừa phản ứng hết với nhau. Ở đây pH bằng 7. | Chuẩn độ HCl bằng NaOH. Đặt bóng vào lúc <b>còn dư nhiều acid</b>. ~ Trước bước nhảy pH, acid vẫn còn dư."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv " + n)
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["vn-" + n] = c
