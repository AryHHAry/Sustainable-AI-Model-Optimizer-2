"""
Unit Tests for Sustainable AI Model Optimizer
Run with: pytest test_app.py
"""

import pytest
import numpy as np
from optimizer_engine import (
    calculate_energy_consumption,
    calculate_carbon_footprint,
    calculate_efficiency_saving,
    calculate_accuracy_loss,
    apply_pruning,
    apply_quantization,
    apply_quantum_sim,
    calculate_esg_score,
    optimize_compression_strategy
)

class TestEnergyCalculations:
    """Test energy consumption calculations"""
    
    def test_basic_energy_calculation(self):
        """Test basic energy calculation"""
        energy = calculate_energy_consumption(
            time_seconds=3600,  # 1 hour
            power_watts=250,    # 250W
            utilization=0.8,
            pue=1.5
        )
        # Expected: 3600 * 250 * 0.8 * 1.5 / 3600 / 1000 = 0.3 kWh
        assert abs(energy - 0.3) < 0.01
    
    def test_energy_with_different_pue(self):
        """Test energy calculation with different PUE"""
        energy1 = calculate_energy_consumption(3600, 250, 0.8, 1.0)
        energy2 = calculate_energy_consumption(3600, 250, 0.8, 2.0)
        assert energy2 == 2 * energy1
    
    def test_energy_zero_time(self):
        """Test energy calculation with zero time"""
        energy = calculate_energy_consumption(0, 250, 0.8, 1.5)
        assert energy == 0

class TestCarbonCalculations:
    """Test carbon footprint calculations"""
    
    def test_basic_carbon_calculation(self):
        """Test basic carbon calculation"""
        carbon = calculate_carbon_footprint(10.0, 0.5)
        assert carbon == 5.0
    
    def test_carbon_different_intensity(self):
        """Test carbon with different intensities"""
        carbon1 = calculate_carbon_footprint(10.0, 0.3)  # Clean energy
        carbon2 = calculate_carbon_footprint(10.0, 1.0)  # Dirty energy
        assert carbon2 > carbon1
    
    def test_carbon_zero_energy(self):
        """Test carbon with zero energy"""
        carbon = calculate_carbon_footprint(0, 0.5)
        assert carbon == 0

class TestEfficiencyCalculations:
    """Test efficiency saving calculations"""
    
    def test_efficiency_saving_50_percent(self):
        """Test 50% energy saving"""
        saving = calculate_efficiency_saving(100, 50)
        assert saving == 50.0
    
    def test_efficiency_saving_no_improvement(self):
        """Test no improvement"""
        saving = calculate_efficiency_saving(100, 100)
        assert saving == 0
    
    def test_efficiency_saving_negative(self):
        """Test negative improvement (should return 0)"""
        saving = calculate_efficiency_saving(100, 150)
        assert saving == 0

class TestAccuracyLoss:
    """Test accuracy loss calculations"""
    
    def test_accuracy_loss_calculation(self):
        """Test basic accuracy loss"""
        loss = calculate_accuracy_loss(90.0, 85.5)
        assert abs(loss - 5.0) < 0.1
    
    def test_accuracy_improvement(self):
        """Test accuracy improvement (should still return 0)"""
        loss = calculate_accuracy_loss(90.0, 95.0)
        assert loss == 0

class TestPruning:
    """Test pruning operations"""
    
    def test_pruning_30_percent(self):
        """Test 30% pruning"""
        params_after, energy_red, acc_loss = apply_pruning(110, 0.3)
        assert params_after == 77  # 110 * 0.7
        assert energy_red == 18.0  # 0.3 * 60
        assert acc_loss == 4.5     # 0.3 * 15
    
    def test_pruning_50_percent(self):
        """Test 50% pruning"""
        params_after, energy_red, acc_loss = apply_pruning(100, 0.5)
        assert params_after == 50
        assert energy_red == 30.0
        assert acc_loss == 7.5
    
    def test_pruning_zero(self):
        """Test zero pruning"""
        params_after, energy_red, acc_loss = apply_pruning(100, 0)
        assert params_after == 100
        assert energy_red == 0
        assert acc_loss == 0

class TestQuantization:
    """Test quantization operations"""
    
    def test_int8_quantization(self):
        """Test INT8 quantization"""
        energy_red, acc_loss = apply_quantization(8)
        assert energy_red == 25.0
        assert acc_loss == 1.5
    
    def test_fp16_quantization(self):
        """Test FP16 quantization"""
        energy_red, acc_loss = apply_quantization(16)
        assert energy_red == 15.0
        assert acc_loss == 0.5
    
    def test_fp32_baseline(self):
        """Test FP32 baseline (no quantization)"""
        energy_red, acc_loss = apply_quantization(32)
        assert energy_red == 0
        assert acc_loss == 0

class TestQuantumSim:
    """Test quantum simulation"""
    
    def test_quantum_enabled(self):
        """Test quantum simulation enabled"""
        energy_red, acc_imp = apply_quantum_sim(True, 15.0)
        assert energy_red == 15.0
        assert acc_imp == 1.0
    
    def test_quantum_disabled(self):
        """Test quantum simulation disabled"""
        energy_red, acc_imp = apply_quantum_sim(False, 15.0)
        assert energy_red == 0
        assert acc_imp == 0

class TestESGScore:
    """Test ESG scoring"""
    
    def test_perfect_esg_score(self):
        """Test perfect ESG score"""
        score = calculate_esg_score(10, 0, True, 100)
        assert score >= 95
    
    def test_poor_esg_score(self):
        """Test poor ESG score"""
        score = calculate_esg_score(200, 10, False, 100)
        assert score < 60
    
    def test_esg_score_range(self):
        """Test ESG score stays in 0-100 range"""
        score = calculate_esg_score(1000, 50, False, 100)
        assert 0 <= score <= 100

class TestOptimizationStrategy:
    """Test optimization strategy"""
    
    def test_optimization_strategy(self):
        """Test PuLP optimization"""
        result = optimize_compression_strategy(
            energy_target=30,
            accuracy_max_loss=5,
            current_energy=100,
            current_accuracy=90
        )
        
        assert 'pruning_rate' in result
        assert 'use_quantization' in result
        assert 'expected_energy_reduction' in result
        assert 'feasible' in result
        
        # Check constraints
        assert result['expected_accuracy_loss'] <= 5
        assert result['pruning_rate'] <= 70

class TestIntegration:
    """Integration tests"""
    
    def test_full_optimization_pipeline(self):
        """Test complete optimization pipeline"""
        # Original model
        original_energy = 15.0  # kWh
        original_carbon = calculate_carbon_footprint(original_energy, 0.5)
        original_accuracy = 92.5
        
        # Apply pruning
        params_after, energy_red1, acc_loss1 = apply_pruning(110, 0.3)
        
        # Apply quantization
        energy_red2, acc_loss2 = apply_quantization(8)
        
        # Calculate optimized metrics
        total_energy_reduction = energy_red1 + energy_red2
        optimized_energy = original_energy * (1 - total_energy_reduction/100)
        optimized_carbon = calculate_carbon_footprint(optimized_energy, 0.5)
        optimized_accuracy = original_accuracy * (1 - (acc_loss1 + acc_loss2)/100)
        
        # Calculate savings
        energy_saving = calculate_efficiency_saving(original_energy, optimized_energy)
        
        # Calculate ESG score
        esg_score = calculate_esg_score(optimized_carbon, acc_loss1 + acc_loss2, True)
        
        # Assertions
        assert optimized_energy < original_energy
        assert optimized_carbon < original_carbon
        assert optimized_accuracy < original_accuracy
        assert energy_saving > 0
        assert esg_score >= 70  # Should be acceptable
    
    def test_edge_case_extreme_optimization(self):
        """Test extreme optimization scenario"""
        # Very aggressive optimization
        params_after, energy_red, acc_loss = apply_pruning(100, 0.7)  # 70% pruning
        
        assert params_after == 30
        assert energy_red == 42.0
        assert acc_loss == 10.5  # High accuracy loss

class TestBoundaries:
    """Test boundary conditions"""
    
    def test_negative_energy(self):
        """Test handling of negative inputs"""
        energy = calculate_energy_consumption(-100, 250, 0.8, 1.5)
        assert energy < 0  # Should handle gracefully
    
    def test_zero_carbon_intensity(self):
        """Test zero carbon intensity"""
        carbon = calculate_carbon_footprint(10.0, 0)
        assert carbon == 0
    
    def test_100_percent_pruning(self):
        """Test 100% pruning (edge case)"""
        params_after, _, _ = apply_pruning(100, 1.0)
        assert params_after == 0

class TestRecommendations:
    """Test recommendation generation"""
    
    def test_recommendations_generated(self):
        """Test that recommendations are generated"""
        from optimizer_engine import generate_recommendations
        
        recommendations = generate_recommendations(
            energy_saving=35.0,
            accuracy_loss=2.0,
            energy_target=30.0,
            accuracy_max=5.0,
            pruning_enabled=True,
            quantization_enabled=True,
            quantum_enabled=False
        )
        
        assert len(recommendations) > 0
        assert all('title' in rec for rec in recommendations)
        assert all('description' in rec for rec in recommendations)
        assert all('impact' in rec for rec in recommendations)

# Run tests
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
