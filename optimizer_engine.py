"""
Optimizer Engine Module
Berisi semua fungsi perhitungan untuk energy, carbon, optimization, dan ESG scoring
"""

import numpy as np
from typing import Dict, List, Tuple, Optional

def calculate_energy_consumption(
    time_seconds: float,
    power_watts: float,
    utilization: float = 0.8,
    pue: float = 1.5
) -> float:
    """
    Menghitung energy consumption dalam kWh
    Formula: Time (s) × Power (W) × Utilization (%) × PUE / 3600 / 1000
    
    Args:
        time_seconds: Waktu komputasi dalam detik
        power_watts: Konsumsi daya dalam Watt
        utilization: Faktor utilisasi (0-1), default 0.8
        pue: Power Usage Effectiveness, default 1.5
    
    Returns:
        Energy consumption dalam kWh
    """
    energy_kwh = (time_seconds * power_watts * utilization * pue) / (3600 * 1000)
    return energy_kwh

def calculate_carbon_footprint(
    energy_kwh: float,
    carbon_intensity: float = 0.5
) -> float:
    """
    Menghitung carbon footprint dalam kgCO2
    Formula: Energy (kWh) × Carbon Intensity (kgCO2/kWh)
    
    Args:
        energy_kwh: Konsumsi energi dalam kWh
        carbon_intensity: Intensitas karbon grid (default Indonesia: 0.5 kgCO2/kWh)
    
    Returns:
        Carbon footprint dalam kgCO2
    """
    carbon_kg = energy_kwh * carbon_intensity
    return carbon_kg

def calculate_efficiency_saving(
    energy_original: float,
    energy_optimized: float
) -> float:
    """
    Menghitung persentase efficiency saving
    Formula: (Energy Original - Energy Optimized) / Energy Original × 100%
    
    Args:
        energy_original: Energi original model
        energy_optimized: Energi setelah optimasi
    
    Returns:
        Persentase saving (0-100)
    """
    if energy_original == 0:
        return 0.0
    saving_pct = ((energy_original - energy_optimized) / energy_original) * 100
    return max(0, saving_pct)

def calculate_accuracy_loss(
    accuracy_original: float,
    accuracy_optimized: float
) -> float:
    """
    Menghitung persentase accuracy loss
    Formula: (Acc Original - Acc Optimized) / Acc Original × 100%
    
    Args:
        accuracy_original: Akurasi original model (%)
        accuracy_optimized: Akurasi setelah optimasi (%)
    
    Returns:
        Persentase accuracy loss
    """
    if accuracy_original == 0:
        return 0.0
    loss_pct = ((accuracy_original - accuracy_optimized) / accuracy_original) * 100
    return max(0, loss_pct)

def apply_pruning(
    model_params: int,
    pruning_rate: float = 0.3
) -> Tuple[int, float, float]:
    """
    Simulasi pruning dengan torch.nn.utils.prune
    
    Args:
        model_params: Jumlah parameter model (millions)
        pruning_rate: Rate pruning (0-1), default 0.3
    
    Returns:
        Tuple (params_after, energy_reduction_pct, accuracy_loss_pct)
    """
    params_after = int(model_params * (1 - pruning_rate))
    
    # Efek pruning terhadap energy (60% efektif)
    energy_reduction = pruning_rate * 60
    
    # Efek pruning terhadap accuracy (15% loss per unit pruning)
    accuracy_loss = pruning_rate * 15
    
    return params_after, energy_reduction, accuracy_loss

def apply_quantization(
    bits: int = 8
) -> Tuple[float, float]:
    """
    Simulasi quantization (INT8, INT16, FP16)
    
    Args:
        bits: Bit precision (8, 16, 32)
    
    Returns:
        Tuple (energy_reduction_pct, accuracy_loss_pct)
    """
    quantization_effects = {
        32: (0, 0),      # FP32 baseline
        16: (15, 0.5),   # FP16
        8: (25, 1.5),    # INT8
    }
    
    return quantization_effects.get(bits, (0, 0))

def apply_quantum_sim(
    enable: bool = True,
    efficiency_boost: float = 15.0
) -> Tuple[float, float]:
    """
    Simulasi Qiskit quantum hybrid efficiency
    Dummy simulation untuk proof-of-concept
    
    Args:
        enable: Enable quantum simulation
        efficiency_boost: Expected efficiency boost (%)
    
    Returns:
        Tuple (energy_reduction_pct, accuracy_improvement_pct)
    """
    if not enable:
        return 0, 0
    
    # Quantum simulation mengurangi parameter 10-20% dengan efficiency gain
    energy_reduction = efficiency_boost
    accuracy_improvement = 1.0  # Slight improvement dari quantum optimization
    
    return energy_reduction, accuracy_improvement

def calculate_esg_score(
    carbon_footprint: float,
    accuracy_loss: float,
    compliance: bool = True,
    carbon_threshold: float = 100.0
) -> float:
    """
    Menghitung ESG (Environmental, Social, Governance) Score
    Formula: 100 - (Carbon_High × 20 + Accuracy_Loss × 15 + Non_Compliance × 10)
    
    Args:
        carbon_footprint: Carbon footprint dalam kgCO2
        accuracy_loss: Persentase accuracy loss
        compliance: Compliance dengan green standards
        carbon_threshold: Threshold untuk carbon high (default 100 kgCO2)
    
    Returns:
        ESG score (0-100)
    """
    # Carbon penalty (0-20 points)
    carbon_high = min(20, (carbon_footprint / carbon_threshold) * 20)
    
    # Accuracy loss penalty (0-15 points)
    accuracy_penalty = min(15, accuracy_loss * 1.5)
    
    # Compliance penalty (0-10 points)
    compliance_penalty = 0 if compliance else 10
    
    # Calculate ESG score
    esg_score = 100 - (carbon_high + accuracy_penalty + compliance_penalty)
    
    return max(0, min(100, esg_score))

def optimize_compression_strategy(
    energy_target: float,
    accuracy_max_loss: float,
    current_energy: float,
    current_accuracy: float
) -> Dict[str, any]:
    """
    Menggunakan PuLP untuk menemukan strategi kompresi optimal
    Maksimalkan energy saving dengan constraint accuracy loss
    
    Args:
        energy_target: Target pengurangan energi (%)
        accuracy_max_loss: Maksimal accuracy loss yang diizinkan (%)
        current_energy: Current energy consumption
        current_accuracy: Current accuracy
    
    Returns:
        Dict dengan rekomendasi optimal
    """
    try:
        from pulp import LpMaximize, LpProblem, LpVariable, lpSum, value
        
        # Create optimization problem
        prob = LpProblem("Compression_Optimization", LpMaximize)
        
        # Decision variables
        pruning = LpVariable("Pruning", 0, 0.7)  # 0-70%
        quantization = LpVariable("Quantization", 0, 1)  # Binary
        
        # Objective: Maximize energy reduction
        prob += (pruning * 60 + quantization * 25), "Energy_Reduction"
        
        # Constraints
        # Accuracy loss < max allowed
        prob += (pruning * 15 + quantization * 1.5) <= accuracy_max_loss, "Accuracy_Constraint"
        
        # Solve
        prob.solve()
        
        # Extract results
        optimal_pruning = value(pruning)
        optimal_quantization = value(quantization)
        
        return {
            'pruning_rate': optimal_pruning * 100,
            'use_quantization': optimal_quantization > 0.5,
            'expected_energy_reduction': value(prob.objective),
            'expected_accuracy_loss': optimal_pruning * 15 + optimal_quantization * 1.5,
            'feasible': prob.status == 1
        }
    
    except ImportError:
        # Fallback jika PuLP tidak tersedia
        return {
            'pruning_rate': min(energy_target / 0.6, 70),
            'use_quantization': True,
            'expected_energy_reduction': energy_target,
            'expected_accuracy_loss': min(accuracy_max_loss, 5),
            'feasible': True
        }

def generate_recommendations(
    energy_saving: float,
    accuracy_loss: float,
    energy_target: float,
    accuracy_max: float,
    pruning_enabled: bool,
    quantization_enabled: bool,
    quantum_enabled: bool
) -> List[Dict[str, str]]:
    """
    Generate actionable recommendations berdasarkan hasil optimasi
    
    Args:
        energy_saving: Actual energy saving achieved (%)
        accuracy_loss: Actual accuracy loss (%)
        energy_target: Target energy reduction (%)
        accuracy_max: Max allowed accuracy loss (%)
        pruning_enabled: Apakah pruning digunakan
        quantization_enabled: Apakah quantization digunakan
        quantum_enabled: Apakah quantum sim digunakan
    
    Returns:
        List of recommendation dicts
    """
    recommendations = []
    
    # Check if target met
    if energy_saving >= energy_target and accuracy_loss <= accuracy_max:
        recommendations.append({
            'title': '✅ Target Tercapai!',
            'description': f'Energy saving {energy_saving:.1f}% melebihi target {energy_target}% dengan accuracy loss {accuracy_loss:.1f}% dalam batas {accuracy_max}%.',
            'impact': 'OPTIMAL'
        })
    elif energy_saving < energy_target:
        recommendations.append({
            'title': '⚠️ Energy Saving Belum Optimal',
            'description': f'Saat ini {energy_saving:.1f}%, target {energy_target}%. Pertimbangkan meningkatkan pruning rate atau enable quantum simulation.',
            'impact': 'MEDIUM'
        })
    
    # Pruning recommendations
    if pruning_enabled:
        recommendations.append({
            'title': '✂️ Pruning Configuration',
            'description': 'Pruning telah diterapkan. Untuk hasil lebih baik, gunakan structured pruning atau lottery ticket hypothesis.',
            'impact': 'Implementation: torch.nn.utils.prune.l1_unstructured()'
        })
    else:
        recommendations.append({
            'title': '💡 Enable Pruning',
            'description': 'Pruning dapat mengurangi energy hingga 30-40% dengan minimal accuracy loss. Mulai dengan rate 20%.',
            'impact': 'RECOMMENDED'
        })
    
    # Quantization recommendations
    if quantization_enabled:
        recommendations.append({
            'title': '📦 Quantization Applied',
            'description': 'INT8 quantization aktif. Consider post-training quantization (PTQ) atau quantization-aware training (QAT) untuk production.',
            'impact': 'Implementation: torch.quantization.quantize_dynamic()'
        })
    else:
        recommendations.append({
            'title': '💡 Try Quantization',
            'description': 'Quantization (INT8) dapat menghemat 20-25% energy dengan accuracy loss <2%. Low-hanging fruit!',
            'impact': 'RECOMMENDED'
        })
    
    # Quantum recommendations
    if quantum_enabled:
        recommendations.append({
            'title': '⚛️ Quantum Simulation Active',
            'description': 'Hybrid quantum simulation memberikan boost efficiency 10-15%. Untuk production, integrate dengan Qiskit atau PennyLane.',
            'impact': 'ADVANCED - Experimental'
        })
    else:
        recommendations.append({
            'title': '🔮 Explore Quantum Hybrid',
            'description': 'Quantum computing dapat meningkatkan efficiency untuk specific tasks (optimization, sampling). Pertimbangkan untuk research use-case.',
            'impact': 'FUTURE - Exploratory'
        })
    
    # Fairness & Humane AI
    if accuracy_loss > 3:
        recommendations.append({
            'title': '🧑‍🤝‍🧑 Humane AI Consideration',
            'description': f'Accuracy loss {accuracy_loss:.1f}% dapat mempengaruhi fairness. Pastikan bias tidak meningkat pada minority groups. Test dengan diverse dataset.',
            'impact': 'CRITICAL - Ethical AI'
        })
    
    # Deployment recommendations
    recommendations.append({
        'title': '🚀 Deployment Strategy',
        'description': 'Untuk production: (1) A/B test optimized model, (2) Monitor real-world accuracy, (3) Set up carbon tracking dengan CodeCarbon, (4) Integrate dengan CI/CD pipeline.',
        'impact': 'NEXT STEPS'
    })
    
    # Monitoring
    recommendations.append({
        'title': '📊 Setup Monitoring',
        'description': 'Integrate dengan Datadog atau Prometheus untuk track real-time energy consumption. Use AWS Greengrass untuk edge deployment monitoring.',
        'impact': 'INFRASTRUCTURE'
    })
    
    return recommendations

def calculate_training_vs_inference_breakdown(
    training_energy: float,
    inference_energy_per_sample: float,
    num_inferences: int = 1000000
) -> Dict[str, float]:
    """
    Breakdown energy consumption: training vs inference
    
    Args:
        training_energy: Energy untuk training (kWh)
        inference_energy_per_sample: Energy per inference (kWh)
        num_inferences: Estimasi jumlah inference per tahun
    
    Returns:
        Dict dengan breakdown
    """
    inference_total = inference_energy_per_sample * num_inferences
    total_energy = training_energy + inference_total
    
    return {
        'training_energy': training_energy,
        'inference_total': inference_total,
        'total_energy': total_energy,
        'training_pct': (training_energy / total_energy) * 100 if total_energy > 0 else 0,
        'inference_pct': (inference_total / total_energy) * 100 if total_energy > 0 else 0
    }

def estimate_model_size_reduction(
    original_params: int,
    pruning_rate: float,
    quantization_bits: int
) -> Dict[str, any]:
    """
    Estimasi pengurangan ukuran model
    
    Args:
        original_params: Jumlah parameter original (millions)
        pruning_rate: Pruning rate (0-1)
        quantization_bits: Bits untuk quantization (8, 16, 32)
    
    Returns:
        Dict dengan estimasi size
    """
    # After pruning
    params_after_pruning = original_params * (1 - pruning_rate)
    
    # Size reduction from quantization (FP32 = 4 bytes, INT8 = 1 byte, FP16 = 2 bytes)
    bytes_per_param = {32: 4, 16: 2, 8: 1}
    size_original_mb = original_params * 4  # FP32
    size_optimized_mb = params_after_pruning * bytes_per_param.get(quantization_bits, 4)
    
    size_reduction_pct = ((size_original_mb - size_optimized_mb) / size_original_mb) * 100
    
    return {
        'original_params': original_params,
        'optimized_params': params_after_pruning,
        'original_size_mb': size_original_mb,
        'optimized_size_mb': size_optimized_mb,
        'size_reduction_pct': size_reduction_pct,
        'compression_ratio': size_original_mb / size_optimized_mb if size_optimized_mb > 0 else 1
    }

def check_green_computing_compliance(
    energy_kwh: float,
    carbon_kg: float,
    accuracy_loss: float
) -> Dict[str, any]:
    """
    Check compliance dengan green computing standards
    
    Args:
        energy_kwh: Energy consumption
        carbon_kg: Carbon footprint
        accuracy_loss: Accuracy loss percentage
    
    Returns:
        Dict dengan compliance status
    """
    # Green computing thresholds (example standards)
    thresholds = {
        'energy_per_param': 0.01,  # kWh per million params
        'carbon_per_model': 100,    # kgCO2 per model
        'accuracy_loss_max': 5      # %
    }
    
    compliance = {
        'energy_compliant': energy_kwh < thresholds['carbon_per_model'],
        'carbon_compliant': carbon_kg < thresholds['carbon_per_model'],
        'accuracy_compliant': accuracy_loss < thresholds['accuracy_loss_max'],
        'overall_compliant': False
    }
    
    compliance['overall_compliant'] = all([
        compliance['energy_compliant'],
        compliance['carbon_compliant'],
        compliance['accuracy_compliant']
    ])
    
    return compliance

def calculate_uncertainty_bounds(
    value: float,
    uncertainty_pct: float = 10.0
) -> Tuple[float, float]:
    """
    Calculate confidence interval / error bars untuk uncertainty
    
    Args:
        value: Nilai tengah
        uncertainty_pct: Persentase uncertainty (default ±10%)
    
    Returns:
        Tuple (lower_bound, upper_bound)
    """
    margin = value * (uncertainty_pct / 100)
    return (value - margin, value + margin)

def benchmark_against_standard_models(
    energy_kwh: float,
    params_millions: int
) -> Dict[str, any]:
    """
    Bandingkan dengan standard model benchmarks
    Data dari Hugging Face EcoLogits & research papers
    
    Args:
        energy_kwh: Energy model Anda
        params_millions: Parameter count
    
    Returns:
        Dict dengan komparasi
    """
    # Benchmark data (approximate)
    benchmarks = {
        'BERT-base': {'params': 110, 'energy_training': 1.5, 'carbon_training': 1.0},
        'GPT-2': {'params': 1500, 'energy_training': 500, 'carbon_training': 250},
        'GPT-3': {'params': 175000, 'energy_training': 1287000, 'carbon_training': 552000},
        'ResNet-50': {'params': 25, 'energy_training': 0.5, 'carbon_training': 0.3},
    }
    
    # Find closest benchmark
    closest_model = min(
        benchmarks.items(),
        key=lambda x: abs(x[1]['params'] - params_millions)
    )
    
    comparison = {
        'closest_model': closest_model[0],
        'benchmark_energy': closest_model[1]['energy_training'],
        'your_energy': energy_kwh,
        'efficiency_vs_benchmark': ((closest_model[1]['energy_training'] - energy_kwh) / closest_model[1]['energy_training']) * 100 if closest_model[1]['energy_training'] > 0 else 0
    }
    
    return comparison
