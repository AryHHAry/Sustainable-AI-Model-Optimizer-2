# ⚡ Quick Start - Sustainable AI Model Optimizer

## 🚀 5 Menit Setup & Running

### Step 1: Install Dependencies (1 menit)

```bash
# Pastikan Python 3.8+ terinstall
python --version

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Jalankan Aplikasi (30 detik)

```bash
streamlit run app.py
```

**Output**:
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

### Step 3: Buka Browser (10 detik)

```
http://localhost:8501
```

### Step 4: Quick Demo (3 menit)

1. **Tab Konfigurasi**:
   - Nama: Ary HH (atau nama Anda)
   - Model Type: PyTorch
   - Hardware: GPU
   - Target: 30% energy reduction
   - ✅ Klik "Next" (bawah)

2. **Tab Analisis Model**:
   - ✅ Centang "Gunakan sample model (BERT-base)"
   - ✅ Centang "Gunakan dummy dataset"
   - Model Parameters: 110M (default)
   - Training Time: 10 hours (default)
   - 🚀 Klik "Mulai Analisis Model"

3. **Tab Optimasi**:
   - ✅ Enable Pruning (30%)
   - ✅ Enable Quantization
   - ❌ Knowledge Distillation (optional)
   - ❌ Quantum Sim (optional)
   - ⚡ Klik "Jalankan Optimasi"

4. **Tab Hasil**:
   - Lihat summary & visualisasi
   - 📥 Download PDF/Excel/CSV
   - ✅ Done!

---

## 📊 Expected Results (BERT-base Demo)

```
BEFORE:
✖ Energy: 15.0 kWh
✖ Carbon: 7.5 kgCO2
✖ Accuracy: 92.5%

AFTER:
✅ Energy: 9.8 kWh (34.7% reduction)
✅ Carbon: 4.9 kgCO2 (34.7% reduction)
✅ Accuracy: 91.1% (1.5% loss)
✅ ESG Score: 87.3/100 (Grade A)

SAVINGS:
💰 Annual Energy: 3,577 kWh/year
🌍 Annual Carbon: 1,788 kgCO2/year
💵 Cost Savings: ~$536/year
```

---

## 🎯 Next Steps

### 1. Try Your Own Model
- Upload .pth or .h5 file
- Adjust parameters
- Compare results

### 2. Experiment with Configurations
- Different pruning rates (10-70%)
- Enable/disable optimizations
- Try quantum simulation

### 3. Export Reports
- PDF untuk presentation
- Excel untuk analysis
- CSV untuk tracking

### 4. Integrate with Workflow
- Add to CI/CD pipeline
- Track improvements over time
- ESG reporting

---

## 🆘 Troubleshooting

### ❌ Error: "ModuleNotFoundError"
```bash
# Solution: Install missing package
pip install streamlit pandas matplotlib
```

### ❌ Error: "Address already in use"
```bash
# Solution: Use different port
streamlit run app.py --server.port 8502
```

### ❌ Error: "Cannot connect"
```bash
# Solution: Check firewall
# Allow port 8501
```

---

## 📚 Learn More

- **Full Guide**: `docs/USAGE_GUIDE.md`
- **Examples**: `docs/EXAMPLES.md`
- **Deployment**: `docs/DEPLOYMENT.md`
- **FAQ**: `docs/FAQ.md`

---

## 📧 Support

**Email**: aryhharyanto@proton.me  
**Subject**: [Quick Start Help]

---

**Ready to optimize? Let's go! 🌱🚀**
