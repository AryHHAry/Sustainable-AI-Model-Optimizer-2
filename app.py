"""
Sustainable AI Model Optimizer
Created by Ary HH (aryhharyanto@proton.me)
Untuk sustainable AI optimizer Indonesia

Tool untuk developers dan bisnis kecil yang optimize model AI 
untuk efisiensi energi, kurangi carbon footprint, dan compliance sustainable.
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from datetime import datetime
import io
import base64
from pathlib import Path
import json
import warnings
warnings.filterwarnings('ignore')

# Konfigurasi halaman
st.set_page_config(
    page_title="Sustainable AI Model Optimizer",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS Custom untuk tampilan profesional
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=JetBrains+Mono:wght@400;600&display=swap');
    
    /* Global Styles */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        font-family: 'Outfit', sans-serif;
    }
    
    h1, h2, h3 {
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        color: #1a365d;
    }
    
    /* Header Styles */
    .header-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
    }
    
    .header-title {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .header-subtitle {
        color: #e0e7ff;
        font-size: 1.1rem;
        font-weight: 300;
    }
    
    /* Vision Box */
    .vision-box {
        background: linear-gradient(135deg, #2dd4bf 0%, #059669 100%);
        padding: 1.5rem;
        border-radius: 12px;
        color: white;
        margin: 1.5rem 0;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
    
    .vision-title {
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    /* Warning Box */
    .warning-box {
        background: #fef3c7;
        border-left: 5px solid #f59e0b;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        margin: 1.5rem 0;
    }
    
    .warning-title {
        color: #92400e;
        font-weight: 600;
        font-size: 1.1rem;
        margin-bottom: 0.3rem;
    }
    
    .warning-text {
        color: #78350f;
        font-size: 0.95rem;
    }
    
    /* Metric Cards */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        margin: 0.5rem 0;
        border-left: 4px solid #667eea;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
        font-family: 'JetBrains Mono', monospace;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Result Box */
    .result-box {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.1);
        margin: 1.5rem 0;
    }
    
    /* Success Box */
    .success-box {
        background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 5px solid #10b981;
        margin: 1rem 0;
    }
    
    /* Info Box */
    .info-box {
        background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%);
        padding: 1rem 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #3b82f6;
        margin: 1rem 0;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem 0;
        color: #64748b;
        font-size: 0.9rem;
        border-top: 1px solid #e2e8f0;
        margin-top: 3rem;
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 8px;
        padding: 0.6rem 2rem;
        font-weight: 600;
        border: none;
        box-shadow: 0 4px 10px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 15px rgba(102, 126, 234, 0.4);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: white;
        padding: 0.5rem;
        border-radius: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: linear-gradient(180deg, #f8fafc 0%, #e2e8f0 100%);
    }
    
    /* Code blocks */
    code {
        font-family: 'JetBrains Mono', monospace;
        background: #f1f5f9;
        padding: 0.2rem 0.4rem;
        border-radius: 4px;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# Import modul perhitungan
from optimizer_engine import (
    calculate_energy_consumption,
    calculate_carbon_footprint,
    calculate_efficiency_saving,
    calculate_accuracy_loss,
    apply_pruning,
    apply_quantization,
    apply_quantum_sim,
    calculate_esg_score,
    optimize_compression_strategy,
    generate_recommendations
)

from visualization import (
    plot_energy_accuracy_comparison,
    plot_carbon_distribution,
    plot_benchmark_comparison,
    plot_scenario_simulation
)

from report_generator import (
    generate_pdf_report,
    generate_excel_report,
    generate_csv_report
)

# Inisialisasi session state
if 'analysis_done' not in st.session_state:
    st.session_state.analysis_done = False
if 'results' not in st.session_state:
    st.session_state.results = {}

# Fungsi utilitas
def get_language():
    """Mendapatkan bahasa yang dipilih"""
    return st.session_state.get('language', 'id')

def translate(key):
    """Fungsi translasi sederhana"""
    translations = {
        'id': {
            'title': 'Sustainable AI Model Optimizer',
            'subtitle': 'Optimasi Model AI untuk Efisiensi Energi & Pengurangan Carbon Footprint',
            'vision_title': '🌍 Visi Project',
            'vision_text': 'Tools ini bertujuan membangun SaaS sustainable AI optimizer untuk Indonesia, membantu developers/bisnis kecil optimasi energy/carbon/compliance, align dengan quantum efficiency untuk AI humane di 2026.',
            'warning_title': '⚠️ Disclaimer Penting',
            'warning_text': 'Estimasi yang dihasilkan adalah perhitungan kasar berdasarkan model standar. Bukan pengganti audit sustainable profesional. Konsultasi dengan ahli direkomendasikan untuk implementasi production.',
            'config_section': '⚙️ Konfigurasi Analisis',
            'model_analysis': '🔍 Analisis Model',
            'optimization': '⚡ Optimasi & Benchmark',
            'results': '📊 Hasil & Rekomendasi',
            'analyze_button': '🚀 Mulai Analisis',
            'user_name': 'Nama Developer/User',
            'analysis_date': 'Tanggal Analisis',
            'model_type': 'Tipe Model',
            'hardware_sim': 'Hardware Simulasi',
            'carbon_intensity': 'Carbon Intensity (kgCO2/kWh)',
        },
        'en': {
            'title': 'Sustainable AI Model Optimizer',
            'subtitle': 'Optimize AI Models for Energy Efficiency & Carbon Footprint Reduction',
            'vision_title': '🌍 Project Vision',
            'vision_text': 'This tool aims to build a sustainable AI optimizer SaaS for Indonesia, helping developers/small businesses optimize energy/carbon/compliance, aligned with quantum efficiency for humane AI in 2026.',
            'warning_title': '⚠️ Important Disclaimer',
            'warning_text': 'Generated estimates are rough calculations based on standard models. Not a substitute for professional sustainable audit. Consultation with experts is recommended for production implementation.',
            'config_section': '⚙️ Analysis Configuration',
            'model_analysis': '🔍 Model Analysis',
            'optimization': '⚡ Optimization & Benchmark',
            'results': '📊 Results & Recommendations',
            'analyze_button': '🚀 Start Analysis',
            'user_name': 'Developer/User Name',
            'analysis_date': 'Analysis Date',
            'model_type': 'Model Type',
            'hardware_sim': 'Hardware Simulation',
            'carbon_intensity': 'Carbon Intensity (kgCO2/kWh)',
        }
    }
    lang = get_language()
    return translations[lang].get(key, key)

# Header
st.markdown("""
<div class="header-container">
    <div class="header-title">🌱 Sustainable AI Model Optimizer</div>
    <div class="header-subtitle">Optimasi Model AI untuk Efisiensi Energi & Pengurangan Carbon Footprint</div>
</div>
""", unsafe_allow_html=True)

# Sidebar - Language & Settings
with st.sidebar:
    st.markdown("### 🌐 Language / Bahasa")
    language = st.radio(
        "Select Language",
        ["🇮🇩 Indonesia", "🇬🇧 English"],
        index=0,
        label_visibility="collapsed"
    )
    st.session_state.language = 'id' if '🇮🇩' in language else 'en'
    
    st.markdown("---")
    st.markdown("### 📋 Quick Navigation")
    st.markdown("""
    - ⚙️ Konfigurasi
    - 🔍 Analisis Model
    - ⚡ Optimasi
    - 📊 Hasil & Export
    """)
    
    st.markdown("---")
    st.markdown("### 📚 Resources")
    st.markdown("""
    - [Hugging Face EcoLogits](https://huggingface.co/)
    - [Qiskit Quantum](https://qiskit.org/)
    - [Green Computing Standards](https://www.greenit.fr/)
    """)

# Vision Section
st.markdown(f"""
<div class="vision-box">
    <div class="vision-title">{translate('vision_title')}</div>
    <p>{translate('vision_text')}</p>
</div>
""", unsafe_allow_html=True)

# Warning Section
st.markdown(f"""
<div class="warning-box">
    <div class="warning-title">{translate('warning_title')}</div>
    <div class="warning-text">{translate('warning_text')}</div>
</div>
""", unsafe_allow_html=True)

# Main Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "⚙️ Konfigurasi" if get_language() == 'id' else "⚙️ Configuration",
    "🔍 Analisis Model" if get_language() == 'id' else "🔍 Model Analysis",
    "⚡ Optimasi & Benchmark" if get_language() == 'id' else "⚡ Optimization & Benchmark",
    "📊 Hasil & Export" if get_language() == 'id' else "📊 Results & Export"
])

# TAB 1: Konfigurasi
with tab1:
    st.markdown("### ⚙️ Konfigurasi Umum" if get_language() == 'id' else "### ⚙️ General Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        user_name = st.text_input(
            "👤 Nama Developer/User" if get_language() == 'id' else "👤 Developer/User Name",
            value="Ary HH",
            help="Masukkan nama Anda" if get_language() == 'id' else "Enter your name"
        )
        
        analysis_date = st.date_input(
            "📅 Tanggal Analisis" if get_language() == 'id' else "📅 Analysis Date",
            value=datetime.now(),
            help="Pilih tanggal analisis" if get_language() == 'id' else "Select analysis date"
        )
        
        model_type = st.selectbox(
            "🤖 Tipe Model" if get_language() == 'id' else "🤖 Model Type",
            ["PyTorch", "TensorFlow", "Hybrid (Quantum-enabled)"],
            help="Pilih framework model AI Anda" if get_language() == 'id' else "Select your AI model framework"
        )
    
    with col2:
        hardware_sim = st.selectbox(
            "💻 Hardware Simulasi" if get_language() == 'id' else "💻 Hardware Simulation",
            ["GPU", "CPU", "Cloud (Multi-GPU)", "Edge Device"],
            help="Pilih target hardware deployment" if get_language() == 'id' else "Select target hardware deployment"
        )
        
        carbon_intensity = st.number_input(
            "🌍 Carbon Intensity (kgCO2/kWh)",
            min_value=0.1,
            max_value=2.0,
            value=0.5,
            step=0.1,
            help="Indonesia grid default: 0.5 kgCO2/kWh"
        )
        
        pue_factor = st.number_input(
            "⚡ PUE (Power Usage Effectiveness)",
            min_value=1.0,
            max_value=3.0,
            value=1.5,
            step=0.1,
            help="Default data center: 1.5"
        )
    
    st.markdown("---")
    st.markdown("### 🎯 Efficiency Goals")
    
    col1, col2 = st.columns(2)
    with col1:
        energy_reduction_target = st.slider(
            "🔋 Target Pengurangan Energi (%)" if get_language() == 'id' else "🔋 Energy Reduction Target (%)",
            min_value=10,
            max_value=70,
            value=30,
            step=5
        )
    
    with col2:
        accuracy_loss_max = st.slider(
            "📉 Maksimal Accuracy Loss (%)" if get_language() == 'id' else "📉 Maximum Accuracy Loss (%)",
            min_value=1,
            max_value=15,
            value=5,
            step=1
        )
    
    # Simpan konfigurasi ke session state
    st.session_state.config = {
        'user_name': user_name,
        'analysis_date': analysis_date,
        'model_type': model_type,
        'hardware_sim': hardware_sim,
        'carbon_intensity': carbon_intensity,
        'pue_factor': pue_factor,
        'energy_reduction_target': energy_reduction_target,
        'accuracy_loss_max': accuracy_loss_max
    }

# TAB 2: Analisis Model
with tab2:
    st.markdown("### 🔍 Input Model AI" if get_language() == 'id' else "### 🔍 AI Model Input")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 📁 Upload Model File")
        model_file = st.file_uploader(
            "Upload model (.pth, .h5, .pkl)" if get_language() == 'id' else "Upload model (.pth, .h5, .pkl)",
            type=['pth', 'h5', 'pkl', 'onnx'],
            help="Upload file model AI Anda" if get_language() == 'id' else "Upload your AI model file"
        )
        
        if not model_file:
            st.info("💡 Atau gunakan contoh model untuk demo" if get_language() == 'id' else "💡 Or use sample model for demo")
            use_sample = st.checkbox("Gunakan sample model (BERT-base)" if get_language() == 'id' else "Use sample model (BERT-base)")
            if use_sample:
                st.success("✅ Menggunakan BERT-base PyTorch model (110M parameters)" if get_language() == 'id' else "✅ Using BERT-base PyTorch model (110M parameters)")
        
        st.markdown("#### 📊 Dataset Sample")
        data_file = st.file_uploader(
            "Upload data sample (.csv, .json)" if get_language() == 'id' else "Upload data sample (.csv, .json)",
            type=['csv', 'json'],
            help="Upload sample data untuk evaluasi" if get_language() == 'id' else "Upload sample data for evaluation"
        )
        
        if not data_file:
            use_dummy_data = st.checkbox("Gunakan dummy dataset" if get_language() == 'id' else "Use dummy dataset")
            if use_dummy_data:
                st.success("✅ Menggunakan dummy evaluation dataset (1000 samples)" if get_language() == 'id' else "✅ Using dummy evaluation dataset (1000 samples)")
    
    with col2:
        st.markdown("#### 🎯 Target Environment")
        target_env = st.selectbox(
            "Deployment Target",
            ["Cloud Server", "Edge Device (IoT)", "Mobile Device", "Hybrid Cloud-Edge"],
            help="Pilih target deployment model" if get_language() == 'id' else "Select model deployment target"
        )
        
        st.markdown("#### 📏 Model Parameters (Estimasi)")
        model_params = st.number_input(
            "Jumlah Parameters (Millions)" if get_language() == 'id' else "Number of Parameters (Millions)",
            min_value=1,
            max_value=10000,
            value=110,
            step=10,
            help="Contoh: BERT-base = 110M, GPT-2 = 1.5B" if get_language() == 'id' else "Example: BERT-base = 110M, GPT-2 = 1.5B"
        )
        
        training_time = st.number_input(
            "Estimasi Training Time (hours)" if get_language() == 'id' else "Estimated Training Time (hours)",
            min_value=0.1,
            max_value=1000.0,
            value=10.0,
            step=0.5
        )
        
        inference_time = st.number_input(
            "Estimasi Inference Time per batch (seconds)" if get_language() == 'id' else "Estimated Inference Time per batch (seconds)",
            min_value=0.01,
            max_value=100.0,
            value=0.5,
            step=0.01
        )
    
    st.markdown("---")
    
    # Tombol Analisis
    if st.button("🚀 Mulai Analisis Model" if get_language() == 'id' else "🚀 Start Model Analysis", type="primary", use_container_width=True):
        with st.spinner("🔄 Menganalisis model..." if get_language() == 'id' else "🔄 Analyzing model..."):
            # Simulasi analisis
            import time
            time.sleep(2)
            
            # Hitung metrics original model
            config = st.session_state.config
            
            # Energy consumption (original)
            power_consumption = 250 if config['hardware_sim'] == 'GPU' else 100  # Watts
            energy_original = calculate_energy_consumption(
                training_time * 3600,  # convert to seconds
                power_consumption,
                utilization=0.8,
                pue=config['pue_factor']
            )
            
            # Carbon footprint (original)
            carbon_original = calculate_carbon_footprint(
                energy_original,
                config['carbon_intensity']
            )
            
            # Accuracy original (dummy)
            accuracy_original = 92.5
            
            # Simpan hasil original
            st.session_state.original_metrics = {
                'energy': energy_original,
                'carbon': carbon_original,
                'accuracy': accuracy_original,
                'params': model_params,
                'training_time': training_time,
                'inference_time': inference_time
            }
            
            st.session_state.analysis_done = True
            st.success("✅ Analisis selesai! Lanjut ke tab Optimasi." if get_language() == 'id' else "✅ Analysis complete! Continue to Optimization tab.")
            
            # Tampilkan hasil analisis original
            st.markdown("### 📊 Hasil Analisis Model Original")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Energy Consumption</div>
                    <div class="metric-value">{energy_original:.2f}</div>
                    <div style="color: #64748b; font-size: 0.85rem;">kWh</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Carbon Footprint</div>
                    <div class="metric-value">{carbon_original:.2f}</div>
                    <div style="color: #64748b; font-size: 0.85rem;">kgCO2</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Accuracy</div>
                    <div class="metric-value">{accuracy_original:.1f}%</div>
                    <div style="color: #64748b; font-size: 0.85rem;">baseline</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Parameters</div>
                    <div class="metric-value">{model_params:.0f}M</div>
                    <div style="color: #64748b; font-size: 0.85rem;">total</div>
                </div>
                """, unsafe_allow_html=True)

# TAB 3: Optimasi & Benchmark
with tab3:
    if not st.session_state.analysis_done:
        st.warning("⚠️ Silakan lakukan analisis model terlebih dahulu di tab 'Analisis Model'" if get_language() == 'id' else "⚠️ Please complete model analysis in 'Model Analysis' tab first")
    else:
        st.markdown("### ⚡ Strategi Optimasi" if get_language() == 'id' else "### ⚡ Optimization Strategy")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🔧 Compression Techniques")
            
            enable_pruning = st.checkbox("✂️ Pruning (Sparsifikasi)", value=True)
            if enable_pruning:
                pruning_rate = st.slider("Pruning Rate (%)", 10, 70, 30, 5)
            else:
                pruning_rate = 0
            
            enable_quantization = st.checkbox("📦 Quantization (INT8)", value=True)
            quantization_bits = 8 if enable_quantization else 32
            
            enable_distillation = st.checkbox("🎓 Knowledge Distillation", value=False)
        
        with col2:
            st.markdown("#### 🔮 Quantum Simulation")
            
            enable_quantum = st.checkbox("⚛️ Enable Hybrid Quantum Sim", value=st.session_state.config['model_type'] == "Hybrid (Quantum-enabled)")
            
            if enable_quantum:
                st.info("💡 Qiskit dummy simulation untuk efficiency boost +10-15%")
                quantum_efficiency_boost = st.slider("Quantum Efficiency Boost (%)", 5, 25, 15, 5)
            else:
                quantum_efficiency_boost = 0
        
        st.markdown("---")
        
        # Tombol Optimize
        if st.button("⚡ Jalankan Optimasi" if get_language() == 'id' else "⚡ Run Optimization", type="primary", use_container_width=True):
            with st.spinner("🔄 Mengoptimasi model..." if get_language() == 'id' else "🔄 Optimizing model..."):
                import time
                time.sleep(2)
                
                original = st.session_state.original_metrics
                config = st.session_state.config
                
                # Apply optimizations
                energy_reduction = 0
                accuracy_loss_total = 0
                
                # Pruning effect
                if enable_pruning:
                    energy_reduction += pruning_rate * 0.6  # 60% efektif
                    accuracy_loss_total += pruning_rate * 0.15  # 15% accuracy loss per pruning
                
                # Quantization effect
                if enable_quantization:
                    energy_reduction += 20  # INT8 ~20% reduction
                    accuracy_loss_total += 1.5  # minimal loss
                
                # Distillation effect
                if enable_distillation:
                    energy_reduction += 15
                    accuracy_loss_total += 2
                
                # Quantum boost
                if enable_quantum:
                    energy_reduction += quantum_efficiency_boost
                    accuracy_loss_total -= 1  # slight improvement from quantum
                
                # Calculate optimized metrics
                energy_optimized = original['energy'] * (1 - energy_reduction/100)
                accuracy_optimized = original['accuracy'] * (1 - accuracy_loss_total/100)
                carbon_optimized = calculate_carbon_footprint(energy_optimized, config['carbon_intensity'])
                
                # Calculate savings
                energy_saving_pct = calculate_efficiency_saving(original['energy'], energy_optimized)
                carbon_saving_kg = original['carbon'] - carbon_optimized
                carbon_saving_pct = (carbon_saving_kg / original['carbon']) * 100
                
                # ESG Score
                esg_score = calculate_esg_score(
                    carbon_optimized,
                    accuracy_loss_total,
                    energy_saving_pct >= config['energy_reduction_target']
                )
                
                # Generate recommendations
                recommendations = generate_recommendations(
                    energy_saving_pct,
                    accuracy_loss_total,
                    config['energy_reduction_target'],
                    config['accuracy_loss_max'],
                    enable_pruning,
                    enable_quantization,
                    enable_quantum
                )
                
                # Save results
                st.session_state.optimized_metrics = {
                    'energy': energy_optimized,
                    'carbon': carbon_optimized,
                    'accuracy': accuracy_optimized,
                    'energy_saving_pct': energy_saving_pct,
                    'carbon_saving_kg': carbon_saving_kg,
                    'carbon_saving_pct': carbon_saving_pct,
                    'accuracy_loss': accuracy_loss_total,
                    'esg_score': esg_score,
                    'pruning_rate': pruning_rate,
                    'quantization': enable_quantization,
                    'quantum': enable_quantum,
                    'recommendations': recommendations
                }
                
                st.success("✅ Optimasi selesai!" if get_language() == 'id' else "✅ Optimization complete!")
                
                # Display results
                st.markdown("### 📊 Hasil Optimasi")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.markdown(f"""
                    <div class="success-box">
                        <h4 style="color: #059669; margin: 0;">🔋 Energy Saving</h4>
                        <div style="font-size: 2rem; font-weight: 700; color: #10b981; font-family: 'JetBrains Mono', monospace;">
                            {energy_saving_pct:.1f}%
                        </div>
                        <div style="color: #047857; font-size: 0.9rem;">
                            {original['energy']:.2f} → {energy_optimized:.2f} kWh
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    st.markdown(f"""
                    <div class="success-box">
                        <h4 style="color: #059669; margin: 0;">🌍 Carbon Reduction</h4>
                        <div style="font-size: 2rem; font-weight: 700; color: #10b981; font-family: 'JetBrains Mono', monospace;">
                            {carbon_saving_kg:.1f} kg
                        </div>
                        <div style="color: #047857; font-size: 0.9rem;">
                            Pengurangan {carbon_saving_pct:.1f}% CO2
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col3:
                    st.markdown(f"""
                    <div class="success-box">
                        <h4 style="color: #059669; margin: 0;">⭐ ESG Score</h4>
                        <div style="font-size: 2rem; font-weight: 700; color: #10b981; font-family: 'JetBrains Mono', monospace;">
                            {esg_score:.1f}/100
                        </div>
                        <div style="color: #047857; font-size: 0.9rem;">
                            Accuracy: {accuracy_optimized:.2f}%
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Visualization
                st.markdown("### 📈 Visualisasi Perbandingan")
                
                tab_viz1, tab_viz2, tab_viz3 = st.tabs(["📊 Energy vs Accuracy", "🥧 Carbon Distribution", "📊 Benchmark"])
                
                with tab_viz1:
                    fig1 = plot_energy_accuracy_comparison(
                        original['energy'], energy_optimized,
                        original['accuracy'], accuracy_optimized
                    )
                    st.pyplot(fig1)
                
                with tab_viz2:
                    fig2 = plot_carbon_distribution(
                        original['carbon'], carbon_optimized,
                        carbon_saving_kg
                    )
                    st.pyplot(fig2)
                
                with tab_viz3:
                    fig3 = plot_benchmark_comparison(
                        original['energy'], energy_optimized,
                        original['carbon'], carbon_optimized,
                        original['accuracy'], accuracy_optimized
                    )
                    st.pyplot(fig3)
                
                # Recommendations
                st.markdown("### 💡 Rekomendasi Actionable")
                
                for i, rec in enumerate(recommendations, 1):
                    st.markdown(f"""
                    <div class="info-box">
                        <strong>{i}. {rec['title']}</strong><br>
                        {rec['description']}<br>
                        <code>Impact: {rec['impact']}</code>
                    </div>
                    """, unsafe_allow_html=True)

# TAB 4: Hasil & Export
with tab4:
    if 'optimized_metrics' not in st.session_state:
        st.warning("⚠️ Silakan lakukan optimasi terlebih dahulu di tab 'Optimasi & Benchmark'" if get_language() == 'id' else "⚠️ Please complete optimization in 'Optimization & Benchmark' tab first")
    else:
        st.markdown("### 📊 Summary Hasil Akhir" if get_language() == 'id' else "### 📊 Final Results Summary")
        
        original = st.session_state.original_metrics
        optimized = st.session_state.optimized_metrics
        config = st.session_state.config
        
        # Summary Table
        summary_data = {
            'Metric': [
                'Energy Consumption (kWh)',
                'Carbon Footprint (kgCO2)',
                'Model Accuracy (%)',
                'ESG Score (/100)',
                'Energy Saving (%)',
                'Carbon Reduction (kg)',
            ],
            'Original': [
                f"{original['energy']:.2f}",
                f"{original['carbon']:.2f}",
                f"{original['accuracy']:.2f}",
                "-",
                "-",
                "-"
            ],
            'Optimized': [
                f"{optimized['energy']:.2f}",
                f"{optimized['carbon']:.2f}",
                f"{optimized['accuracy']:.2f}",
                f"{optimized['esg_score']:.1f}",
                f"{optimized['energy_saving_pct']:.1f}%",
                f"{optimized['carbon_saving_kg']:.2f}"
            ]
        }
        
        df_summary = pd.DataFrame(summary_data)
        st.dataframe(df_summary, use_container_width=True, hide_index=True)
        
        st.markdown("---")
        
        # Scenario Simulation
        st.markdown("### 🎮 What-If Scenario Simulation")
        
        st.info("💡 Ubah parameter di bawah untuk melihat dampak real-time terhadap savings")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            sim_pruning = st.slider("Simulation Pruning Rate (%)", 0, 70, 30, 5, key='sim_pruning')
        
        with col2:
            sim_hardware = st.selectbox("Simulation Hardware", ["GPU", "CPU", "Cloud"], key='sim_hw')
        
        with col3:
            sim_carbon = st.slider("Simulation Carbon Intensity", 0.1, 2.0, 0.5, 0.1, key='sim_carbon')
        
        # Calculate simulation
        sim_energy_reduction = sim_pruning * 0.6 + 20  # pruning + quantization
        sim_energy = original['energy'] * (1 - sim_energy_reduction/100)
        sim_carbon_total = calculate_carbon_footprint(sim_energy, sim_carbon)
        sim_saving = calculate_efficiency_saving(original['energy'], sim_energy)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Simulated Energy", f"{sim_energy:.2f} kWh", f"-{sim_saving:.1f}%")
        
        with col2:
            sim_carbon_saving = original['carbon'] - sim_carbon_total
            st.metric("Simulated Carbon", f"{sim_carbon_total:.2f} kgCO2", f"-{sim_carbon_saving:.2f} kg")
        
        with col3:
            st.metric("Yearly Carbon Save", f"{sim_carbon_saving * 365:.0f} kgCO2/year", "📉")
        
        # Scenario visualization
        fig_scenario = plot_scenario_simulation(
            [0, 20, 40, 60],
            [original['energy'] * (1 - x*0.6/100) for x in [0, 20, 40, 60]],
            [original['accuracy'] * (1 - x*0.15/100) for x in [0, 20, 40, 60]]
        )
        st.pyplot(fig_scenario)
        
        st.markdown("---")
        
        # Export Section
        st.markdown("### 📥 Export Hasil" if get_language() == 'id' else "### 📥 Export Results")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            try:
                pdf_data = generate_pdf_report(config, original, optimized)
                st.download_button(
                    label="📄 Download PDF Report",
                    data=pdf_data,
                    file_name=f"sustainable_ai_report_{config['user_name']}_{datetime.now().strftime('%Y%m%d')}.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
            except Exception as e:
                st.error(f"❌ Error generating PDF: {str(e)}")
        
        with col2:
            try:
                excel_data = generate_excel_report(config, original, optimized)
                st.download_button(
                    label="📊 Download Excel Report",
                    data=excel_data,
                    file_name=f"sustainable_ai_report_{config['user_name']}_{datetime.now().strftime('%Y%m%d')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )
            except Exception as e:
                st.error(f"❌ Error generating Excel: {str(e)}")
        
        with col3:
            try:
                csv_data = generate_csv_report(config, original, optimized)
                st.download_button(
                    label="📋 Download CSV Data",
                    data=csv_data,
                    file_name=f"sustainable_ai_data_{config['user_name']}_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
            except Exception as e:
                st.error(f"❌ Error generating CSV: {str(e)}")
        
        st.markdown("---")
        
        # Integration Hooks
        st.markdown("### 🔗 API & Integration Hooks (Future)")
        
        st.info("""
        **🚀 Fitur Integrasi yang Akan Datang:**
        - GitHub Actions: Auto-optimize on commit
        - AWS Greengrass: Cloud deployment simulation
        - Datadog: Real-time monitoring integration
        - Qiskit: Advanced quantum simulation
        - Hugging Face: Direct model loading from Hub
        """)
        
        with st.expander("📝 Sample API Endpoint Structure"):
            st.code("""
# POST /api/v1/optimize
{
  "model_file": "base64_encoded_model",
  "config": {
    "pruning_rate": 30,
    "quantization": true,
    "quantum_enabled": false
  },
  "target": {
    "energy_reduction": 30,
    "accuracy_loss_max": 5
  }
}

# Response
{
  "status": "success",
  "results": {
    "energy_saving": 35.2,
    "carbon_reduction": 123.5,
    "esg_score": 87.3,
    "optimized_model_url": "https://..."
  }
}
            """, language='json')

# Footer
st.markdown("""
<div class="footer">
    <p><strong>Created by Ary HH (aryhharyanto@proton.me)</strong></p>
    <p>Untuk sustainable AI optimizer Indonesia 🇮🇩</p>
    <p style="font-size: 0.8rem; color: #94a3b8; margin-top: 0.5rem;">
        © 2026 Sustainable AI Model Optimizer • Non-Open-Source Project • All Rights Reserved
    </p>
</div>
""", unsafe_allow_html=True)
