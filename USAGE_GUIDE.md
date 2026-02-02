# 📘 Panduan Penggunaan Detail - Sustainable AI Model Optimizer

## 🎯 Quick Start Guide

### Langkah 1: Setup & Installation

```bash
# Clone/download project
cd sustainable-ai-optimizer

# Install dependencies
pip install -r requirements.txt

# Jalankan aplikasi
streamlit run app.py
```

### Langkah 2: Akses Aplikasi
Buka browser di `http://localhost:8501`

---

## 📋 Workflow Lengkap

### STEP 1: Konfigurasi Umum (Tab 1)

1. **User Information**
   - Masukkan nama developer/user Anda
   - Pilih tanggal analisis (default: hari ini)

2. **Model Configuration**
   - **Model Type**: 
     - PyTorch (untuk .pth files)
     - TensorFlow (untuk .h5 files)
     - Hybrid (untuk quantum-enabled models)
   
3. **Hardware Simulation**
   - GPU: High-performance training/inference
   - CPU: Low-power deployment
   - Cloud: Multi-GPU distributed
   - Edge Device: IoT/mobile deployment

4. **Carbon Factors**
   - Carbon Intensity: Default Indonesia = 0.5 kgCO2/kWh
   - PUE Factor: Default data center = 1.5

5. **Efficiency Goals**
   - Energy Reduction Target: 10-70% (default: 30%)
   - Max Accuracy Loss: 1-15% (default: 5%)

**💡 Tips**: 
- Gunakan default values untuk quick analysis
- Adjust carbon intensity sesuai region Anda
- Set realistic targets berdasarkan model size

---

### STEP 2: Analisis Model (Tab 2)

1. **Upload Model File** (Optional)
   - Format: .pth, .h5, .pkl, .onnx
   - Max size: 200 MB
   - Atau centang "Gunakan sample model (BERT-base)" untuk demo

2. **Upload Dataset Sample** (Optional)
   - Format: .csv, .json
   - Untuk evaluasi accuracy
   - Atau centang "Gunakan dummy dataset"

3. **Model Parameters**
   - Jumlah parameters (Millions): e.g., 110 untuk BERT-base
   - Training time (hours): estimasi waktu training
   - Inference time per batch (seconds): estimasi inference

4. **Target Environment**
   - Cloud Server: High-capacity deployment
   - Edge Device: Low-latency, low-power
   - Mobile: Ultra-lightweight
   - Hybrid: Mixed deployment

5. **Klik "🚀 Mulai Analisis Model"**

**Hasil Analisis Original**:
- Energy Consumption (kWh)
- Carbon Footprint (kgCO2)
- Model Accuracy (%)
- Total Parameters

**💡 Tips**:
- Untuk model besar (>1B params), gunakan estimasi konservatif
- Training time bisa diestimasi dari logs training sebelumnya
- Inference time sangat tergantung batch size

---

### STEP 3: Optimasi & Benchmark (Tab 3)

1. **Pilih Strategi Optimasi**

   a. **Pruning** ✂️
   - Enable/disable pruning
   - Set pruning rate: 10-70%
   - **Effect**: 
     - Energy ↓: ~60% efektif per pruning rate
     - Accuracy ↓: ~15% per pruning rate
   - **Recommendation**: Start dengan 20-30%

   b. **Quantization** 📦
   - Enable INT8 quantization
   - **Effect**:
     - Energy ↓: ~25%
     - Model size ↓: ~75% (FP32 → INT8)
     - Accuracy ↓: ~1.5%
   - **Recommendation**: Almost always enable untuk production

   c. **Knowledge Distillation** 🎓
   - Enable untuk transfer knowledge
   - **Effect**:
     - Energy ↓: ~15%
     - Accuracy ↓: ~2%
   - **Use case**: When deploying to edge/mobile

   d. **Quantum Simulation** ⚛️
   - Enable untuk hybrid quantum
   - Set efficiency boost: 5-25%
   - **Effect**:
     - Energy ↓: Additional 10-15%
     - Accuracy ↑: Slight improvement ~1%
   - **Note**: Experimental, requires Qiskit

2. **Klik "⚡ Jalankan Optimasi"**

**Hasil Optimasi**:
- Energy Saving (%)
- Carbon Reduction (kgCO2)
- ESG Score (/100)
- Accuracy setelah optimasi

3. **Visualisasi**
   - **Energy vs Accuracy**: Perbandingan before/after
   - **Carbon Distribution**: Breakdown carbon footprint
   - **Benchmark**: Compare original vs optimized vs quantum

4. **Rekomendasi Actionable**
   - Teknik optimasi yang disarankan
   - Implementation details
   - Impact assessment

**💡 Tips**:
- Balance antara energy saving dan accuracy loss
- Test multiple configurations untuk find sweet spot
- Consider deployment target (cloud vs edge)

---

### STEP 4: Hasil & Export (Tab 4)

1. **Review Summary**
   - Tabel perbandingan lengkap
   - All metrics side-by-side

2. **What-If Scenario Simulation**
   - Adjust sliders untuk:
     - Pruning Rate
     - Hardware type
     - Carbon Intensity
   - Lihat real-time impact pada:
     - Energy consumption
     - Carbon footprint
     - Yearly projections

3. **Export Reports**
   
   a. **PDF Report** 📄
   - ESG compliance report
   - Professional formatting
   - Suitable untuk stakeholder presentation
   - Contains:
     - Executive summary
     - Detailed metrics
     - Recommendations
     - ESG scoring breakdown

   b. **Excel Report** 📊
   - Multi-sheet workbook
   - Sheets:
     - Summary
     - Configuration
     - Savings
     - Recommendations
     - ESG Compliance
   - Suitable untuk detailed analysis

   c. **CSV Data** 📋
   - Raw data export
   - Single file dengan semua metrics
   - Suitable untuk:
     - Data analysis dengan Python/R
     - Integration dengan tools lain
     - Tracking multiple models

4. **API & Integration Hooks**
   - View sample API structure
   - Future integration endpoints
   - Planned features

**💡 Tips**:
- Export semua format untuk comprehensive documentation
- Use CSV untuk tracking progress over time
- PDF untuk ESG reporting ke management

---

## 🎨 Fitur-Fitur Lanjutan

### 1. Multi-Language Support
- Switch antara Indonesia 🇮🇩 dan English 🇬🇧
- Di sidebar bagian atas

### 2. Accessibility Features
- ARIA labels untuk screen readers
- Keyboard navigation support
- High contrast mode compatible

### 3. Mobile Responsive
- Optimized untuk tablet & mobile
- Touch-friendly interface
- Collapsible sections

### 4. Caching & Performance
- Streamlit @st.cache_data untuk fast reload
- Efficient computation
- Minimal memory footprint

---

## 📊 Interpretasi Hasil

### Energy Saving
- **< 20%**: Minimal optimization, consider more aggressive techniques
- **20-40%**: Good balance, production-ready
- **> 40%**: Excellent, but verify accuracy impact
- **> 60%**: Outstanding, may require accuracy validation

### Carbon Reduction
- **< 10 kgCO2**: Small model, low impact
- **10-100 kgCO2**: Medium model, significant potential
- **> 100 kgCO2**: Large model, critical for ESG
- **Annual**: Multiply by 365 untuk yearly impact

### ESG Score
- **90-100 (A+)**: Excellent, exceeds standards
- **80-89 (A)**: Very good, meets all requirements
- **70-79 (B)**: Good, minor improvements needed
- **60-69 (C)**: Acceptable, consider optimization
- **< 60 (D)**: Poor, requires immediate action

### Accuracy Loss
- **< 1%**: Negligible, safe for production
- **1-3%**: Minor, acceptable for most use cases
- **3-5%**: Moderate, validate with domain experts
- **> 5%**: Significant, consider reducing optimization

---

## ⚠️ Common Pitfalls & Solutions

### Problem 1: Accuracy Loss Too High
**Solution**:
- Reduce pruning rate
- Use structured pruning instead
- Apply pruning iteratively
- Try lottery ticket hypothesis
- Use quantization-aware training (QAT)

### Problem 2: Energy Target Not Met
**Solution**:
- Increase pruning rate
- Enable all optimization techniques
- Consider knowledge distillation
- Enable quantum simulation
- Optimize for edge deployment

### Problem 3: Model Size Still Large
**Solution**:
- Apply aggressive quantization (INT8 or even INT4)
- Combine pruning + quantization
- Consider distillation to smaller architecture
- Use hybrid approaches

### Problem 4: Inference Time Too Slow
**Solution**:
- Optimize for target hardware
- Use TensorRT/ONNX Runtime
- Apply graph optimizations
- Consider dynamic quantization

---

## 🔬 Advanced Use Cases

### Use Case 1: Production Deployment
```
Scenario: Deploy BERT model to production
Steps:
1. Baseline analysis (original model)
2. Apply pruning 30% + quantization
3. Validate accuracy on test set
4. A/B test in production
5. Monitor real-world performance
6. Iterate based on feedback
```

### Use Case 2: Edge Device Optimization
```
Scenario: Run CNN on IoT device
Steps:
1. Set target: Edge Device
2. Aggressive optimization (50% pruning)
3. INT8 quantization
4. Knowledge distillation
5. Test on actual hardware
6. Optimize inference time
```

### Use Case 3: ESG Reporting
```
Scenario: Generate ESG report untuk investors
Steps:
1. Analyze portfolio of models
2. Export PDF reports untuk each
3. Aggregate carbon savings
4. Present ESG scores
5. Show year-over-year improvement
6. Document compliance
```

---

## 🤝 Best Practices

### DO ✅
- Start dengan baseline analysis
- Test multiple configurations
- Validate accuracy on held-out data
- Document optimization decisions
- Monitor production performance
- Export reports untuk compliance
- Iterate based on results

### DON'T ❌
- Skip accuracy validation
- Apply extreme optimization without testing
- Ignore deployment target constraints
- Forget to A/B test in production
- Neglect real-world monitoring
- Over-optimize untuk marginal gains
- Ignore ethical implications

---

## 📞 Support & Feedback

Untuk pertanyaan, feedback, atau bug reports:

**Email**: aryhharyanto@proton.me  
**Subject**: [Sustainable AI Optimizer] Your Topic

---

**Happy Optimizing! 🌱🚀**

*Building sustainable AI for Indonesia and the world* 🇮🇩🌍
