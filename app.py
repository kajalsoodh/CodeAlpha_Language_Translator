import streamlit as st
from deep_translator import GoogleTranslator

# Page Configuration
st.set_page_config(page_title="AI Ultra Translator", page_icon="⚡", layout="centered")

# --- CUSTOM CSS FOR PREMIUM UI ---
st.markdown("""
    <style>
    /* Main Background and Font */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
        color: #f8fafc;
    }
    
    /* Header Container styling */
    .header-container {
        text-align: center;
        padding: 2rem 0rem;
        background: rgba(255, 255, 255, 0.03);
        border-radius: 16px;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    
    /* Main Title Styling */
    .main-title {
        font-family: 'Poppins', sans-serif;
        font-size: 2.5rem !important;
        font-weight: 800 !important;
        background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    /* Textarea & Selectbox Customization */
    .stTextArea textarea {
        background-color: rgba(15, 23, 42, 0.6) !important;
        color: #e2e8f0 !important;
        border: 1px solid rgba(129, 140, 248, 0.2) !important;
        border-radius: 12px !important;
        font-size: 1rem !important;
        transition: all 0.3s ease;
    }
    .stTextArea textarea:focus {
        border-color: #818cf8 !important;
        box-shadow: 0 0 10px rgba(129, 140, 248, 0.5) !important;
    }
    
    /* Beautiful Custom Output Box */
    .output-box {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.7) 0%, rgba(15, 23, 42, 0.8) 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 5px solid #38bdf8;
        font-size: 1.1rem;
        color: #f1f5f9;
        margin-top: 1rem;
        box-shadow: inset 0 2px 4px 0 rgba(0,0,0,0.06);
        line-height: 1.6;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER SECTION ---
st.markdown("""
    <div class="header-container">
        <h1 class="main-title">⚡ AI NEURAL TRANSLATOR</h1>
        <p style="color: #94a3b8; font-size: 1.1rem;">Experience seamless, high-fidelity language translation in real-time.</p>
    </div>
    """, unsafe_allow_html=True)

# Languages Dictionary
languages_dict = {
    'English': 'en', 'Hindi': 'hi', 'Spanish': 'es', 
    'French': 'fr', 'German': 'de', 'Arabic': 'ar', 
    'Japanese': 'ja', 'Russian': 'ru', 'Mandarin': 'zh-CN'
}

# --- INPUT SECTION ---
st.subheader("📝 Input Text")
# Fix: label string "" diya aur unique key di
source_text = st.text_area("", placeholder="Kuch bhi type karein ya paste karein yahan...", height=150, label_visibility="collapsed", key="input_text_area")

# --- SELECTION DROPDOWNS ---
st.write("") # Spacer
col1, col2 = st.columns(2)
with col1:
    st.caption("From (Source)")
    # Fix: label string "" aur unique key
    source_lang = st.selectbox("", ["🔄 Auto Detect"] + list(languages_dict.keys()), label_visibility="collapsed", key="src_lang_select")
with col2:
    st.caption("To (Target)")
    # Fix: label string "" aur unique key
    target_lang = st.selectbox("", list(languages_dict.keys()), index=1, label_visibility="collapsed", key="tgt_lang_select")

st.write("") # Spacer

# --- ACTION BUTTON ---
if st.button("✨ Translate Now", type="primary", use_container_width=True, key="translate_btn"):
    if not source_text.strip():
        st.toast("⚠️ Pehle text toh likho boss!", icon="❌")
    else:
        with st.spinner("🤖 Processing with AI..."):
            try:
                target_code = languages_dict[target_lang]
                
                if "Auto Detect" in source_lang:
                    translated = GoogleTranslator(source='auto', target=target_code).translate(source_text)
                else:
                    source_code = languages_dict[source_lang]
                    translated = GoogleTranslator(source=source_code, target=target_code).translate(source_text)
                
                # --- OUTPUT DISPLAY ---
                st.write("") 
                st.subheader("🎯 Translated Output")
                
                # Custom CSS styled output
                st.markdown(f'<div class="output-box">{translated}</div>', unsafe_allow_html=True)
                
                # One-click Copy assistant box
                st.write("")
                # Fix: label string "" aur unique key
                st.text_input("", value=translated, disabled=False, label_visibility="collapsed", key="copy_box_input")
                
            except Exception as e:
                st.error(f"Opps! Kuch gadbad ho gayi: {e}")