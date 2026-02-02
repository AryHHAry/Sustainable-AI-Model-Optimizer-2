# 📁 Project Structure - Sustainable AI Model Optimizer

## Directory Layout

```
sustainable-ai-optimizer/
│
├── 📄 app.py                        # Main Streamlit application
├── 🧮 optimizer_engine.py           # Core calculation & optimization logic
├── 📊 visualization.py              # Charts & graphs generation
├── 📑 report_generator.py           # PDF/Excel/CSV report export
├── 🧪 test_app.py                   # Unit tests
├── 📋 requirements.txt              # Python dependencies
├── 🚫 .gitignore                    # Git ignore rules
│
├── 📖 README.md                     # Main documentation
├── ⚡ QUICKSTART.md                 # 5-minute quick start guide
├── 📜 LICENSE                       # Proprietary license
│
├── .streamlit/
│   └── config.toml                  # Streamlit configuration
│
└── docs/
    ├── 📘 USAGE_GUIDE.md            # Detailed usage instructions
    ├── 📚 EXAMPLES.md               # Real-world examples
    ├── 🚀 DEPLOYMENT.md             # Deployment guide
    └── ❓ FAQ.md                    # Frequently asked questions
```

---

## 📄 File Descriptions

### Core Application Files

#### `app.py` (36 KB)
**Main Streamlit web application**
- User interface & navigation
- 4 main tabs: Configuration, Analysis, Optimization, Results
- Multi-language support (Indonesia/English)
- Session state management
- File upload handling
- Report export functionality

**Key Components**:
- Header & navigation
- Configuration form
- Model analysis interface
- Optimization controls
- Results dashboard
- Export buttons

---

#### `optimizer_engine.py` (17 KB)
**Core calculation & optimization engine**

**Functions**:
- `calculate_energy_consumption()` - Energy calculation
- `calculate_carbon_footprint()` - Carbon estimation
- `calculate_efficiency_saving()` - Savings percentage
- `apply_pruning()` - Model pruning simulation
- `apply_quantization()` - Quantization effects
- `apply_quantum_sim()` - Quantum hybrid simulation
- `calculate_esg_score()` - ESG scoring
- `optimize_compression_strategy()` - PuLP optimization
- `generate_recommendations()` - Actionable suggestions

**Based on**:
- Hugging Face EcoLogits methodology
- PyTorch pruning techniques
- Research papers (2023-2026)

---

#### `visualization.py` (16 KB)
**Chart & graph generation**

**Functions**:
- `plot_energy_accuracy_comparison()` - Before/after bar charts
- `plot_carbon_distribution()` - Pie charts
- `plot_benchmark_comparison()` - Multi-model comparison
- `plot_scenario_simulation()` - What-if line charts
- `plot_esg_score_gauge()` - Gauge meter
- `plot_training_inference_breakdown()` - Breakdown charts
- `plot_confidence_intervals()` - Error bars
- `create_comparison_heatmap()` - Heatmaps

**Libraries**: Matplotlib, Seaborn

---

#### `report_generator.py` (18 KB)
**Report generation & export**

**Functions**:
- `generate_pdf_report()` - Professional PDF with ESG scoring
- `generate_excel_report()` - Multi-sheet workbook
- `generate_csv_report()` - Raw data export

**Features**:
- ESG compliance reporting
- Detailed metrics breakdown
- Recommendations section
- Professional formatting
- Export-ready documents

**Libraries**: FPDF, Pandas, OpenPyXL

---

### Testing & Quality

#### `test_app.py` (9 KB)
**Unit tests for all functions**

**Test Coverage**:
- Energy calculations
- Carbon footprint
- Optimization algorithms
- ESG scoring
- Edge cases & boundaries
- Integration tests

**Run tests**:
```bash
pytest test_app.py -v
```

---

### Configuration Files

#### `requirements.txt` (222 bytes)
**Python dependencies**
```
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
seaborn>=0.12.0
openpyxl>=3.1.0
fpdf>=1.7.2
Pillow>=10.0.0
torch>=2.0.0
transformers>=4.30.0
qiskit>=0.43.0
codecarbon>=2.3.0
PuLP>=2.7.0
scikit-learn>=1.3.0
```

#### `.streamlit/config.toml` (180 bytes)
**Streamlit configuration**
- Theme colors (purple gradient)
- Server settings
- Upload limits (200 MB)
- Browser settings

#### `.gitignore` (426 bytes)
**Git ignore rules**
- Python artifacts
- Virtual environments
- IDE files
- Data files
- Reports

---

### Documentation

#### `README.md` (7 KB)
**Main project documentation**
- Project overview
- Features list
- Installation guide
- Usage examples
- Formula & methodology
- Vision & goals
- License info
- Contact details

#### `QUICKSTART.md` (2 KB)
**5-minute quick start**
- Fast setup (3 commands)
- Demo walkthrough
- Expected results
- Basic troubleshooting

#### `LICENSE` (4 KB)
**Proprietary software license**
- Ownership & copyright
- Usage restrictions
- Non-open-source terms
- Disclaimer & liability
- Contact information

---

### Extended Documentation (docs/)

#### `USAGE_GUIDE.md` (9 KB)
**Comprehensive usage guide**
- Step-by-step workflows
- Detailed features explanation
- Advanced use cases
- Best practices
- Troubleshooting tips

#### `EXAMPLES.md` (10 KB)
**Real-world examples**
- BERT optimization
- Edge device deployment
- LLM optimization
- Multi-model portfolio
- Quantum hybrid experiments
- Comparison tables

#### `DEPLOYMENT.md` (11 KB)
**Deployment options**
- Local development
- Streamlit Cloud
- Docker containers
- AWS/GCP/Azure
- Heroku
- Security best practices
- Monitoring & CI/CD
- Scaling strategies

#### `FAQ.md` (11 KB)
**Frequently asked questions**
- Technical questions
- Business questions
- ESG & sustainability
- Security & privacy
- Features & roadmap
- Troubleshooting
- Legal & licensing

---

## 🔄 Data Flow

```
User Input (app.py)
    ↓
Configuration → Session State
    ↓
Model Analysis (optimizer_engine.py)
    ↓
Optimization Algorithms
    ↓
Results Calculation
    ↓
Visualization (visualization.py)
    ↓
Report Generation (report_generator.py)
    ↓
Export (PDF/Excel/CSV)
```

---

## 🧩 Dependencies Graph

```
app.py
├── optimizer_engine.py
├── visualization.py
└── report_generator.py

optimizer_engine.py
├── numpy
├── torch (optional)
└── PuLP (optional)

visualization.py
├── matplotlib
├── seaborn
└── numpy

report_generator.py
├── pandas
├── fpdf
└── openpyxl
```

---

## 📊 File Sizes

| File | Size | Lines | Description |
|------|------|-------|-------------|
| app.py | 36 KB | ~900 | Main application |
| optimizer_engine.py | 17 KB | ~500 | Core logic |
| visualization.py | 16 KB | ~450 | Charts |
| report_generator.py | 18 KB | ~550 | Reports |
| test_app.py | 9 KB | ~350 | Tests |
| README.md | 7 KB | ~300 | Docs |
| **TOTAL** | **103 KB** | **~3,050** | **All code** |

---

## 🎯 Key Features by File

### app.py
✅ Multi-language UI  
✅ Session management  
✅ File uploads  
✅ Interactive forms  
✅ Real-time updates  

### optimizer_engine.py
✅ Energy calculations  
✅ Carbon footprint  
✅ ESG scoring  
✅ Optimization algorithms  
✅ Recommendations  

### visualization.py
✅ Bar charts  
✅ Pie charts  
✅ Line graphs  
✅ Heatmaps  
✅ Gauges  

### report_generator.py
✅ PDF generation  
✅ Excel export  
✅ CSV export  
✅ Professional formatting  
✅ ESG compliance  

---

## 🔧 Customization Points

Want to customize? Focus on:

1. **UI/UX** → `app.py` (CSS styles)
2. **Calculations** → `optimizer_engine.py` (formulas)
3. **Visualizations** → `visualization.py` (chart types)
4. **Reports** → `report_generator.py` (format/content)

---

## 📝 Code Standards

- **Python Style**: PEP 8
- **Docstrings**: Google style
- **Type Hints**: Partial (for key functions)
- **Comments**: Extensive (especially for complex logic)
- **Testing**: Pytest framework
- **Linting**: Flake8 compatible

---

## 🚀 Quick Commands

```bash
# Run app
streamlit run app.py

# Run tests
pytest test_app.py

# Install deps
pip install -r requirements.txt

# Check structure
tree -L 2

# Count lines
wc -l *.py
```

---

**Navigate with confidence! 📁✨**
