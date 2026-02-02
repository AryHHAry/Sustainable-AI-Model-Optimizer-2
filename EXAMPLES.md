# 📚 Contoh Penggunaan - Sustainable AI Model Optimizer

## 🎯 Example 1: Optimize BERT-base untuk Production

### Scenario
Anda memiliki BERT-base model (110M parameters) yang digunakan untuk sentiment analysis. Model ini berjalan di cloud server dan dikonsumsi oleh 10,000 requests/day.

### Input Configuration
```
User: John Doe
Model Type: PyTorch
Hardware: GPU
Model Parameters: 110M
Training Time: 10 hours
Inference Time: 0.5s per batch
Carbon Intensity: 0.5 kgCO2/kWh (Indonesia)
PUE: 1.5

Goals:
- Energy Reduction Target: 30%
- Max Accuracy Loss: 3%
```

### Optimization Strategy
```
✅ Pruning: 25%
✅ Quantization: INT8
❌ Knowledge Distillation: No
❌ Quantum Sim: No
```

### Results
```
BEFORE:
- Energy: 15.0 kWh
- Carbon: 7.5 kgCO2
- Accuracy: 92.5%
- Model Size: 440 MB

AFTER:
- Energy: 9.8 kWh (34.7% reduction) ✅
- Carbon: 4.9 kgCO2 (34.7% reduction) ✅
- Accuracy: 91.1% (1.5% loss) ✅
- Model Size: 110 MB (75% reduction)
- ESG Score: 87.3/100 (Grade A)

ANNUAL IMPACT:
- Energy Saved: 3,577 kWh/year
- Carbon Avoided: 1,788.5 kgCO2/year
- Cost Savings: ~$536/year (at $0.15/kWh)
```

### Recommendations Applied
1. ✅ Deploy optimized model to production
2. ✅ Setup A/B testing (90% optimized, 10% original)
3. ✅ Monitor accuracy metrics daily
4. ✅ Track carbon savings with CodeCarbon
5. ✅ Document ESG improvements for reporting

### Outcome
- ✅ Successfully deployed to production
- ✅ No user complaints about quality
- ✅ Infrastructure cost reduced by 30%
- ✅ ESG report shows positive impact

---

## 🎯 Example 2: Edge Device Deployment (Mobile App)

### Scenario
Startup ingin deploy image classification model ke mobile app untuk real-time object detection. Model harus ringan dan fast.

### Input Configuration
```
User: Sarah Tech
Model Type: PyTorch
Hardware: Edge Device
Model Parameters: 25M (Custom CNN)
Training Time: 5 hours
Inference Time: 0.2s per image
Carbon Intensity: 0.5 kgCO2/kWh

Goals:
- Energy Reduction Target: 50%
- Max Accuracy Loss: 5%
- Target Model Size: < 30 MB
```

### Optimization Strategy (Aggressive)
```
✅ Pruning: 50%
✅ Quantization: INT8
✅ Knowledge Distillation: Yes (student model)
❌ Quantum Sim: No
```

### Results
```
BEFORE:
- Energy: 6.25 kWh
- Carbon: 3.13 kgCO2
- Accuracy: 88.0%
- Model Size: 100 MB
- Inference Time: 200ms

AFTER:
- Energy: 2.5 kWh (60% reduction) ✅
- Carbon: 1.25 kgCO2 (60% reduction) ✅
- Accuracy: 84.2% (4.3% loss) ✅
- Model Size: 25 MB (75% reduction) ✅
- Inference Time: 50ms (4x faster) 🚀
- ESG Score: 82.1/100 (Grade A)
```

### Deployment Success
- ✅ Model size under 30 MB target
- ✅ Inference < 100ms on mobile
- ✅ Battery life improved (less computation)
- ✅ User satisfaction maintained
- ✅ 60% energy reduction achieved

---

## 🎯 Example 3: Large Language Model (LLM) Optimization

### Scenario
Research team training GPT-2 scale model (1.5B parameters) untuk bahasa Indonesia. Training sangat mahal dan menghasilkan carbon footprint besar.

### Input Configuration
```
User: Research Lab Indonesia
Model Type: PyTorch
Hardware: Cloud (Multi-GPU)
Model Parameters: 1500M
Training Time: 500 hours
Inference Time: 2.0s per batch
Carbon Intensity: 0.5 kgCO2/kWh

Goals:
- Energy Reduction Target: 40%
- Max Accuracy Loss: 3%
```

### Optimization Strategy
```
✅ Pruning: 35%
✅ Quantization: INT8
❌ Knowledge Distillation: No (too large)
✅ Quantum Sim: Yes (experimental)
```

### Results
```
BEFORE:
- Energy: 6,250 kWh
- Carbon: 3,125 kgCO2
- Perplexity: 15.2 (lower is better)
- Model Size: 6 GB

AFTER:
- Energy: 3,437.5 kWh (45% reduction) ✅
- Carbon: 1,718.75 kgCO2 (45% reduction) ✅
- Perplexity: 15.8 (3.9% increase, acceptable) ✅
- Model Size: 1.5 GB (75% reduction)
- ESG Score: 84.7/100 (Grade A)

COST IMPACT:
- Energy Cost Saved: ~$421/training run
- Carbon Offset Cost Avoided: ~$140 (at $0.10/kgCO2)
- Total Savings: ~$561 per training run
```

### Research Impact
- ✅ Can train more iterations with same budget
- ✅ Democratize access (smaller model = less resources)
- ✅ Publish results: "Sustainable LLM for Indonesian Language"
- ✅ ESG grant approved based on carbon reduction

---

## 🎯 Example 4: Multi-Model Portfolio Analysis

### Scenario
Tech company dengan 10 production models ingin audit carbon footprint untuk ESG reporting ke investors.

### Input Configuration
```
Company: TechCorp Indonesia
Models:
1. Recommendation Engine (300M params)
2. Fraud Detection (150M params)
3. Chatbot (110M params)
4. Image Recognition (50M params)
5. Sentiment Analysis (110M params)
... (5 more models)

Analysis Period: Q4 2026
```

### Aggregate Results
```
PORTFOLIO BEFORE OPTIMIZATION:
- Total Energy: 45,000 kWh/quarter
- Total Carbon: 22,500 kgCO2/quarter
- Total Cost: $6,750/quarter

PORTFOLIO AFTER OPTIMIZATION:
- Total Energy: 27,000 kWh/quarter (40% reduction)
- Total Carbon: 13,500 kgCO2/quarter (40% reduction)
- Total Cost: $4,050/quarter
- Average ESG Score: 83.5/100

ANNUAL IMPACT:
- Energy Saved: 72,000 kWh/year
- Carbon Avoided: 36,000 kgCO2/year
- Cost Savings: $10,800/year
- Equivalent to: Planting 1,636 trees 🌳
```

### ESG Report Highlights
```
✅ 40% reduction in AI infrastructure carbon footprint
✅ Exceeded internal sustainability goals (target: 30%)
✅ Aligned with Indonesia Green Computing Standards
✅ Published transparency report
✅ Received ESG rating upgrade
```

---

## 🎯 Example 5: Real-Time Scenario Simulation

### Use Case: What-If Analysis untuk Budget Planning

```
Baseline Model: BERT-base
Question: "Berapa pruning rate optimal untuk balance 35% energy saving dengan max 2% accuracy loss?"

Simulation Results:
┌─────────────┬────────┬────────┬────────────┐
│ Pruning (%) │ Energy │ Carbon │ Accuracy   │
├─────────────┼────────┼────────┼────────────┤
│ 0%          │ 15 kWh │ 7.5 kg │ 92.5%      │
│ 20%         │ 12 kWh │ 6.0 kg │ 91.7%      │
│ 30%         │ 10 kWh │ 5.0 kg │ 91.1% ✅   │
│ 40%         │ 8.4 kWh│ 4.2 kg │ 90.4%      │
│ 50%         │ 7.2 kWh│ 3.6 kg │ 89.6%      │
└─────────────┴────────┴────────┴────────────┘

OPTIMAL: 30% pruning
- Achieves 33% energy reduction (close to 35% target)
- Only 1.5% accuracy loss (within 2% constraint)
- ESG Score: 87/100
```

---

## 🎯 Example 6: Quantum Hybrid Experimental

### Scenario
Research project exploring quantum computing untuk AI optimization.

### Configuration
```
User: Quantum AI Lab
Model Type: Hybrid (Quantum-enabled)
Hardware: Cloud + Quantum Simulator
Model Parameters: 50M
Quantum Backend: Qiskit (IBM)

Optimization:
✅ Pruning: 25%
✅ Quantization: INT8
✅ Quantum Sim: Yes (efficiency boost 15%)
```

### Results
```
CLASSICAL ONLY:
- Energy: 8.0 kWh
- Carbon: 4.0 kgCO2
- Accuracy: 90.0%

QUANTUM HYBRID:
- Energy: 6.4 kWh (20% additional reduction) 🚀
- Carbon: 3.2 kgCO2
- Accuracy: 90.8% (0.8% improvement) 🎯
- ESG Score: 91.2/100 (Grade A+)

Novel Contribution:
✅ Quantum circuits reduce parameter count 15%
✅ Improved optimization landscape exploration
✅ Better generalization
✅ Published paper: "Quantum-Enhanced Sustainable AI"
```

---

## 📊 Comparison Table: All Examples

```
┌────────────────────┬───────────┬────────────┬──────────┬─────────────┐
│ Use Case           │ Energy ↓  │ Carbon ↓   │ Acc Loss │ ESG Score   │
├────────────────────┼───────────┼────────────┼──────────┼─────────────┤
│ BERT Production    │ 34.7%     │ 34.7%      │ 1.5%     │ 87.3 (A)    │
│ Mobile Edge        │ 60.0%     │ 60.0%      │ 4.3%     │ 82.1 (A)    │
│ LLM Research       │ 45.0%     │ 45.0%      │ 3.9%     │ 84.7 (A)    │
│ Portfolio Audit    │ 40.0%     │ 40.0%      │ 2.1%     │ 83.5 (A)    │
│ Quantum Hybrid     │ 55.0%     │ 55.0%      │ -0.8% ✨ │ 91.2 (A+)   │
└────────────────────┴───────────┴────────────┴──────────┴─────────────┘

✨ = Accuracy improved!
```

---

## 💡 Key Takeaways dari Examples

### 1. Different Use Cases = Different Strategies
- **Production**: Balance (30% pruning + quantization)
- **Edge**: Aggressive (50% pruning + distillation)
- **Research**: Experimental (quantum hybrid)

### 2. Always Validate in Real World
- A/B testing critical
- Monitor metrics continuously
- Iterate based on feedback

### 3. ESG Impact is Real
- 40%+ energy reduction achievable
- Significant cost savings
- Positive environmental impact

### 4. Trade-offs are Acceptable
- 1-3% accuracy loss often negligible
- Users typically don't notice
- Benefits outweigh costs

### 5. Documentation is Key
- Export reports for compliance
- Track improvements over time
- Share successes with stakeholders

---

## 🚀 Try It Yourself!

1. Start dengan Example 1 (BERT-base)
2. Experiment dengan different configurations
3. Compare results
4. Apply learnings ke your own models

**Happy Optimizing! 🌱**
