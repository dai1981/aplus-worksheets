# -*- coding: utf-8 -*-
"""
中国 / 信息科技（义务教育信息科技课程标准（2022年版）第四学段（7～9年级）、普通高中信息技术课程标准（2017年版2020年修订）必修）。
  country `cn`、subject `informatics`（name「信息科技」）、grade grade-7〜grade-9・grade-10（高中）。
  台湾の資訊科技（tw_i7・tw_i9・tw_inf_gen）の単元を新しい seed で作り、OpenCC tw2sp と PRE・POST で大陆の用語（程序、数据、算法、列表、栈、队列、字节、电子表格、单元格、互联网…）にする。
  法律・機関（个人信息保护法、网络安全法、著作权法、刑法、96110、12377、CNCERT/CC、CNNIC）は PRE と OVR で中国のものに。繁体字・台湾の語（LEAKS）が残ると止まる。
  domain は義務教育が 6 本の逻辑主线（数据・算法・网络・信息处理・信息安全・人工智能）、高中は 必修1 数据与计算・必修2 信息系统与社会。
  python3 cn_inf.py grade-8 [slug|番号]   seed は 410000 + 1000 × 学年 + 番号
"""
import re
import sys
import importlib
import opencc
import tw_inf
from sci_common import Unit
from ws_common import write_unit

GNAME = {"grade-3": "三年级", "grade-4": "四年级", "grade-5": "五年级", "grade-6": "六年级", "grade-7": "七年级", "grade-8": "八年级", "grade-9": "九年级", "grade-10": "高中"}
STD_URL = "http://www.moe.gov.cn/srcsite/A26/s8001/202204/t20220420_619921.html"
STD_URL_HS = "http://www.moe.gov.cn/srcsite/A26/s8001/202006/t20200603_462199.html"
_T2S = opencc.OpenCC("tw2sp")
_S2T = opencc.OpenCC("t2s")

# slug → 逻辑主线（义务教育）／必修模块（高中）
LINE = {
    "online-learning-and-life": "网络", "searching-for-information-online": "网络", "online-communication-and-sharing": "网络", "online-safety-and-privacy": "信息安全",
    "digital-devices-and-files": "信息处理", "data-around-us": "数据", "organizing-data-in-tables": "数据", "coding-information": "数据", "binary-numbers": "数据",
    "images-and-pixels": "数据", "what-is-an-algorithm": "算法", "sequence-branch-and-loop": "算法", "describing-algorithms-with-flowcharts": "算法",
    "solving-problems-with-algorithms": "算法", "comparing-algorithms": "算法", "systems-and-processes": "信息处理", "sensors-and-actuators": "信息处理",
    "feedback-and-control": "信息处理", "loops-and-conditions-in-control": "信息处理", "small-system-simulation": "信息处理",
    "computational-thinking": "算法", "files-and-applications": "信息处理", "hardware-and-software": "信息处理", "networks-and-the-internet": "网络",
    "data-representation": "数据", "digital-media-and-compression": "数据", "spreadsheets": "数据", "algorithms-and-flowcharts": "算法", "digital-citizenship": "信息安全",
    "python-variables-and-data-types": "算法", "conditions-and-loops": "算法", "lists-and-dictionaries": "算法", "functions-and-modules": "算法", "debugging": "算法",
    "logic-gates": "信息处理", "protocols-and-ip-addresses": "网络", "privacy-and-account-security": "信息安全", "data-analysis": "数据",
    "searching-and-sorting": "算法", "stacks-and-queues": "算法", "trees-and-graphs": "算法", "recursion": "算法", "modeling-and-simulation": "算法",
    "robotics-and-sensors": "信息处理", "parallel-and-distributed-computing": "网络", "how-the-web-works": "网络", "misinformation-and-media-literacy": "信息安全",
    "databases-and-sql": "数据与计算", "cybersecurity-and-malware": "信息系统与社会", "cryptography": "信息系统与社会", "algorithm-complexity": "数据与计算",
    "twos-complement": "数据与计算", "automata-and-logic": "数据与计算", "artificial-intelligence": "数据与计算", "law-and-ethics": "信息系统与社会",
    "projects-and-careers": "信息系统与社会",
}
HS_MOD = {"数据与计算": "必修1 数据与计算", "信息系统与社会": "必修2 信息系统与社会"}

# 繁体字の文に先にかける（台湾の制度・地名 → 中国）。長いものから
PRE = [
    ("個人資料保護法", "個人信息保護法"), ("台灣保護個人資料的法律，簡稱個資法", "中國保護個人信息的法律，2021 年起施行"),
    ("台灣保護個人資料的法律", "中國保護個人信息的法律"), ("個資法保護台灣民眾的個人資料", "個人信息保護法保護每個人的個人信息"),
    ("個資保護與帳號安全", "個人信息保護與賬號安全"), ("個資保護", "個人信息保護"), ("個資法", "個人信息保護法"), ("個人資料", "個人信息"), ("個資", "個人信息"),
    ("身分證字號", "身份證號"), ("內政部警政署的詐騙諮詢電話", "公安機關的反詐預警勸阻專線"), ("165 反詐騙專線", "96110 反詐專線"),
    ("撥打 165 反詐騙諮詢專線查證或報案", "撥打 96110 反詐專線諮詢，或撥打 110 報警"), ("可以撥打 165 查證", "可以撥打 96110 諮詢"),
    ("詐騙則撥打 165", "詐騙則撥打 96110"),
    ("到 iWIN 網路內容防護機構檢舉", "向 12377 違法和不良信息舉報中心舉報"),
    ("台灣電腦網路危機處理暨協調中心", "國家計算機網絡應急技術處理協調中心"), ("TWCERT/CC", "CNCERT/CC"),
    ("在台灣，無故入侵他人電腦是犯罪", "在中國，非法侵入他人的計算機系統是違法犯罪行為"),
    ("犯法。刑法有「妨害電腦使用罪」，處罰無故入侵他人電腦等行為", "犯法。網絡安全法禁止非法侵入他人網絡，情節嚴重的還會依照刑法追究刑事責任"),
    ("刑法的<b>妨害電腦使用罪</b>處罰無故入侵他人電腦", "<b>網絡安全法</b>和刑法處罰非法侵入他人計算機系統"),
    ("妨害電腦使用罪", "非法獲取計算機信息系統數據罪"), ("刑法中處罰無故入侵他人電腦等行為的罪", "刑法中處罰侵入他人計算機、非法獲取數據等行為的罪"),
    ("在台灣，著作財產權原則上存續到作者死後 50 年", "在中國，著作權中的財產權一般保護到作者死後 50 年"),
    ("著作財產權", "著作權中的財產權"), ("創用 CC", "知識共享（CC）"), ("「姓名標示」", "「署名」"), ("姓名標示", "署名"),
    ("可以查詢、閱覽、更正自己的資料，也可以要求停止使用或刪除", "可以查閱、複製、更正自己的個人信息，也可以要求刪除"),
    ("你可以查詢、更正自己的資料，也可以要求停止使用或刪除", "你可以查閱、複製、更正自己的個人信息，也可以要求刪除"),
    ("個人信息保護法讓你可以查詢自己的個人信息", "個人信息保護法讓你可以查閱自己的個人信息"),
    ("由台灣網路資訊中心（TWNIC）負責", "由中國互聯網絡信息中心（CNNIC）負責"), (".tw 網域由誰管理？", ".cn 域名由誰管理？"),
    ("台灣事實查核中心、MyGoPen、Cofacts 真的假的等查核平台", "中國互聯網聯合闢謠平台等闢謠網站，也可以查看權威媒體的報道"),
    ("台灣有超級電腦嗎？", "中國有超級電腦嗎？"), ("有，例如國家高速網路與計算中心的「台灣杉」系列", "有，例如國家超級計算無錫中心的「神威·太湖之光」"),
    ("，台灣每年也有很多學生參加", "，世界上很多國家和地區的學生都參加"),
    ("gov.tw", "gov.cn"), ("台北101", "北京123"), ("NT$100", "RMB100"), ("'台中'", "'南京'"), ("「台北市」", "「北京市」"), ("「高雄」", "「上海」"),
    ("台灣的首都", "中國的首都"), ("滷肉飯的做法", "番茄炒蛋的做法"), ("台灣", "中國"),
    ("導師", "班主任"), ("台中", "南京"), ("捷運", "地鐵"), ("超商", "超市"),
    ("位元組", "字節"), ("位元率", "碼率"), ("位元反轉", "按位取反"), ("位元數", "位數"), ("百萬位元", "百萬比特"), ("位元", "位"),
]
# tw2sp のあとに大陆の用語へ
POST = [
    ("试算表", "电子表格"), ("保存格", "单元格"), ("储存格", "单元格"), ("串列", "列表"), ("二元搜寻树", "二叉搜索树"), ("二元树", "二叉树"),
    ("堆栈", "栈"), ("通信协定", "通信协议"), ("网域名称", "域名"), ("网域", "域名"), ("帐号", "账号"), ("智能型手机", "智能手机"), ("原代码", "源代码"),
    ("注解", "注释"), ("纪录", "记录"), ("资讯", "信息"), ("封包", "数据包"), ("平行运算", "并行计算"), ("平行处理", "并行处理"), ("平行的部分", "并行的部分"),
    ("适合平行", "适合并行"), ("运算思维", "计算思维"), ("偏误", "偏差"), ("回馈", "反馈"), ("伺服马达", "舵机"), ("影像", "图像"), ("笔电", "笔记本电脑"),
    ("搜寻", "搜索"), ("网路", "网络"), ("数位", "数字"), ("档案", "文件"), ("全球信息网", "万维网"), ("网址", "网址"), ("用户端", "客户端"),
    ("快取", "缓存"), ("主机板", "主板"), ("随身碟", "U盘"), ("硬碟", "硬盘"), ("记忆体", "内存"), ("萤幕", "屏幕"), ("印表机", "打印机"), ("列表机", "打印机"),
    ("位址", "地址"), ("线上", "在线"), ("学习单", "练习单"), ("贴文", "帖子"), ("社群网站", "社交网站"), ("社群", "社交"), ("讯息", "消息"), ("简讯", "短信"),
    ("脸部", "人脸"), ("同温层", "信息茧房"), ("标题杀人法", "标题党"), ("网络酸民", "网络喷子"), ("以图搜图", "以图搜图"), ("转传", "转发"),
    ("网络霸凌", "网络欺凌"), ("霸凌", "欺凌"), ("国中", "初中"), ("演算法", "算法"), ("程式", "程序"), ("伫列", "队列"), ("变数", "变量"),
    ("回圈", "循环"), ("递回", "递归"), ("函式", "函数"), ("物件", "对象"), ("字串", "字符串"), ("布林", "布尔"), ("杂凑", "哈希"),
    ("外来键", "外键"), ("栏位", "字段"), ("频宽", "带宽"), ("感测器", "传感器"), ("晶片", "芯片"), ("除错", "调试"), ("执行时期", "运行时"),
    ("资料", "数据"), ("软体", "软件"), ("硬体", "硬件"), ("伺服器", "服务器"), ("网际网络", "互联网"), ("互联网络", "互联网"),
    ("人工智慧", "人工智能"), ("解析度", "分辨率"), ("缺省", "默认"), ("预设", "默认"), ("鼠标", "鼠标"), ("瀏覽", "浏览"),
    ("中位数", "中位数"), ("全距", "极差"), ("离群值", "异常值"), ("圆形图", "扇形图"), ("长条图", "条形图"), ("视讯", "视频"), ("数据机", "调制解调器"),
    ("比特率", "码率"), ("诠释数据", "元数据"), ("失真压缩", "有损压缩"), ("无失真压缩", "无损压缩"), ("无有损压缩", "无损压缩"),
    ("数据型态", "数据类型"), ("平行运行", "并行运行"), ("平行与分", "并行与分"), ("遮罩", "掩码"), ("涵盖", "覆盖"), ("区域变量", "局部变量"),
    ("依序", "依次"), ("二元搜索树", "二叉搜索树"), ("二元树", "二叉树"), ("十六进位", "十六进制"), ("二进位", "二进制"), ("十进位", "十进制"), ("八进位", "八进制"), ("查找", "查询"),
    ("循序搜索", "顺序查找"), ("二分搜索", "二分查找"), ("搜索与排序", "查找与排序"), ("信息职涯", "信息职业"), ("职涯", "职业"), ("假消息", "虚假信息"), ("英文本母", "英文字母"), ("中文本", "中文字"), ("拷贝", "复制"), ("侦测", "检测"), ("结帐", "结账"), ("品质", "质量"), ("体验和接口", "体验和界面"), ("记忆卡", "存储卡"), ("遗失", "丢失"), ("透过", "通过"), ("储存", "存储"), ("简报", "演示文稿"), ("文书处理", "文字处理"), ("视窗", "窗口"),
    ("云端运算", "云计算"), ("云端", "云"), ("资料夹", "文件夹"), ("讯号", "信号"), ("行动装置", "移动设备"), ("韧体", "固件"), ("使用者接口", "用户界面"),
    ("使用者", "用户"), ("阵列", "数组"), ("运算子", "运算符"), ("引数", "参数"), ("传回", "返回"), ("宣告", "声明"), ("缩排", "缩进"),
    ("逻辑闸", "逻辑门"), ("子网络遮罩", "子网掩码"), ("无线基地台", "无线接入点"), ("区域网络", "局域网"), ("广域网络", "广域网"), ("交换器", "交换机"),
    ("显示卡", "显卡"), ("超级电脑", "超级计算机"), ("乱数", "随机数"), ("机率", "概率"), ("致动器", "执行器"), ("时程表", "进度表"), ("资安", "信息安全"),
    ("凯萨", "凯撒"), ("金钥", "密钥"), ("2 的补数", "补码"), ("补数", "补码"), ("溢位", "溢出"), ("k 最近邻", "k 近邻"), ("电子废弃物", "电子垃圾"),
    ("绝对参照", "绝对引用"), ("相对参照", "相对引用"), ("参照", "引用"), ("设定", "设置"), ("撰写", "编写"), ("分支度", "度"), ("费氏数列", "斐波那契数列"),
    ("呼叫", "调用"), ("程序码", "代码"), ("执行", "运行"), ("网址列", "地址栏"), ("档名", "文件名"), ("连线", "连接"), ("预存", "预存"), ("型态", "类型"), ("国际计算思维挑战赛", "国际计算思维挑战赛"), ("中国互联网信息中心", "中国互联网络信息中心"),
]
LEAKS = ["台湾", "臺", "台北", "高雄", "台中", "新台币", "NT$", "165 反", "TWCERT", "iWIN", "TWNIC", "个资", "身分证", "捷运", "课纲", "108 课",
         "国中", "资讯", "程式", "演算法", "伫列", "位元", "网路", "数位", "试算表", "储存格", "串列", "帐号", "卤肉", "MyGoPen", "Cofacts", "台湾杉",
         "警政署", "妨害电脑", "创用", "姓名标示", "导师", "超商", "软体", "伺服器", "记忆体", "人工智慧", "运算思维"]
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


KEEP = ["串列", "佇列", "列印", "排列", "數列", "系列", "列出", "欄位", "網址列", "列表"]


def rowcol(s):
    """台湾の 列＝行（row）・欄＝列（column）を大陆の 行・列 に。"""
    for i, w in enumerate(KEEP):
        s = s.replace(w, "\x00%d\x01" % i)
    s = s.replace("列", "\x02").replace("欄", "列").replace("\x02", "行")
    for i, w in enumerate(KEEP):
        s = s.replace("\x00%d\x01" % i, {"網址列": "地址栏"}.get(w, w))
    return s


def conv(s):
    for a, b in PRE:
        s = s.replace(a, b)
    s = rowcol(s)
    s = _T2S.convert(s)
    for a, b in POST:
        s = s.replace(a, b)
    s = s.replace("闸门", "\x05").replace("闸", "门").replace("\x05", "闸机")
    for a, b in (("柏翰", "浩宇"), ("冠宇", "梓轩"), ("怡君", "欣怡"), ("雅婷", "雨涵"), ("心怡", "诗涵"), ("家豪", "俊杰"), ("子轩", "子涵"), ("甲", "良")):
        s = s.replace(a, b)
    s = re.sub(r"(?<!文)档", "文件", s.replace("文档档", "文档"))
    s = re.sub(r"笔(数据|记录|资料)", r"条\1", s).replace("笔数", "条数")
    return s


LOW = {"grade-3": 3, "grade-4": 4, "grade-5": 5, "grade-6": 6}
STAGE = {3: "第二学段（3～4年级）", 4: "第二学段（3～4年级）", 5: "第三学段（5～6年级）", 6: "第三学段（5～6年级）"}


def deep(x):
    if isinstance(x, str):
        return _S2T.convert(x) if CUR.get("grade") in LOW else conv(x)
    if isinstance(x, list):
        return [deep(i) for i in x]
    if isinstance(x, tuple):
        return tuple(deep(i) for i in x)
    if isinstance(x, dict):
        return {k: deep(v) for k, v in x.items()}
    return x


def _strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, (list, tuple)):
        for i in x:
            yield from _strings(i)
    elif isinstance(x, dict):
        for v in x.values():
            yield from _strings(v)


def check(d, slug):
    for s in _strings(d):
        t = re.sub(r"<[^>]+>", "", s)
        bad = [a for a in set(t) if "一" <= a <= "鿿" and _S2T.convert(a) != a]
        if bad:
            raise AssertionError(("繁体字", slug, "".join(bad), t[:100]))
        for w in LEAKS:
            if w in t and not (w == "165" and re.search(r"\d165|165\d", t)) and not (w == "108" and re.search(r"\d108|108\d", t)):
                raise AssertionError(("leak", slug, w, t[:120]))
        assert "  " not in t.strip(), ("space", slug, t[:80])


CUR = {}


def cn_write(country, subject, grade, d):
    g = CUR["grade"]
    slug = d["slug"]
    gname = GNAME[g]
    d = deep(d)
    line = LINE[slug]
    std = d["standard_text"].split("（十二年")[0]
    if g == "grade-10":
        mod = HS_MOD[line]
        d["standard_code"] = "普通高中信息技术课程标准 · %s" % mod
        d["standard_url"] = STD_URL_HS
        d["standard_text"] = std + "（普通高中信息技术课程标准（2017年版2020年修订）%s 内容要求摘要）" % mod
        d["domain"] = line
        sub = "信息技术"
    elif g in LOW:
        st = STAGE[LOW[g]]
        d["standard_code"] = "义务教育信息科技课程标准 · %s · %s" % (st, line)
        d["standard_url"] = STD_URL
        d["standard_text"] = std + "（义务教育信息科技课程标准（2022年版）%s，逻辑主线「%s」摘要）" % (st, line)
        d["domain"] = line
        sub = "信息科技"
    else:
        d["standard_code"] = "义务教育信息科技课程标准 · 第四学段（7～9年级） · %s" % line
        d["standard_url"] = STD_URL
        d["standard_text"] = std + "（义务教育信息科技课程标准（2022年版）第四学段，逻辑主线「%s」摘要）" % line
        d["domain"] = line
        sub = "信息科技"
    short = d["short_title"]
    d["seo_title"] = "%s｜%s%s练习题（附答案）" % (short, gname, sub)
    what = d["meta_desc"].split("——", 1)[1].split("。")[0] if "——" in d["meta_desc"] else short
    d["meta_desc"] = "%s%s练习：%s——%s。在线 100 题附详解，另有可打印的 A4 练习单与答案。" % (gname, sub, short, what)
    check(d, slug)
    write_unit("cn", "informatics", g, d)


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    CUR["grade"] = grade
    tw_inf.write_unit = cn_write
    tw_inf.Unit = lambda seed: Unit(seed + 80000)
    tw_inf.ok_text = lambda s, where: s
    if grade in LOW:
        tw_inf.GR[grade] = (LOW[grade], "cn_i3")
        tw_inf.GNAME[LOW[grade]] = GNAME[grade]
    for i, u in enumerate(importlib.import_module(tw_inf.GR[grade][1]).UNITS(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        tw_inf.build(grade, u, i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    main()
