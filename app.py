import streamlit as st
import time
import random

st.set_page_config(page_title="ChemMaster - Chemistry Game", page_icon="⚛️", layout="wide")

if "points" not in st.session_state: st.session_state.points = 0
if "coins" not in st.session_state: st.session_state.coins = 0
if "lives" not in st.session_state: st.session_state.lives = 3
if "level" not in st.session_state: st.session_state.level = 1
if "streak" not in st.session_state: st.session_state.streak = 0
if "molecules_made" not in st.session_state: st.session_state.molecules_made = []
if "mode" not in st.session_state: st.session_state.mode = "home"
if "battle" not in st.session_state: st.session_state.battle = None
if "build" not in st.session_state: st.session_state.build = []

def rank(p):
    if p>=2000: return "🏆 CHEM MASTER"
    if p>=1000: return "🧪 CHEM WARRIOR"
    if p>=400: return "⚗️ ELEMENT HUNTER"
    return "👶 NEW ATOM"

st.markdown("""
<div style="background:linear-gradient(90deg,#6a1b9a,#0b3d91);color:white;padding:16px;border-radius:14px;text-align:center">
<h1 style="margin:0;color:white">⚛️ ChemMaster</h1>
<p style="margin:4px;color:white">Element Battle • Molecule Builder • Reaction Rush - Only Chemistry!</p>
</div>
""", unsafe_allow_html=True)

c1,c2,c3,c4 = st.columns(4)
c1.metric("⭐ Points", st.session_state.points)
c2.metric("🪙 Coins", st.session_state.coins)
c3.metric("❤️ Lives", "❤️"*st.session_state.lives if st.session_state.lives>0 else "💀")
c4.metric("🏅 Rank", rank(st.session_state.points))
st.progress(min(st.session_state.points/2000,1.0))
st.caption(f"🔥 Streak: {st.session_state.streak} | 🧬 Molecules Made: {len(st.session_state.molecules_made)}")

if st.session_state.lives<=0:
    st.error("💀 GAME OVER! No Lives Left")
    if st.button("🔄 Restart Game"):
        st.session_state.points=0; st.session_state.coins=0; st.session_state.lives=3; st.session_state.streak=0; st.session_state.molecules_made=[]; st.session_state.mode="home"; st.rerun()
    st.stop()

if st.session_state.mode=="home":
    st.markdown("### 🎮 Choose Your Game Mode")
    col1,col2,col3 = st.columns(3)
    with col1:
        st.markdown("#### ⚔️ Mode 1: Element Battle")
        st.markdown("Your Element vs Enemy Element. Who wins?")
        if st.button("▶️ Play Battle", use_container_width=True, type="primary"):
            st.session_state.mode="battle"; st.rerun()
    with col2:
        st.markdown("#### 🧬 Mode 2: Molecule Builder")
        st.markdown("Combine atoms to make Water, CO2, Salt...")
        if st.button("▶️ Build Molecules", use_container_width=True, type="primary"):
            st.session_state.mode="builder"; st.rerun()
    with col3:
        st.markdown("#### ⏱️ Mode 3: Reaction Rush")
        st.markdown("10 Questions in 60 Seconds. Fastest wins!")
        if st.button("▶️ Start Rush", use_container_width=True, type="primary"):
            st.session_state.mode="rush"; st.session_state.rush_q=0; st.session_state.rush_score=0; st.session_state.rush_start=time.time(); st.rerun()
    st.markdown("---")
    st.markdown("### 🏆 Leaderboard")
    st.table({"Player":["You","Aarav","Priya","Rahul"],"Points":[st.session_state.points,1250,890,450]})
    st.info("💡 Tip: Molecule Builder gives most points. Battle gives coins. Rush gives streak bonus.")
    st.stop()

if st.button("⬅️ Back to Home"):
    st.session_state.mode="home"; st.session_state.battle=None; st.rerun()

if st.session_state.mode=="battle":
    ELEMENTS = [
        {"name":"Sodium","sym":"Na","type":"Metal","power":65,"color":"#ffeb3b","emoji":"🟡"},
        {"name":"Chlorine","sym":"Cl","type":"Non-Metal","power":70,"color":"#a5d6a7","emoji":"🟢"},
        {"name":"Oxygen","sym":"O","type":"Non-Metal","power":80,"color":"#ef9a9a","emoji":"🔴"},
        {"name":"Iron","sym":"Fe","type":"Metal","power":75,"color":"#ffcc80","emoji":"🟠"},
        {"name":"Carbon","sym":"C","type":"Non-Metal","power":60,"color":"#bdbdbd","emoji":"⚫"},
        {"name":"Calcium","sym":"Ca","type":"Metal","power":72,"color":"#ffab91","emoji":"🟠"},
        {"name":"Hydrogen","sym":"H","type":"Non-Metal","power":55,"color":"#e3f2fd","emoji":"⚪"},
        {"name":"Copper","sym":"Cu","type":"Metal","power":78,"color":"#ff8a65","emoji":"🟤"},
    ]
    if st.session_state.battle is None:
        you = random.choice(ELEMENTS)
        enemy = random.choice([e for e in ELEMENTS if e!=you])
        st.session_state.battle = {"you":you,"enemy":enemy}
    b = st.session_state.battle
    st.markdown(f"### ⚔️ Element Battle - Level {st.session_state.level}")
    c1,c2,c3 = st.columns([2,1,2])
    with c1:
        st.markdown(f'<div style="background:{b["you"]["color"]};padding:18px;border-radius:14px;text-align:center;border:3px solid #333;color:black"><h2 style="color:black">{b["you"]["emoji"]} {b["you"]["name"]}</h2><h1 style="color:black">{b["you"]["sym"]}</h1><p style="color:black">{b["you"]["type"]} | Power: {b["you"]["power"]}</p><p style="color:black"><b>YOUR CARD</b></p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown("<h1 style='text-align:center;margin-top:60px;color:black'>VS</h1>", unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div style="background:{b["enemy"]["color"]};padding:18px;border-radius:14px;text-align:center;border:3px solid #333;color:black"><h2 style="color:black">{b["enemy"]["emoji"]} {b["enemy"]["name"]}</h2><h1 style="color:black">{b["enemy"]["sym"]}</h1><p style="color:black">{b["enemy"]["type"]} | Power: ???</p><p style="color:black"><b>ENEMY CARD</b></p></div>', unsafe_allow_html=True)
    st.markdown("**Choose Your Attack:**")
    if st.button("🔥 Attack - Use Power", use_container_width=True):
        win = b["you"]["power"] >= b["enemy"]["power"]
        if win:
            st.session_state.points+=100; st.session_state.coins+=10; st.session_state.streak+=1
            st.success(f"🎉 YOU WIN! {b['you']['name']} ({b['you']['power']}) beats {b['enemy']['name']} ({b['enemy']['power']}) +100 Points +10 Coins")
        else:
            st.session_state.lives-=1; st.session_state.streak=0
            st.error(f"💥 YOU LOSE! {b['enemy']['name']} ({b['enemy']['power']}) beats you ({b['you']['power']}) -1 Life")
        st.session_state.battle=None
    if st.button("🎲 New Enemy", use_container_width=True):
        st.session_state.battle=None; st.rerun()

elif st.session_state.mode=="builder":
    MOLECULES = [
        {"name":"Water","formula":"H2O","atoms":["H","H","O"],"hint":"2 Hydrogen + 1 Oxygen","points":100},
        {"name":"Carbon Dioxide","formula":"CO2","atoms":["C","O","O"],"hint":"1 Carbon + 2 Oxygen","points":120},
        {"name":"Salt","formula":"NaCl","atoms":["Na","Cl"],"hint":"Sodium + Chlorine","points":120},
        {"name":"Ammonia","formula":"NH3","atoms":["N","H","H","H"],"hint":"1 Nitrogen + 3 Hydrogen","points":150},
        {"name":"Methane","formula":"CH4","atoms":["C","H","H","H","H"],"hint":"1 Carbon + 4 Hydrogen","points":180},
    ]
    st.markdown("### 🧬 Molecule Builder")
    remaining = [m for m in MOLECULES if m["name"] not in st.session_state.molecules_made]
    if not remaining:
        st.success("🏆 You built ALL molecules! You are CHEM MASTER!")
        if st.button("Play Again"):
            st.session_state.molecules_made=[]; st.rerun()
        st.stop()
    target = remaining[0]
    st.markdown(f"**Target: {target['name']} ({target['formula']})**")
    st.info(f"Hint: {target['hint']} | Reward: +{target['points']} Points")
    st.markdown(f"**Your Build:** {' + '.join(st.session_state.build) if st.session_state.build else 'Empty - Tap atoms below'}")
    cols = st.columns(6)
    for i, at in enumerate(["H","O","C","N","Na","Cl"]):
        with cols[i]:
            if st.button(at, key=f"atom_{at}", use_container_width=True):
                st.session_state.build.append(at); st.rerun()
    if st.button("🔄 Clear"):
        st.session_state.build=[]; st.rerun()
    if st.button("✅ Check Molecule", type="primary", use_container_width=True):
        if sorted(st.session_state.build)==sorted(target["atoms"]):
            st.balloons()
            st.session_state.points+=target["points"]; st.session_state.coins+=15; st.session_state.streak+=1
            st.session_state.molecules_made.append(target["name"])
            st.success(f"🎉 CORRECT! You made {target['name']} ({target['formula']}) +{target['points']} Points!")
            st.session_state.build=[]
        else:
            st.session_state.lives-=1; st.session_state.streak=0
            st.error(f"❌ Wrong! Hint: {target['hint']} -1 Life")
            st.session_state.build=[]

elif st.session_state.mode=="rush":
    QUESTIONS = [
        {"q":"What is formula of Water?","opts":["H2O","CO2","NaCl","O2"],"ans":"H2O"},
        {"q":"NaCl is commonly known as?","opts":["Salt","Sugar","Water","Acid"],"ans":"Salt"},
        {"q":"What gas do plants absorb?","opts":["CO2","O2","H2","N2"],"ans":"CO2"},
        {"q":"Symbol of Iron?","opts":["Fe","Ir","I","In"],"ans":"Fe"},
        {"q":"H2 + O2 -> ?","opts":["H2O","CO2","NaCl","HCl"],"ans":"H2O"},
        {"q":"pH of Neutral solution?","opts":["7","1","13","0"],"ans":"7"},
        {"q":"Which is Acid?","opts":["HCl","NaOH","NaCl","Water"],"ans":"HCl"},
        {"q":"Which is Metal?","opts":["Na","O","Cl","N"],"ans":"Na"},
        {"q":"Formula of CO2?","opts":["CO2","CO","C2O","O2"],"ans":"CO2"},
        {"q":"Rusting is due to?","opts":["Oxygen + Water","Sunlight","Cold","Salt only"],"ans":"Oxygen + Water"},
    ]
    idx = st.session_state.rush_q
    elapsed = int(time.time()-st.session_state.rush_start)
    left = max(0, 60-elapsed)
    st.markdown(f"### ⏱️ Reaction Rush - Q {idx+1}/10 | Time Left: {left}s | Score: {st.session_state.rush_score}")
    st.progress(left/60)
    if idx>=10 or left==0:
        st.success(f"🏁 Rush Finished! Score: {st.session_state.rush_score}/10")
        bonus = st.session_state.rush_score*20
        st.session_state.points+=bonus
        st.success(f"+{bonus} Points Added!")
        if st.button("Play Rush Again"):
            st.session_state.mode="home"; st.rerun()
        st.stop()
    q = QUESTIONS[idx]
    st.markdown(f"**{q['q']}**")
    for opt in q["opts"]:
        if st.button(opt, key=f"rush_{idx}_{opt}", use_container_width=True):
            if opt==q["ans"]:
                st.session_state.rush_score+=1; st.session_state.streak+=1
                st.success("✅ Correct! +1")
            else:
                st.session_state.streak=0
                st.error(f"❌ Wrong! Correct: {q['ans']}")
            st.session_state.rush_q+=1
            st.rerun()
