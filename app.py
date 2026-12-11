import streamlit as st
st.set_page_config(page_title="Chemical Reaction", page_icon="🧪", layout="wide")
if "selected_class" not in st.session_state: st.session_state.selected_class = None
if "current_exp" not in st.session_state: st.session_state.current_exp = None
if "score" not in st.session_state: st.session_state.score = 0
if "solved" not in st.session_state: st.session_state.solved = set()
if "container" not in st.session_state: st.session_state.container = None
if "poured" not in st.session_state: st.session_state.poured = []
if "pouring" not in st.session_state: st.session_state.pouring = None
if "page" not in st.session_state: st.session_state.page = "practical"
if "viva_done" not in st.session_state: st.session_state.viva_done = set()
if "viva_score" not in st.session_state: st.session_state.viva_score = 0
MAX_POUR = 3

def test_tube(liquid_color, liquid_height=0, bubbles=0, flame=None, label="", status="", props_text="", anim="none", pouring_chem=""):
    css = "<style>@keyframes rise{0%{bottom:5px;opacity:0}20%{opacity:1}100%{bottom:110px;opacity:0}} @keyframes fall{0%{top:5px;opacity:1}100%{top:95px;opacity:1}} @keyframes shake{0%,100%{transform:translateX(0)}25%{transform:translateX(-4px)}75%{transform:translateX(4px)}} @keyframes flicker{0%,100%{transform:translateX(-50%) scale(1)}50%{transform:translateX(-50%) scale(1.15)}} @keyframes pour{0%{transform:translateY(-20px) rotate(-20deg);opacity:0}30%{opacity:1}100%{transform:translateY(10px) rotate(-60deg);opacity:1}} .bub{position:absolute;width:10px;height:10px;background:#fff;border:1px solid #333;border-radius:50%;animation:rise 2s infinite} .ppt{position:absolute;width:12px;height:12px;border-radius:50%;animation:fall 2.5s infinite} .shake{animation:shake 0.4s infinite} .flame{animation:flicker 0.5s infinite} .pourbottle{animation:pour 1.2s ease-in-out; font-size:55px;}</style>"
    bubbles_h = ""
    for i in range(bubbles):
        bubbles_h += f'<div class="bub" style="left:{12+i*18}px; animation-delay:{i*0.4}s;"></div>'
    ppt_h = ""
    if anim == "ppt":
        for i in range(8):
            ppt_h += f'<div class="ppt" style="left:{8+i*12}px; background:{liquid_color}; animation-delay:{i*0.3}s;"></div>'
    if anim == "gas":
        bubbles_h = ""
        for i in range(10):
            bubbles_h += f'<div class="bub" style="left:{5+i*10}px; animation-delay:{i*0.2}s; width:7px; height:7px;"></div>'
    flame_h = ""
    if flame:
        flame_h = f'<div class="flame" style="position:absolute; bottom:12px; left:50%; transform:translateX(-50%); font-size:42px;">{flame}</div>'
    pour_h = ""
    if pouring_chem:
        pour_h = f'<div style="text-align:center;"><div class="pourbottle">🧪</div></div>'
    shake_class = " shake" if anim == "mixed" else ""
    html = css + pour_h + '<div style="display:flex; justify-content:center; background:#0a0a0a; border-radius:20px; padding:15px; height:310px; border:3px solid #333;">'
    html += f'<div class="{shake_class}" style="width:110px; height:240px; border:4px solid #fff; border-radius:0 0 55px 55px; background:rgba(255,255,255,0.05); position:relative; overflow:hidden; margin-top:15px;">'
    if liquid_height > 0:
        html += f'<div style="position:absolute; bottom:0; width:100%; height:{liquid_height}%; background:{liquid_color}; border-top:2px solid #000; border-radius:0 0 50px 50px;">{bubbles_h}{ppt_h}</div>{flame_h}</div></div>'
    else:
        html += f'<div style="position:absolute; bottom:0; width:100%; height:0%;"></div>{flame_h}</div></div>'
    html += f'<div style="background:#102a3a; color:white; text-align:center; padding:8px; border-radius:10px; margin-top:8px;"><b>{status}</b></div>'
    html += f'<center><b>{label}</b><br><small>{props_text}</small></center>'
    return html

def conical_flask(liquid_color, liquid_height=0, bubbles=0, flame=None, label="", status="", props_text="", anim="none", pouring_chem=""):
    bubbles_h = ""
    if liquid_height > 0:
        n = bubbles if bubbles > 0 else 6
        if anim == "gas":
            n = 12
        for i in range(n):
            bubbles_h += f'<div class="bub" style="left:{35+i*11}px; animation-delay:{i*0.2}s; width:8px; height:8px;"></div>'
    ppt_h = ""
    if anim == "ppt" and liquid_height > 0:
        for i in range(8):
            ppt_h += f'<div class="ppt" style="left:{35+i*13}px; background:{liquid_color}; animation-delay:{i*0.3}s; border:1px solid white;"></div>'
    flame_h = f'<div style="position:absolute; bottom:8px; left:50%; transform:translateX(-50%); font-size:42px; z-index:5;">{flame}</div>' if flame else ""
    pour_h = f'<div style="text-align:center;"><div class="pourbottle">🧪</div></div>' if pouring_chem else ""
    shake_class = " shake" if anim == "mixed" else ""
    liquid_style = f"background:linear-gradient(to bottom, {liquid_color} 0%, {liquid_color} 55%, #0a0a1a 100%);"
    html = pour_h + '<div style="display:flex; justify-content:center; background:#0a0a0a; border-radius:20px; padding:15px; height:320px; border:3px solid #333;">'
    html += f'<div class="{shake_class}" style="display:flex; flex-direction:column; align-items:center; margin-top:8px; position:relative;">'
    html += '<div style="width:42px; height:42px; border:3px solid white; border-bottom:none; background:linear-gradient(to right, rgba(255,255,255,0.45), rgba(255,255,255,0.05) 30%, rgba(255,255,255,0.05) 70%, rgba(255,255,255,0.35)); position:relative; z-index:2;"></div>'
    html += '<div style="width:42px; height:7px; background:white; border-radius:2px; margin-top:-2px;"></div>'
    html += '<div style="width:200px; height:195px; position:relative; margin-top:-1px;">'
    html += '<div style="position:absolute; inset:0; background:rgba(255,255,255,0.07); border:3.5px solid white; clip-path:polygon(32% 0, 68% 0, 100% 100%, 0 100%);"></div>'
    if liquid_height > 0:
        html += f'<div style="position:absolute; inset:0; clip-path:polygon(32% 0, 68% 0, 100% 100%, 0 100%); overflow:hidden;"><div style="position:absolute; bottom:0; width:100%; height:{liquid_height}%; {liquid_style} border-top:2px solid rgba(255,255,255,0.4);">{bubbles_h}{ppt_h}<div style="position:absolute; bottom:8px; left:20px; right:20px; height:18px; background:black; opacity:0.25; border-radius:50%;"></div></div></div>'
    html += '<div style="position:absolute; inset:0; clip-path:polygon(32% 0, 42% 0, 22% 100%, 8% 100%); background:rgba(255,255,255,0.22); pointer-events:none;"></div>'
    html += '<div style="position:absolute; inset:0; clip-path:polygon(68% 0, 78% 0, 92% 100%, 82% 100%); background:rgba(255,255,255,0.14); pointer-events:none;"></div>'
    html += '<div style="position:absolute; bottom:0; left:0; right:0; height:4px; background:white;"></div>'
    html += flame_h
    html += '</div></div></div>'
    html += f'<div style="background:#102a3a; color:white; text-align:center; padding:8px; border-radius:10px; margin-top:8px;"><b>{status}</b></div>'
    html += f'<center><b>{label}</b><br><small>{props_text}</small></center>'
    return html

def proper_beaker(liquid_color, liquid_height=0, bubbles=0, flame=None, label="", status="", props_text="", anim="none", pouring_chem=""):
    bubbles_h = ""
    for i in range(bubbles):
        bubbles_h += f'<div class="bub" style="left:{15+i*18}px; animation-delay:{i*0.4}s;"></div>'
    if anim == "gas":
        bubbles_h = "".join([f'<div class="bub" style="left:{10+i*12}px; animation-delay:{i*0.2}s; width:7px; height:7px;"></div>' for i in range(10)])
    flame_h = f'<div style="position:absolute; bottom:12px; left:50%; transform:translateX(-50%); font-size:42px;">{flame}</div>' if flame else ""
    pour_h = f'<div style="text-align:center;"><div class="pourbottle">🧪</div></div>' if pouring_chem else ""
    shake_class = " shake" if anim == "mixed" else ""
    html = pour_h + '<div style="display:flex; justify-content:center; background:#0a0a0a; border-radius:20px; padding:15px; height:310px; border:3px solid #333;">'
    html += f'<div class="{shake_class}" style="width:150px; height:230px; border:4px solid #fff; border-top:none; border-radius:0 0 12px 12px; background:rgba(255,255,255,0.05); position:relative; overflow:hidden; margin-top:15px;">'
    html += '<div style="position:absolute; right:6px; top:15px; color:#bbb; font-size:11px; line-height:28px; text-align:right; z-index:2;">100<br>75<br>50<br>25</div>'
    html += '<div style="position:absolute; right:-10px; top:0; width:14px; height:22px; border:3px solid #fff; border-left:none; border-radius:0 10px 10px 0;"></div>'
    if liquid_height > 0:
        html += f'<div style="position:absolute; bottom:0; width:100%; height:{liquid_height}%; background:{liquid_color}; border-top:2px solid #000;">{bubbles_h}</div>{flame_h}'
    html += '</div></div>'
    html += f'<div style="background:#102a3a; color:white; text-align:center; padding:8px; border-radius:10px; margin-top:8px;"><b>{status}</b></div>'
    html += f'<center><b>{label}</b><br><small>{props_text}</small></center>'
    return html

def glassware_preview():
    return """<div style="display:flex; justify-content:center; gap:40px; background:#0a0a0a; border-radius:20px; padding:20px 10px 10px 10px; border:3px solid #333; align-items:flex-start;">
    <div style="text-align:center; flex:1;">
        <svg width="130" height="230" viewBox="0 0 130 230">
            <path d="M20 10 L110 10 L110 165 Q110 220 65 220 Q20 220 20 165 Z" fill="black" stroke="white" stroke-width="6" stroke-linejoin="round"/>
        </svg><div style="color:white; font-weight:bold; margin-top:5px;">Test Tube</div>
    </div>
    <div style="text-align:center; flex:1;">
        <div style="display:flex; flex-direction:column; align-items:center;">
            <div style="width:36px; height:38px; border:3px solid white; border-bottom:none; background:rgba(255,255,255,0.08);"></div>
            <div style="width:150px; height:150px; background:rgba(255,255,255,0.06); border:3.5px solid white; clip-path:polygon(32% 0, 68% 0, 100% 100%, 0 100%); position:relative;">
                <div style="position:absolute; inset:0; clip-path:polygon(32% 0, 42% 0, 22% 100%, 8% 100%); background:rgba(255,255,255,0.22);"></div>
            </div>
        </div><div style="color:white; font-weight:bold; margin-top:5px;">Conical Flask</div>
    </div>
    <div style="text-align:center; flex:1;">
        <svg width="160" height="230" viewBox="0 0 160 230">
            <path d="M20 25 L130 25 L155 35 L155 50 L140 50 L140 195 Q140 220 115 220 L45 220 Q20 220 20 195 Z" fill="black" stroke="white" stroke-width="6" stroke-linejoin="round"/>
            <line x1="125" y1="70" x2="140" y2="70" stroke="white" stroke-width="4"/><line x1="125" y1="90" x2="140" y2="90" stroke="white" stroke-width="4"/><line x1="125" y1="110" x2="140" y2="110" stroke="white" stroke-width="4"/><line x1="125" y1="130" x2="140" y2="130" stroke="white" stroke-width="4"/><line x1="125" y1="150" x2="140" y2="150" stroke="white" stroke-width="4"/><line x1="125" y1="170" x2="140" y2="170" stroke="white" stroke-width="4"/>
        </svg><div style="color:white; font-weight:bold; margin-top:5px;">Beaker</div>
    </div>
    </div><div style="text-align:center; color:white; background:#102a3a; padding:8px; border-radius:10px; margin-top:8px;"><b>Pick Lab Equipment</b></div>"""

def get_viva(exp):
    eid, title, typ, correct_color, correct_status, correct_prop, sample_prop, q, opts, correct, expl, wrong_map = exp
    wrong1 = list(wrong_map.keys())[0] if wrong_map else "Water"
    return [
        (f"Q1. In {title}, what do you observe after adding {correct_prop} to {sample_prop}?", [correct_status, "No change", "Black colour", "Solution becomes colourless"], correct_status, expl),
        (f"Q2. What is the correct reagent to test {sample_prop} in this experiment?", [correct_prop, wrong1, "Distilled Water", "Common Salt"], correct_prop, f"Correct reagent for {sample_prop} is {correct_prop}. {expl}"),
        (f"Q3. {q}", opts, correct, expl),
        (f"Q4. If you add {wrong1} instead of {correct_prop} to {sample_prop}, what happens?", [list(wrong_map[wrong1])[1] if wrong1 in wrong_map else "No reaction", correct_status, "Same observation as correct reagent", "Explosion"], list(wrong_map[wrong1])[1] if wrong1 in wrong_map else "No reaction", f"{wrong1} does NOT give correct result. {expl}"),
        (f"Q5. Why do we do this experiment - {title}?", [f"To confirm / identify {sample_prop}", "To make soap", "To clean test tube", "To heat water"], f"To confirm / identify {sample_prop}", f"This test confirms presence of {sample_prop}. Observation: {correct_status}. {expl}"),
    ]

EXP_1PUC = [
    ("1", "Salt Analysis - NaCl", "salt", "#29b6f6", "White AgCl PPT Formed!", "🧴 AgNO3", "🧪 NaCl Sample", "After adding AgNO3 to NaCl, what ppt forms?", ["White AgCl ppt", "Yellow ppt", "No ppt", "Black ppt"], "White AgCl ppt", "AgNO3 + Cl- → AgCl White ppt.", {"🧴 BaCl2": ("#e3f2fd", "No PPT - BaCl2 + NaCl = No reaction.", "none"), "🧴 Dil HCl": ("#e3f2fd", "No change - HCl + NaCl = No reaction.", "none"), "🧴 NaOH": ("#e3f2fd", "No PPT - NaOH + NaCl = No reaction.", "none"), "🧴 KI": ("#e3f2fd", "No PPT - KI + NaCl = No reaction.", "none"), "🔥 Bunsen Burner": ("#e3f2fd", "No change on heating.", "gas")}),
    ("2", "Salt Analysis - CuSO4", "salt", "#03a9f4", "White BaSO4 PPT Formed!", "🧴 BaCl2", "🧪 CuSO4 Sample", "CuSO4 + BaCl2 gives?", ["White BaSO4 ppt", "Red ppt", "No change", "Green gas"], "White BaSO4 ppt", "BaCl2 + SO4 → BaSO4 White ppt.", {"🧴 AgNO3": ("#29b6f6", "No PPT - AgNO3 + CuSO4 = No reaction.", "none"), "🧴 NaOH": ("#1565c0", "Blue Cu(OH)2 PPT - CuSO4 + NaOH → Cu(OH)2 Blue ppt.", "ppt"), "🧴 Dil HCl": ("#29b6f6", "No PPT - HCl + CuSO4 = No reaction.", "none"), "🧴 KI": ("#a1887f", "Brownish ppt - CuSO4 + KI → CuI + I2 Brown.", "ppt")}),
    ("3", "Salt Analysis - CaCO3", "salt", "#ffee58", "CO2 Gas - Brisk Effervescence!", "🧴 Dil HCl", "🧪 CaCO3 Sample", "CaCO3 + Dil HCl gives?", ["CO2 - Lime water milky", "H2 pop", "No gas", "Brown gas"], "CO2 - Lime water milky", "CaCO3 + HCl → CO2.", {"🧴 NaOH": ("#f5f5f5", "No gas - NaOH + CaCO3 = No reaction.", "none"), "🧴 AgNO3": ("#f5f5f5", "No gas - AgNO3 + CaCO3 = Slight white ppt, but NO CO2.", "ppt"), "🧴 BaCl2": ("#ffffff", "White BaCO3 ppt - BaCl2 + CaCO3 → BaCO3 White ppt, but NO gas.", "ppt"), "🧴 KI": ("#f5f5f5", "No gas, No ppt - KI + CaCO3 = No reaction.", "none")}),
    ("4", "Salt Analysis - NH4Cl", "salt", "#9e9e9e", "NH3 Pungent Gas Released!", "🧴 NaOH", "🧪 NH4Cl Sample", "NH4Cl + NaOH on heating gives?", ["NH3 pungent gas", "O2", "Cl2", "CO2"], "NH3 pungent gas", "NH4+ + NaOH → NH3.", {"🧴 Dil HCl": ("#eeeeee", "No gas - HCl + NH4Cl = No reaction.", "none"), "🧴 AgNO3": ("#ffffff", "White AgCl PPT - AgNO3 + NH4Cl → AgCl White ppt.", "ppt"), "🧴 BaCl2": ("#eeeeee", "No reaction - BaCl2 + NH4Cl = No ppt, no gas.", "none"), "🧴 KI": ("#eeeeee", "No gas - KI + NH4Cl = No reaction.", "none")}),
    ("5", "Salt Analysis - Na2CO3", "salt", "#ffeb3b", "Brisk CO2 Effervescence!", "🧴 Dil HCl", "🧪 Na2CO3 Sample", "Na2CO3 + Acid gives?", ["Brisk CO2 effervescence", "No reaction", "Yellow ppt", "Pop sound"], "Brisk CO2 effervescence", "CO3 + Acid → CO2.", {"🧴 NaOH": ("#ffffff", "No gas - NaOH + Na2CO3 = No reaction.", "none"), "🧴 AgNO3": ("#fff8e1", "White Ag2CO3 PPT - AgNO3 + Na2CO3 → Ag2CO3 White ppt. NO gas.", "ppt"), "🧴 BaCl2": ("#ffffff", "White BaCO3 PPT - BaCl2 + Na2CO3 → BaCO3 White ppt. NO gas.", "ppt"), "🧴 KI": ("#ffffff", "No gas, No ppt - KI + Na2CO3 = No reaction.", "none")}),
    ("6", "Salt Analysis - KCl", "flame", "#ce93d8", "Lilac Flame - K+ Confirmed!", "🥢 Platinum Wire", "🧪 KCl Sample", "KCl flame test colour?", ["Lilac", "Yellow", "Green", "Red"], "Lilac", "K+ = Lilac.", {"🧴 Conc HCl": ("#263238", "Wire cleaned only - No flame colour yet.", "none"), "🔥 Bunsen Burner": ("#ce93d8", "Lilac Flame - KCl in flame gives Lilac.", "flame"), "👓 Blue Glass": ("#ce93d8", "Lilac through Blue Glass.", "none")}),
    ("7", "Acid-Base - HCl + Blue Litmus", "acid", "#ef9a9a", "Blue Litmus → RED - Acid!", "🧻 Blue Litmus", "🧪 HCl Sample", "HCl (pH 1) + Blue Litmus → ?", ["Blue → Red", "Stays Blue", "Turns Pink", "Turns Green"], "Blue → Red", "Acid turns blue litmus red.", {"🧻 Red Litmus": ("#ef9a9a", "Red Litmus stays RED - No change.", "none"), "🩸 Phenolphthalein": ("#ffffff", "Colorless - Phenolphthalein is colorless in acid.", "none"), "🩸 Methyl Orange": ("#ff7043", "RED - Methyl Orange turns Red in acid.", "none"), "🟡 Turmeric": ("#ffeb3b", "Stays YELLOW - No change in acid.", "none"), "📄 pH Paper": ("#ef9a9a", "pH Paper turns RED - pH 1.", "none")}),
    ("8", "Acid-Base - NaOH + Red Litmus", "acid", "#90caf9", "Red Litmus → BLUE - Base!", "🧻 Red Litmus", "🧪 NaOH Sample", "NaOH (pH 13) + Red Litmus → ?", ["Red → Blue", "Stays Red", "Turns Yellow", "No change"], "Red → Blue", "Base turns red litmus blue.", {"🧻 Blue Litmus": ("#90caf9", "Blue Litmus stays BLUE - No change.", "none"), "🩸 Phenolphthalein": ("#f48fb1", "PINK - Phenolphthalein turns Pink in base.", "none"), "🩸 Methyl Orange": ("#ffeb3b", "YELLOW - Methyl Orange turns Yellow in base.", "none"), "🟡 Turmeric": ("#b71c1c", "Reddish-Brown - Turmeric turns Reddish-Brown in base.", "none"), "📄 pH Paper": ("#1a237e", "pH Paper turns DARK BLUE - pH 13.", "none")}),
    ("9", "Acid-Base - NaOH + Phenolphthalein", "acid", "#f48fb1", "PINK - Base Confirmed!", "🩸 Phenolphthalein", "🧪 NaOH Sample", "NaOH + Phenolphthalein → ?", ["Pink", "Colorless", "Yellow", "Red"], "Pink", "Phenolphthalein pink in base.", {"🧻 Blue Litmus": ("#90caf9", "Stays BLUE - No pink.", "none"), "🧻 Red Litmus": ("#90caf9", "Red → BLUE - Not Pink.", "none"), "🩸 Methyl Orange": ("#ffeb3b", "YELLOW - Not Pink.", "none"), "🟡 Turmeric": ("#b71c1c", "Reddish-Brown - Not Pink.", "none"), "📄 pH Paper": ("#1a237e", "Dark Blue - pH 13, not Pink.", "none")}),
    ("10", "Acid-Base - HCl + Methyl Orange", "acid", "#ff7043", "RED - Acid Confirmed!", "🩸 Methyl Orange", "🧪 HCl Sample", "HCl + Methyl Orange → ?", ["Red", "Yellow", "Pink", "Blue"], "Red", "Methyl Orange red in acid.", {"🩸 Phenolphthalein": ("#ffffff", "Colorless - No colour in acid.", "none"), "🧻 Red Litmus": ("#ef9a9a", "Stays RED - No change.", "none"), "🧻 Blue Litmus": ("#ef9a9a", "Blue → RED - Also proves acid.", "none"), "🟡 Turmeric": ("#ffeb3b", "Stays YELLOW - No change.", "none"), "📄 pH Paper": ("#ef9a9a", "pH Paper RED - pH 1.", "none")}),
    ("11", "Acid-Base - Baking Soda + Turmeric", "acid", "#b71c1c", "Reddish Brown - Base!", "🟡 Turmeric", "🧪 Baking Soda Sample", "Baking Soda (Base) + Turmeric → ?", ["Yellow → Reddish Brown", "Stays Yellow", "Turns Blue", "Turns Pink"], "Yellow → Reddish Brown", "Turmeric reddish-brown in base.", {"📄 pH Paper": ("#a5d6a7", "pH Paper turns GREEN - pH ~8.", "none"), "🧻 Red Litmus": ("#90caf9", "Red → BLUE - Not Reddish-Brown.", "none"), "🩸 Phenolphthalein": ("#f48fb1", "Light PINK - Not Reddish-Brown.", "none"), "🩸 Methyl Orange": ("#ffeb3b", "YELLOW - Stays Yellow.", "none")}),
    ("12", "Acid-Base - Vinegar pH Test", "acid", "#ff7043", "pH 4 - Weak Acid!", "📄 pH Paper", "🧪 Vinegar Sample", "Vinegar pH is?", ["pH 4 - Weak Acid", "pH 13 - Base", "pH 7 - Neutral", "pH 1 - Strong Acid"], "pH 4 - Weak Acid", "Vinegar weak acid pH ~4.", {"🧻 Blue Litmus": ("#ef9a9a", "Blue → RED - Proves acid, but not pH 4.", "none"), "🧻 Red Litmus": ("#ef9a9a", "Stays RED - No change.", "none"), "🩸 Phenolphthalein": ("#ffffff", "Colorless - No pH value.", "none"), "🩸 Methyl Orange": ("#ff7043", "RED / ORANGE - Not exact pH 4.", "none"), "🟡 Turmeric": ("#ffeb3b", "Stays YELLOW - No change.", "none")}),
    ("13", "Flame Test - Sodium", "flame", "#ffeb3b", "Golden Yellow Flame!", "🔥 Bunsen Burner", "🧪 Sodium Sample", "Sodium flame colour?", ["Golden Yellow", "Lilac", "Green", "Brick Red"], "Golden Yellow", "Na+ = Golden Yellow.", {"🥢 Platinum Wire":
