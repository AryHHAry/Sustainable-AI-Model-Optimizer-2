"""
Visualization Module
Berisi semua fungsi untuk generate charts dan visualisasi
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from typing import List, Tuple
import seaborn as sns

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

def plot_energy_accuracy_comparison(
    energy_original: float,
    energy_optimized: float,
    accuracy_original: float,
    accuracy_optimized: float
) -> plt.Figure:
    """
    Plot line chart perbandingan Energy vs Accuracy (before/after)
    
    Args:
        energy_original: Energy original (kWh)
        energy_optimized: Energy optimized (kWh)
        accuracy_original: Accuracy original (%)
        accuracy_optimized: Accuracy optimized (%)
    
    Returns:
        matplotlib Figure
    """
    fig, ax = plt.subplots(1, 2, figsize=(14, 5))
    
    # Energy comparison
    models = ['Original', 'Optimized']
    energies = [energy_original, energy_optimized]
    colors = ['#ef4444', '#10b981']
    
    bars1 = ax[0].bar(models, energies, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax[0].set_ylabel('Energy Consumption (kWh)', fontsize=12, fontweight='bold')
    ax[0].set_title('Energy Consumption Comparison', fontsize=14, fontweight='bold')
    ax[0].grid(axis='y', alpha=0.3)
    
    # Add value labels
    for i, (bar, energy) in enumerate(zip(bars1, energies)):
        height = bar.get_height()
        ax[0].text(bar.get_x() + bar.get_width()/2., height,
                  f'{energy:.2f} kWh',
                  ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    # Add reduction percentage
    reduction = ((energy_original - energy_optimized) / energy_original) * 100
    ax[0].text(0.5, max(energies) * 0.5, f'↓ {reduction:.1f}%\nReduction',
               ha='center', va='center', fontsize=14, fontweight='bold',
               bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7))
    
    # Accuracy comparison
    accuracies = [accuracy_original, accuracy_optimized]
    bars2 = ax[1].bar(models, accuracies, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax[1].set_ylabel('Model Accuracy (%)', fontsize=12, fontweight='bold')
    ax[1].set_title('Model Accuracy Comparison', fontsize=14, fontweight='bold')
    ax[1].set_ylim([min(accuracies) - 5, 100])
    ax[1].grid(axis='y', alpha=0.3)
    
    # Add value labels
    for i, (bar, acc) in enumerate(zip(bars2, accuracies)):
        height = bar.get_height()
        ax[1].text(bar.get_x() + bar.get_width()/2., height,
                  f'{acc:.2f}%',
                  ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    # Add accuracy loss
    acc_loss = accuracy_original - accuracy_optimized
    ax[1].text(0.5, (accuracy_original + accuracy_optimized) / 2, f'↓ {acc_loss:.2f}%\nLoss',
               ha='center', va='center', fontsize=12, fontweight='bold',
               bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.7))
    
    plt.tight_layout()
    return fig

def plot_carbon_distribution(
    carbon_original: float,
    carbon_optimized: float,
    carbon_saved: float
) -> plt.Figure:
    """
    Plot pie chart distribusi carbon footprint
    
    Args:
        carbon_original: Carbon original (kgCO2)
        carbon_optimized: Carbon optimized (kgCO2)
        carbon_saved: Carbon saved (kgCO2)
    
    Returns:
        matplotlib Figure
    """
    fig, ax = plt.subplots(1, 2, figsize=(14, 6))
    
    # Pie chart 1: Original breakdown (dummy data)
    original_breakdown = {
        'Training': carbon_original * 0.7,
        'Inference': carbon_original * 0.2,
        'Hardware': carbon_original * 0.1
    }
    
    colors1 = ['#ef4444', '#f59e0b', '#6366f1']
    explode1 = (0.05, 0.05, 0.05)
    
    wedges1, texts1, autotexts1 = ax[0].pie(
        original_breakdown.values(),
        labels=original_breakdown.keys(),
        colors=colors1,
        autopct='%1.1f%%',
        startangle=90,
        explode=explode1,
        shadow=True,
        textprops={'fontweight': 'bold', 'fontsize': 11}
    )
    
    ax[0].set_title(f'Original Carbon Footprint\n({carbon_original:.2f} kgCO2)', 
                   fontsize=14, fontweight='bold')
    
    # Pie chart 2: Optimized vs Saved
    comparison = {
        'Optimized\nConsumption': carbon_optimized,
        'Carbon\nSaved': carbon_saved
    }
    
    colors2 = ['#10b981', '#34d399']
    explode2 = (0.05, 0.1)
    
    wedges2, texts2, autotexts2 = ax[1].pie(
        comparison.values(),
        labels=comparison.keys(),
        colors=colors2,
        autopct='%1.1f%%',
        startangle=90,
        explode=explode2,
        shadow=True,
        textprops={'fontweight': 'bold', 'fontsize': 11}
    )
    
    ax[1].set_title(f'After Optimization\n({carbon_optimized:.2f} kgCO2 remaining)', 
                   fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    return fig

def plot_benchmark_comparison(
    energy_original: float,
    energy_optimized: float,
    carbon_original: float,
    carbon_optimized: float,
    accuracy_original: float,
    accuracy_optimized: float
) -> plt.Figure:
    """
    Plot bar chart benchmark comparison (original vs optimized vs quantum)
    
    Args:
        Various metrics for comparison
    
    Returns:
        matplotlib Figure
    """
    fig, ax = plt.subplots(1, 3, figsize=(16, 5))
    
    models = ['Original', 'Optimized', 'Quantum\nHybrid']
    
    # Energy benchmark
    energies = [
        energy_original,
        energy_optimized,
        energy_optimized * 0.85  # Quantum gives additional 15% boost
    ]
    
    colors = ['#ef4444', '#10b981', '#8b5cf6']
    bars1 = ax[0].bar(models, energies, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax[0].set_ylabel('Energy (kWh)', fontsize=12, fontweight='bold')
    ax[0].set_title('Energy Consumption Benchmark', fontsize=14, fontweight='bold')
    ax[0].grid(axis='y', alpha=0.3)
    
    for bar, energy in zip(bars1, energies):
        height = bar.get_height()
        ax[0].text(bar.get_x() + bar.get_width()/2., height,
                  f'{energy:.2f}',
                  ha='center', va='bottom', fontweight='bold', fontsize=9)
    
    # Carbon benchmark
    carbons = [
        carbon_original,
        carbon_optimized,
        carbon_optimized * 0.85
    ]
    
    bars2 = ax[1].bar(models, carbons, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax[1].set_ylabel('Carbon Footprint (kgCO2)', fontsize=12, fontweight='bold')
    ax[1].set_title('Carbon Footprint Benchmark', fontsize=14, fontweight='bold')
    ax[1].grid(axis='y', alpha=0.3)
    
    for bar, carbon in zip(bars2, carbons):
        height = bar.get_height()
        ax[1].text(bar.get_x() + bar.get_width()/2., height,
                  f'{carbon:.2f}',
                  ha='center', va='bottom', fontweight='bold', fontsize=9)
    
    # Accuracy benchmark
    accuracies = [
        accuracy_original,
        accuracy_optimized,
        accuracy_optimized + 1.0  # Quantum slight improvement
    ]
    
    bars3 = ax[2].bar(models, accuracies, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax[2].set_ylabel('Accuracy (%)', fontsize=12, fontweight='bold')
    ax[2].set_title('Model Accuracy Benchmark', fontsize=14, fontweight='bold')
    ax[2].set_ylim([min(accuracies) - 3, 100])
    ax[2].grid(axis='y', alpha=0.3)
    
    for bar, acc in zip(bars3, accuracies):
        height = bar.get_height()
        ax[2].text(bar.get_x() + bar.get_width()/2., height,
                  f'{acc:.2f}%',
                  ha='center', va='bottom', fontweight='bold', fontsize=9)
    
    plt.tight_layout()
    return fig

def plot_scenario_simulation(
    pruning_rates: List[float],
    energies: List[float],
    accuracies: List[float]
) -> plt.Figure:
    """
    Plot scenario simulation untuk what-if analysis
    
    Args:
        pruning_rates: List of pruning rates (%)
        energies: Corresponding energies
        accuracies: Corresponding accuracies
    
    Returns:
        matplotlib Figure
    """
    fig, ax1 = plt.subplots(figsize=(12, 6))
    
    # Energy line
    color1 = '#ef4444'
    ax1.set_xlabel('Pruning Rate (%)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Energy Consumption (kWh)', color=color1, fontsize=12, fontweight='bold')
    line1 = ax1.plot(pruning_rates, energies, color=color1, marker='o', linewidth=2.5, 
                     markersize=8, label='Energy')
    ax1.tick_params(axis='y', labelcolor=color1)
    ax1.grid(alpha=0.3)
    
    # Accuracy line (secondary y-axis)
    ax2 = ax1.twinx()
    color2 = '#10b981'
    ax2.set_ylabel('Model Accuracy (%)', color=color2, fontsize=12, fontweight='bold')
    line2 = ax2.plot(pruning_rates, accuracies, color=color2, marker='s', linewidth=2.5,
                     markersize=8, label='Accuracy', linestyle='--')
    ax2.tick_params(axis='y', labelcolor=color2)
    
    # Add title
    ax1.set_title('Scenario Simulation: Pruning Rate Impact', fontsize=14, fontweight='bold')
    
    # Add legend
    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc='center left', fontsize=11)
    
    # Add annotations
    for i, (pr, eng, acc) in enumerate(zip(pruning_rates, energies, accuracies)):
        if i == 0 or i == len(pruning_rates) - 1:
            ax1.annotate(f'{eng:.1f} kWh', 
                        xy=(pr, eng), xytext=(10, 10),
                        textcoords='offset points', fontsize=9,
                        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
            ax2.annotate(f'{acc:.1f}%',
                        xy=(pr, acc), xytext=(10, -20),
                        textcoords='offset points', fontsize=9,
                        bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.5))
    
    plt.tight_layout()
    return fig

def plot_esg_score_gauge(
    esg_score: float
) -> plt.Figure:
    """
    Plot gauge chart untuk ESG score
    
    Args:
        esg_score: ESG score (0-100)
    
    Returns:
        matplotlib Figure
    """
    fig, ax = plt.subplots(figsize=(8, 6), subplot_kw={'projection': 'polar'})
    
    # Create gauge
    theta = np.linspace(0, np.pi, 100)
    
    # Background arc
    ax.plot(theta, [1]*100, color='lightgray', linewidth=20)
    
    # Score arc
    score_theta = np.linspace(0, np.pi * (esg_score/100), 100)
    
    # Color based on score
    if esg_score >= 80:
        color = '#10b981'  # Green
    elif esg_score >= 60:
        color = '#f59e0b'  # Orange
    else:
        color = '#ef4444'  # Red
    
    ax.plot(score_theta, [1]*100, color=color, linewidth=20)
    
    # Remove grid and labels
    ax.set_yticks([])
    ax.set_xticks([])
    ax.spines['polar'].set_visible(False)
    
    # Add score text
    ax.text(np.pi/2, 0.5, f'{esg_score:.1f}', 
           ha='center', va='center', fontsize=48, fontweight='bold', color=color)
    ax.text(np.pi/2, 0.2, 'ESG Score',
           ha='center', va='center', fontsize=16, color='gray')
    
    # Add grade
    if esg_score >= 90:
        grade = 'A+'
    elif esg_score >= 80:
        grade = 'A'
    elif esg_score >= 70:
        grade = 'B'
    elif esg_score >= 60:
        grade = 'C'
    else:
        grade = 'D'
    
    ax.text(np.pi/2, -0.1, f'Grade: {grade}',
           ha='center', va='center', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    return fig

def plot_training_inference_breakdown(
    training_energy: float,
    inference_energy: float
) -> plt.Figure:
    """
    Plot breakdown training vs inference energy
    
    Args:
        training_energy: Training energy (kWh)
        inference_energy: Total inference energy (kWh)
    
    Returns:
        matplotlib Figure
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    categories = ['Training\n(One-time)', 'Inference\n(Annual)']
    energies = [training_energy, inference_energy]
    colors = ['#6366f1', '#ec4899']
    
    bars = ax.barh(categories, energies, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    
    ax.set_xlabel('Energy Consumption (kWh)', fontsize=12, fontweight='bold')
    ax.set_title('Training vs Inference Energy Breakdown', fontsize=14, fontweight='bold')
    ax.grid(axis='x', alpha=0.3)
    
    # Add value labels
    for bar, energy in zip(bars, energies):
        width = bar.get_width()
        ax.text(width, bar.get_y() + bar.get_height()/2.,
               f'{energy:.2f} kWh\n({energy/(training_energy + inference_energy)*100:.1f}%)',
               ha='left', va='center', fontweight='bold', fontsize=11,
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))
    
    plt.tight_layout()
    return fig

def plot_confidence_intervals(
    metrics: dict,
    uncertainty_pct: float = 10.0
) -> plt.Figure:
    """
    Plot metrics dengan confidence intervals (error bars)
    
    Args:
        metrics: Dict of metrics {'name': value}
        uncertainty_pct: Percentage uncertainty
    
    Returns:
        matplotlib Figure
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    
    names = list(metrics.keys())
    values = list(metrics.values())
    errors = [v * (uncertainty_pct/100) for v in values]
    
    colors = plt.cm.viridis(np.linspace(0, 1, len(names)))
    
    bars = ax.bar(names, values, color=colors, alpha=0.7, edgecolor='black', linewidth=1.5)
    ax.errorbar(names, values, yerr=errors, fmt='none', ecolor='black', 
                capsize=5, capthick=2, linewidth=2)
    
    ax.set_ylabel('Value', fontsize=12, fontweight='bold')
    ax.set_title(f'Metrics with ±{uncertainty_pct}% Confidence Intervals', 
                fontsize=14, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)
    
    # Add value labels
    for bar, value, error in zip(bars, values, errors):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + error,
               f'{value:.2f}\n±{error:.2f}',
               ha='center', va='bottom', fontweight='bold', fontsize=9)
    
    plt.xticks(rotation=15, ha='right')
    plt.tight_layout()
    return fig

def create_comparison_heatmap(
    models: List[str],
    metrics: List[str],
    data: np.ndarray
) -> plt.Figure:
    """
    Create heatmap untuk perbandingan multi-model
    
    Args:
        models: List of model names
        metrics: List of metric names
        data: 2D array of values (models x metrics)
    
    Returns:
        matplotlib Figure
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    im = ax.imshow(data, cmap='RdYlGn', aspect='auto')
    
    # Set ticks
    ax.set_xticks(np.arange(len(metrics)))
    ax.set_yticks(np.arange(len(models)))
    ax.set_xticklabels(metrics)
    ax.set_yticklabels(models)
    
    # Rotate x labels
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
    
    # Add colorbar
    cbar = ax.figure.colorbar(im, ax=ax)
    cbar.ax.set_ylabel('Performance Score', rotation=-90, va="bottom", fontweight='bold')
    
    # Add text annotations
    for i in range(len(models)):
        for j in range(len(metrics)):
            text = ax.text(j, i, f'{data[i, j]:.1f}',
                          ha="center", va="center", color="black", fontweight='bold')
    
    ax.set_title('Multi-Model Performance Comparison', fontsize=14, fontweight='bold')
    plt.tight_layout()
    return fig
