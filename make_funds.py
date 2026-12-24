cd ~/tumaula-website
cat << 'EOF' > make_funds.py
import json

pradhans = [
    {"id": "P6", "name": "श्री योगेश कुमार (Shri Yogesh Kumar)", "tenure": "2022 – वर्तमान", "years": ["2026-27", "2025-26", "2024-25", "2023-24", "2022-23"]},
    {"id": "P5", "name": "श्री सुंदर सिंह (Shri Sunder Singh)", "tenure": "2016 – 2021", "years": ["2021-22", "2020-21", "2019-20", "2018-19", "2017-18", "2016-17"]},
    {"id": "P4", "name": "श्री हरि सिंह (Shri Hari Singh)", "tenure": "2010 – 2015", "years": ["2015-16", "2014-15", "2013-14", "2012-13", "2011-12", "2010-11"]},
    {"id": "P3", "name": "श्री सुमेर सिंह (Shri Sumer Singh)", "tenure": "2005 – 2010", "years": ["2009-10", "2008-09", "2007-08", "2006-07", "2005-06"]},
    {"id": "P2", "name": "श्री इंद्रजीत (Shri Inderjeet)", "tenure": "2000 – 2005", "years": ["2004-05", "2003-04", "2002-03", "2001-02", "2000-01"]},
    {"id": "P1", "name": "श्री जुगन सिंह (Shri Jugan Singh)", "tenure": "1995 – 2000", "years": ["1999-00", "1998-99", "1997-98", "1996-97", "1995-96"]}
]

verified = {
    "2016-17": {
        "scheme": "eGramSwaraj माहवार प्राप्ति एवं भुगतान विवरण",
        "received": 2220444.46,
        "utilized": 1879905.00,
        "discrepancy": 0,
        "status": "eGramSwaraj सत्यापित (वर्षांत अवशेष: ₹3,40,539.46)",
        "badge": "ok",
        "url": "https://egramswaraj.gov.in",
        "months": [
            ["April", "539.00", "1,48,468.00"],
            ["May", "6,30,627.00", "1,74,743.00"],
            ["June", "10,925.88", "16,700.00"],
            ["July", "1,66,369.00", "0.00"],
            ["August", "1,66,369.00", "19,050.00"],
            ["September", "14,854.38", "15,500.00"],
            ["October", "0.00", "5,02,080.00"],
            ["November", "0.00", "3,32,105.00"],
            ["December", "11,489.12", "1,94,815.00"],
            ["January", "8,75,488.00", "2,11,544.00"],
            ["February", "0.00", "33,600.00"],
            ["March", "3,43,783.08", "2,31,300.00"]
        ]
    }
}

p_json = json.dumps(pradhans, ensure_ascii=False)
v_json = json.dumps(verified, ensure_ascii=False)

page = f"""<!DOCTYPE html>
<html lang="hi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>विकास कार्य एवं बजट - ग्राम पंचायत तुमौला</title>
    <link rel="stylesheet" href="style.css">
    <style>
        .funds-box {{ background: #ffffff; border-radius: 10px; padding: 25px; margin-top: 20px; box-shadow: 0 2px 10px rgba(0,0,0,0.08); text-align: left; }}
        .funds-box h1 {{ color: #133c68; margin-top: 0; font-size: 24px; margin-bottom: 8px; }}
        .funds-sub {{ color: #555; font-size: 14px; margin-bottom: 18px; }}
        .gov-links {{ display: flex; gap: 12px; flex-wrap: wrap; align-items: center; background: #f1f5f9; padding: 12px 16px; border-radius: 8px; border: 1px solid #cbd5e1; margin-bottom: 22px; }}
        .gov-links span {{ font-weight: bold; color: #133c68; font-size: 14px; }}
        .gov-btn {{ display: inline-block; padding: 8px 14px; background: #133c68; color: #ffffff !important; text-decoration: none; border-radius: 6px; font-size: 13px; font-weight: 600; }}
        .gov-btn.green {{ background: #2e7d32; }}
        .tenure-title {{ font-size: 17px; font-weight: bold; color: #133c68; margin-bottom: 12px; }}
        .summary-row {{ display: flex; gap: 16px; flex-wrap: wrap; margin-bottom: 24px; }}
        .sum-card {{ flex: 1; min-width: 220px; padding: 16px 20px; border-radius: 8px; border-left: 5px solid; }}
        .sum-card.rec {{ background: #e8f5e9; border-color: #2e7d32; }}
        .sum-card.util {{ background: #e3f2fd; border-color: #1565c0; }}
        .sum-card.disc {{ background: #ffebee; border-color: #c62828; }}
        .sum-card span {{ font-size: 14px; color: #333; display: block; }}
        .sum-card strong {{ font-size: 24px; margin-top: 6px; display: block; }}
        .sum-card.disc strong {{ color: #c62828; }}
        .filter-row {{ display: flex; gap: 14px; flex-wrap: wrap; align-items: center; background: #eef4fb; padding: 14px 18px; border-radius: 8px; border: 1px solid #cbd5e1; margin-bottom: 20px; }}
        .filter-row label {{ font-weight: bold; color: #133c68; font-size: 15px; }}
        .filter-row select, .filter-row button {{ padding: 8px 14px; border: 1px solid #94a3b8; border-radius: 6px; font-size: 14px; background: #fff; }}
        .filter-row button {{ background: #133c68; color: #fff; border: none; cursor: pointer; font-weight: bold; }}
        .tbl-wrap {{ overflow-x: auto; }}
        .funds-tbl {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
        .funds-tbl th, .funds-tbl td {{ padding: 12px 14px; border: 1px solid #ddd; text-align: left; vertical-align: top; }}
        .funds-tbl th {{ background: #133c68; color: #fff; }}
        .funds-tbl tr:nth-child(even) {{ background: #f9fbfd; }}
        .badge-ok {{ background: #e8f5e9; color: #2e7d32; padding: 4px 8px; border-radius: 4px; font-weight: 600; display: inline-block; }}
        .badge-info {{ background: #e3f2fd; color: #1565c0; padding: 4px 8px; border-radius: 4px; font-weight: 600; display: inline-block; }}
        .badge-warn {{ background: #ffebee; color: #c62828; padding: 4px 8px; border-radius: 4px; font-weight: 600; display: inline-block; }}
        .portal-link {{ color: #1565c0; text-decoration: underline; font-weight: 600; display: inline-block; margin-top: 5px; }}
    </style>
</head>
<body>
    <header class="navbar">
        <div class="nav-container">
            <a href="index.html" class="brand">
                <img src="images/logo.png" alt="Gram Panchayat Tumaula Logo" class="nav-logo">
                ग्राम पंचायत तुमौला
            </a>
            <nav class="nav-links">
                <a href="profile.html">ग्राम पंचायत</a>
                <a href="pradhan.html">ग्राम प्रधान</a>
                <a href="services.html">ग्राम पंचायत सेवाएं</a>
                <a href="funds.html" class="active">विकास कार्य एवं बजट</a>
                <a href="news.html">पंचायत समाचार</a>
                <a href="#">गैलरी</a>
                <a href="contact.html">संपर्क करें</a>
                <a href="about.html">हमारे बारे में</a>
            </nav>
        </div>
    </header>

    <main class="main-wrapper">
        <div class="funds-box">
            <h1>ग्राम निधि एवं विकास कार्य पारदर्शिता विवरण</h1>
            <p class="funds-sub">ग्राम पंचायत तुमौला (ब्लॉक छाता, जिला मथुरा) — सरकारी पोर्टल से सीधे बजट, वाउचर एवं विकास कार्य सत्यापित करें:</p>

            <div class="gov-links">
                <span>सरकारी पोर्टल पर सीधे जांचें:</span>
                <a class="gov-btn green" href="https://egramswaraj.gov.in" target="_blank" rel="noopener">eGramSwaraj पोर्टल (बजट एवं वाउचर) ↗</a>
                <a class="gov-btn" href="https://nregastrep.nic.in" target="_blank" rel="noopener">मनरेगा (MGNREGA UP MIS) ↗</a>
                <a class="gov-btn" href="https://up.nic.in" target="_blank" rel="noopener">पंचायती राज विभाग (उ.प्र.) ↗</a>
            </div>

            <div class="tenure-title" id="tenure-title">सभी ग्राम प्रधान — संपूर्ण कार्यकाल योग (1995 – वर्तमान):</div>
            <div class="summary-row">
                <div class="sum-card rec"><span>कुल प्राप्त सरकारी राशि (संपूर्ण कार्यकाल योग)</span><strong id="tot-rec">₹0</strong></div>
                <div class="sum-card util"><span>सत्यापित विकास व्यय (संपूर्ण कार्यकाल योग)</span><strong id="tot-util">₹0</strong></div>
                <div class="sum-card disc"><span>विसंगति / अप्रमाणित व्यय (संपूर्ण कार्यकाल योग)</span><strong id="tot-disc">₹0</strong></div>
            </div>

            <div class="filter-row">
                <label for="pradhanSelect">ग्राम प्रधान चुनें:</label>
                <select id="pradhanSelect"><option value="ALL">सभी ग्राम प्रधान (1995 – वर्तमान)</option></select>
                <label for="yearSelect">वित्तीय वर्ष चुनें (नीचे सूची फ़िल्टर करें):</label>
                <select id="yearSelect"><option value="ALL">सभी वर्ष (All Years)</option></select>
                <button type="button" id="resetButton">सभी दिखाएं (Reset)</button>
            </div>

            <div class="tbl-wrap">
                <table class="funds-tbl">
                    <thead>
                        <tr>
                            <th>ग्राम प्रधान एवं कार्यकाल</th>
                            <th>वित्तीय वर्ष एवं योजना</th>
                            <th>किया गया विकास कार्य (Development Done)</th>
                            <th>सरकारी प्राप्त राशि (₹)</th>
                            <th>उपयोग राशि (₹)</th>
                            <th>विसंगति / शेष (₹)</th>
                            <th>सरकारी पोर्टल लिंक / प्रमाण</th>
                        </tr>
                    </thead>
                    <tbody id="recordsBody"></tbody>
                </table>
            </div>
        </div>
    </main>

    <script>
        const pradhans = {p_json};
        const verifiedData = {v_json};
        const monthNames = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"];

        function buildMonthlyHtml(yr, dataObj, pObj) {{
            const parts = yr.split("-");
            const y1 = parts[0];
            const y2 = y1.substring(0, 2) + parts[1];
            let rowsHtml = "";

            if (dataObj && dataObj.months) {{
                dataObj.months.forEach((m, i) => {{
                    const yrLabel = (i < 9) ? y1 : y2;
                    rowsHtml += `<tr><td>${{m[0]}}, ${{yrLabel}}</td><td>₹${{m[1]}}</td><td>₹${{m[2]}}</td></tr>`;
                }});
                rowsHtml += `<tr style="background:#e8f5e9;font-weight:bold;"><td>कुल योग (Total)</td><td>₹${{dataObj.received.toLocaleString("en-IN", {{minimumFractionDigits:2}})}}</td><td>₹${{dataObj.utilized.toLocaleString("en-IN", {{minimumFractionDigits:2}})}}</td></tr>`;
}} else {{
monthNames.forEach((mn, j) => {{
const yrLbl = (j < 9) ? y1 : y2;
rowsHtml += <tr><td>${{mn}}, ${{yrLbl}}</td><td colspan="2" style="color:#666;">eGramSwaraj / RTI अभिलेख से अपडेट लंबित</td></tr>;
}});
}}
return `वित्तीय वर्ष ${{yr}} माहवार विवरण (${{pObj.name}} • ${{pObj.tenure}}):

माहवार तालिका देखें (अप्रैल ${{y1}} – मार्च ${{y2}}) ▾
${{rowsHtml}}

माह (Month)
	प्राप्ति (Receipts ₹)	भुगतान (Payments ₹)

Step 1: Create make_funds.pyExport to Sheets
`;
}}
const records = [];
pradhans.forEach(pr => {{
pr.years.forEach(yrStr => {{
const v = verifiedData[yrStr];
const isDigital = parseInt(yrStr.substring(0, 4), 10) >= 2015;
records.push({{
pradhanId: pr.id,
year: yrStr,
scheme: v ? v.scheme : (isDigital ? "eGramSwaraj एवं मनरेगा अभिलेख" : "ग्राम पंचायत कैशबुक / RTI अभिलेख"),
work: buildMonthlyHtml(yrStr, v, pr),
received: v ? v.received : null,
utilized: v ? v.utilized : null,
discrepancy: v ? v.discrepancy : null,
status: v ? v.status : (isDigital ? "सरकारी पोर्टल पर उपलब्ध" : "ब्लॉक / RTI अभिलेख लंबित"),
badge: v ? v.badge : "info",
url: v ? v.url : "https://egramswaraj.gov.in"
}});
}});
}});
const pSel = document.getElementById("pradhanSelect");
const ySel = document.getElementById("yearSelect");
const rBtn = document.getElementById("resetButton");
function fillPradhans() {{
pSel.innerHTML = 'सभी ग्राम प्रधान (1995 – वर्तमान)';
pradhans.forEach(p => {{
const o = document.createElement("option");
o.value = p.id;
o.textContent = p.name + " (" + p.tenure + ")";
pSel.appendChild(o);
}});
}}
function fillYears(pid) {{
ySel.innerHTML = 'सभी वर्ष (All Years)';
const list = pid === "ALL" ? pradhans.flatMap(p => p.years) : (pradhans.find(p => p.id === pid)?.years || []);
list.forEach(yr => {{
const o = document.createElement("option");
o.value = yr;
o.textContent = yr;
ySel.appendChild(o);
}});
}}
function fmt(val) {{
if (val === null || val === undefined) return "पोर्टल पर देखें";
return "₹" + Number(val).toLocaleString("en-IN", {{minimumFractionDigits: 2, maximumFractionDigits: 2}});
}}
function render() {{
const pid = pSel.value;
const yr = ySel.value;
const tbody = document.getElementById("recordsBody");
const titleEl = document.getElementById("tenure-title");
tbody.innerHTML = "";
const tenureList = pid === "ALL" ? records : records.filter(r => r.pradhanId === pid);
let sumRec = 0, sumUtil = 0, sumDisc = 0, hasNum = false;
tenureList.forEach(item => {{
if (item.received !== null) {{ sumRec += item.received; hasNum = true; }}
if (item.utilized !== null) {{ sumUtil += item.utilized; hasNum = true; }}
if (item.discrepancy !== null) {{ sumDisc += item.discrepancy; hasNum = true; }}
}});
const pObj = pradhans.find(p => p.id === pid);
titleEl.textContent = pObj
? ${{pObj.name}} — संपूर्ण कार्यकाल योग (${{pObj.tenure}}):
: "सभी ग्राम प्रधान — संपूर्ण कार्यकाल योग (1995 – वर्तमान):";
document.getElementById("tot-rec").textContent = hasNum ? "₹" + sumRec.toLocaleString("en-IN", {{minimumFractionDigits: 2, maximumFractionDigits: 2}}) : "पोर्टल पर देखें";
document.getElementById("tot-util").textContent = hasNum ? "₹" + sumUtil.toLocaleString("en-IN", {{minimumFractionDigits: 2, maximumFractionDigits: 2}}) : "पोर्टल पर देखें";
document.getElementById("tot-disc").textContent = hasNum ? "₹" + sumDisc.toLocaleString("en-IN", {{minimumFractionDigits: 2, maximumFractionDigits: 2}}) : "₹0.00";
const filtered = records.filter(r => (pid === "ALL" || r.pradhanId === pid) && (yr === "ALL" || r.year === yr));
filtered.forEach(item => {{
const pr = pradhans.find(p => p.id === item.pradhanId);
const bClass = item.badge === "warn" ? "badge-warn" : (item.badge === "ok" ? "badge-ok" : "badge-info");
const dColor = (item.discrepancy && item.discrepancy > 0) ? "color:#c62828;font-weight:bold;" : "color:#2e7d32;";
const tr = document.createElement("tr");
tr.innerHTML = `${{pr.name}}
${{pr.tenure}}
\({{item.year}}</strong><br><small style="color:#555;">\){{item.scheme}}
${{item.work}}
${{fmt(item.received)}}
${{fmt(item.utilized)}}
${{fmt(item.discrepancy)}}
\({{item.status}}</span><br><a class="portal-link" href="\){{item.url}}" target="_blank" rel="noopener">सरकारी पोर्टल पर खोलें ↗
`;
tbody.appendChild(tr);
}});
}}
pSel.addEventListener("change", () => {{ fillYears(pSel.value); render(); }});
ySel.addEventListener("change", render);
rBtn.addEventListener("click", () => {{ pSel.value = "ALL"; fillYears("ALL"); render(); }});
fillPradhans();
fillYears("ALL");
render();


"""
with open("funds.html", "w", encoding="utf-8") as f:
f.write(page)
print("SUCCESS: funds.html generated cleanly!")
EOF
