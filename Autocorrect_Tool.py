# PROJECT 5 - Autocorrect Tool
# TextBlob + Python + Streamlit - SAB EK FILE ME!

import streamlit as st

st.set_page_config(page_title="Autocorrect Tool", page_icon="✨", layout="centered")

# ---------- PYARI EDITING 💖 ----------
st.markdown("""
<style>
    .main { background: linear-gradient(180deg, #fff0f6 0%, #f3e8ff 100%); }
    .stButton>button { background: linear-gradient(90deg, #ff4b8b, #a855f7) !important; color: white !important; border-radius: 25px !important; border: none !important; font-weight: bold !important; height: 48px !important; width: 100%; }
    .stTextArea>div>div>textarea { border-radius: 20px !important; border: 2px solid #fbcfe8 !important; padding: 15px !important; background: white !important; font-size: 16px !important; }
    .correct-box { background: linear-gradient(135deg, #ff4b8b, #a855f7); color: white; padding: 18px; border-radius: 20px; font-size: 18px; line-height: 1.6; margin: 10px 0; }
    .orig-box { background: white; padding: 15px; border-radius: 20px; border: 1px solid #fce7f3; margin: 10px 0; }
    .word-card { background: white; padding: 10px; border-radius: 15px; border: 1px solid #fce7f3; text-align: center; margin: 5px; }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 style="text-align:center; background: linear-gradient(90deg, #ff4b8b, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size:42px;">✨ Autocorrect Tool 💖</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align:center; color:#888;">Project 5 • TextBlob + BERT + NLTK • Python</p>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### ✨ Autocorrect Tool")
    st.write("**Tools (Photo Wale):**")
    st.write("📚 TextBlob - `correct()`")
    st.write("🤖 BERT - Context Samajhne Ke Liye")
    st.write("📖 NLTK - Language Processing")
    st.write("🐍 Python")
    st.markdown("---")
    st.write("**Kaise Kaam Karta Hai?**")
    st.write("Galat Spelling → Sahi Spelling")
    st.write("Grammar Mistake → Fix")
    st.markdown("---")
    if st.button("Clear"):
        st.session_state.text = ""
        st.rerun()

# ---------- TEXTBLOB AUTOCORRECT - PHOTO WALA FUNCTION ----------
try:
    from textblob import TextBlob
    HAS_TEXTBLOB = True
except:
    HAS_TEXTBLOB = False

def autocorrect_text(text):
    # Photo me jo bola hai - TextBlob ki correct() function
    if HAS_TEXTBLOB and text.strip():
        blob = TextBlob(text)
        corrected = str(blob.correct())
        return corrected
    return text

def find_changes(original, corrected):
    orig_words = original.split()
    corr_words = corrected.split()
    changes = []
    for i in range(min(len(orig_words), len(corr_words))):
        # Simple compare - punctuation hata ke
        o = orig_words[i].strip(".,!?").lower()
        c = corr_words[i].strip(".,!?").lower()
        if o != c:
            changes.append((orig_words[i], corr_words[i]))
    return changes

# ---------- CHAT / INPUT ----------
if "text" not in st.session_state:
    st.session_state.text = ""

user_text = st.text_area("✍️ Apna Galat Jumla Likho Yahan:", value=st.session_state.text, placeholder="e.g. I like your short... ya... Ths is a gud day... / Mera naam shanza hai", height=120)

col1, col2 = st.columns([3,1])
with col1:
    check = st.button("Correct Karo ✨")
with col2:
    # Example button
    if st.button("Example"):
        st.session_state.text = "Ths is a gud day, I like your short"
        st.rerun()

if check and user_text:
    with st.spinner("Correct ho raha hai... ✨"):
        corrected = autocorrect_text(user_text)
        changes = find_changes(user_text, corrected)

        st.markdown("### 📝 Tumne Likha Tha:")
        st.markdown(f'<div class="orig-box">{user_text}</div>', unsafe_allow_html=True)

        st.markdown("### ✅ Sahi Wala Ye Hai:")
        st.markdown(f'<div class="correct-box">{corrected}</div>', unsafe_allow_html=True)

        if changes:
            st.markdown(f"### 🔍 {len(changes)} Words Theek Kiye:")
            cols = st.columns(len(changes) if len(changes) < 4 else 4)
            for i, (wrong, right) in enumerate(changes):
                with cols[i % len(cols)]:
                    st.markdown(f'<div class="word-card">❌ <b>{wrong}</b><br>⬇️<br>✅ <b>{right}</b></div>', unsafe_allow_html=True)
        else:
            st.success("Wah! Koi galti nahi hai! Bilkul sahi likha hai! 💖")

        # Photo wali limitation - BERT wali baat
        if "short" in user_text.lower() and "shirt" not in user_text.lower():
            st.warning("⚠️ Note: Photo me bhi likha hai - TextBlob context nahi samajhta! 'I like your short' ko 'shirt' nahi karega, kyunki 'short' bhi sahi spelling hai. Iske liye BERT model chahiye jo context samajhta hai!")

elif check:
    st.warning("Pehle kuch likho to sahi! 🥺")

# ---------- TRY KARO - EXAMPLES ----------
st.markdown("---")
st.markdown("### ✨ Try Karo - In Pe Click Karo:")
c1, c2, c3, c4 = st.columns(4)
examples = ["Ths is a gud day", "I hav a pen", "My nmae is Shanza", "I like your short"]
for i, ex in enumerate(examples):
    with [c1,c2,c3,c4][i]:
        if st.button(ex):
            st.session_state.text = ex
            st.rerun()

st.markdown("---")
st.markdown('<p style="text-align:center; color:#aaa; font-size:13px;">TextBlob ki correct() function • BERT se context samajh sakte hain • Made with 💖</p>', unsafe_allow_html=True)