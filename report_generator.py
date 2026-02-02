"""
Report Generator Module
Generate PDF, Excel, dan CSV reports untuk ESG compliance
"""

import pandas as pd
import io
from datetime import datetime
from typing import Dict

def generate_pdf_report(
    config: Dict,
    original_metrics: Dict,
    optimized_metrics: Dict
) -> bytes:
    """
    Generate PDF report untuk ESG compliance
    
    Args:
        config: Configuration dict
        original_metrics: Original model metrics
        optimized_metrics: Optimized model metrics
    
    Returns:
        PDF file as bytes
    """
    try:
        from fpdf import FPDF
        
        class SustainableAIReport(FPDF):
            def header(self):
                self.set_font('helvetica', 'B', 16)
                self.set_text_color(102, 126, 234)
                self.cell(0, 10, 'Sustainable AI Model Optimizer', 0, 1, 'C')
                self.set_font('helvetica', 'I', 10)
                self.set_text_color(100, 100, 100)
                self.cell(0, 5, 'ESG Compliance Report', 0, 1, 'C')
                self.ln(5)
            
            def footer(self):
                self.set_y(-15)
                self.set_font('helvetica', 'I', 8)
                self.set_text_color(150, 150, 150)
                self.cell(0, 10, f'Page {self.page_no()} | Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}', 0, 0, 'C')
        
        pdf = SustainableAIReport()
        pdf.add_page()
        
        # Helper to strip emojis for standard fonts
        def clean_text(text):
            if not isinstance(text, str):
                return str(text)
            # Remove characters outside of Latin-1 range for standard fonts
            return "".join(c for c in text if ord(c) < 256)

        # Title Section
        pdf.set_font('helvetica', 'B', 14)
        pdf.set_text_color(26, 54, 93)
        pdf.cell(0, 10, 'Analysis Summary', 0, 1, 'L')
        pdf.ln(2)
        
        # User Info
        pdf.set_font('helvetica', '', 11)
        pdf.set_text_color(50, 50, 50)
        pdf.cell(0, 7, f"Analyst: {clean_text(config['user_name'])}", 0, 1)
        pdf.cell(0, 7, f"Date: {config['analysis_date'].strftime('%Y-%m-%d')}", 0, 1)
        pdf.cell(0, 7, f"Model Type: {clean_text(config['model_type'])}", 0, 1)
        pdf.cell(0, 7, f"Hardware: {clean_text(config['hardware_sim'])}", 0, 1)
        pdf.ln(5)
        
        # Original Metrics Section
        pdf.set_font('helvetica', 'B', 13)
        pdf.set_fill_color(239, 68, 68)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 10, 'Original Model Metrics', 0, 1, 'L', fill=True)
        pdf.ln(2)
        
        pdf.set_font('helvetica', '', 11)
        pdf.set_text_color(50, 50, 50)
        pdf.cell(90, 7, 'Energy Consumption:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.cell(0, 7, f"{original_metrics['energy']:.2f} kWh", 0, 1)
        
        pdf.set_font('helvetica', '', 11)
        pdf.cell(90, 7, 'Carbon Footprint:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.cell(0, 7, f"{original_metrics['carbon']:.2f} kgCO2", 0, 1)
        
        pdf.set_font('helvetica', '', 11)
        pdf.cell(90, 7, 'Model Accuracy:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.cell(0, 7, f"{original_metrics['accuracy']:.2f}%", 0, 1)
        
        pdf.set_font('helvetica', '', 11)
        pdf.cell(90, 7, 'Model Parameters:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.cell(0, 7, f"{original_metrics['params']:.0f}M", 0, 1)
        pdf.ln(5)
        
        # Optimized Metrics Section
        pdf.set_font('helvetica', 'B', 13)
        pdf.set_fill_color(16, 185, 129)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 10, 'Optimized Model Metrics', 0, 1, 'L', fill=True)
        pdf.ln(2)
        
        pdf.set_font('helvetica', '', 11)
        pdf.set_text_color(50, 50, 50)
        pdf.cell(90, 7, 'Energy Consumption:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.cell(0, 7, f"{optimized_metrics['energy']:.2f} kWh", 0, 1)
        
        pdf.set_font('helvetica', '', 11)
        pdf.cell(90, 7, 'Carbon Footprint:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.cell(0, 7, f"{optimized_metrics['carbon']:.2f} kgCO2", 0, 1)
        
        pdf.set_font('helvetica', '', 11)
        pdf.cell(90, 7, 'Model Accuracy:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.cell(0, 7, f"{optimized_metrics['accuracy']:.2f}%", 0, 1)
        
        pdf.set_font('helvetica', '', 11)
        pdf.cell(90, 7, 'ESG Score:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.cell(0, 7, f"{optimized_metrics['esg_score']:.1f}/100", 0, 1)
        pdf.ln(5)
        
        # Savings Section
        pdf.set_font('helvetica', 'B', 13)
        pdf.set_fill_color(139, 92, 246)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 10, 'Optimization Savings', 0, 1, 'L', fill=True)
        pdf.ln(2)
        
        pdf.set_font('helvetica', '', 11)
        pdf.set_text_color(50, 50, 50)
        pdf.cell(90, 7, 'Energy Saving:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.set_text_color(16, 185, 129)
        pdf.cell(0, 7, f"{optimized_metrics['energy_saving_pct']:.1f}%", 0, 1)
        
        pdf.set_font('helvetica', '', 11)
        pdf.set_text_color(50, 50, 50)
        pdf.cell(90, 7, 'Carbon Reduction:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.set_text_color(16, 185, 129)
        pdf.cell(0, 7, f"{optimized_metrics['carbon_saving_kg']:.2f} kgCO2 ({optimized_metrics['carbon_saving_pct']:.1f}%)", 0, 1)
        
        pdf.set_font('helvetica', '', 11)
        pdf.set_text_color(50, 50, 50)
        pdf.cell(90, 7, 'Accuracy Loss:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.set_text_color(239, 68, 68)
        pdf.cell(0, 7, f"{optimized_metrics['accuracy_loss']:.2f}%", 0, 1)
        
        pdf.set_font('helvetica', '', 11)
        pdf.set_text_color(50, 50, 50)
        pdf.cell(90, 7, 'Annual Carbon Savings:', 0, 0)
        pdf.set_font('helvetica', 'B', 11)
        pdf.set_text_color(16, 185, 129)
        pdf.cell(0, 7, f"{optimized_metrics['carbon_saving_kg'] * 365:.0f} kgCO2/year", 0, 1)
        pdf.ln(5)
        
        # Recommendations Section
        pdf.set_font('helvetica', 'B', 13)
        pdf.set_fill_color(59, 130, 246)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 10, 'Key Recommendations', 0, 1, 'L', fill=True)
        pdf.ln(2)
        
        pdf.set_font('helvetica', '', 10)
        pdf.set_text_color(50, 50, 50)
        
        for i, rec in enumerate(optimized_metrics['recommendations'][:5], 1):
            pdf.set_font('helvetica', 'B', 10)
            pdf.cell(0, 6, f"{i}. {clean_text(rec['title'])}", 0, 1)
            pdf.set_font('helvetica', '', 9)
            pdf.multi_cell(0, 5, f"   {clean_text(rec['description'])}")
            pdf.ln(1)
        
        # ESG Compliance Section
        pdf.add_page()
        pdf.set_font('helvetica', 'B', 14)
        pdf.set_text_color(26, 54, 93)
        pdf.cell(0, 10, 'ESG Compliance Analysis', 0, 1, 'L')
        pdf.ln(5)
        
        # ESG Score Breakdown
        pdf.set_font('helvetica', 'B', 12)
        pdf.cell(0, 8, f"Overall ESG Score: {optimized_metrics['esg_score']:.1f}/100", 0, 1)
        pdf.ln(2)
        
        # Grade
        esg_score = optimized_metrics['esg_score']
        if esg_score >= 90:
            grade, color = 'A+', (16, 185, 129)
        elif esg_score >= 80:
            grade, color = 'A', (52, 211, 153)
        elif esg_score >= 70:
            grade, color = 'B', (251, 191, 36)
        elif esg_score >= 60:
            grade, color = 'C', (251, 146, 60)
        else:
            grade, color = 'D', (239, 68, 68)
        
        pdf.set_font('helvetica', 'B', 11)
        pdf.cell(50, 7, 'ESG Grade:', 0, 0)
        pdf.set_text_color(*color)
        pdf.cell(0, 7, grade, 0, 1)
        pdf.set_text_color(50, 50, 50)
        pdf.ln(3)
        
        # Compliance Status
        pdf.set_font('helvetica', '', 10)
        pdf.multi_cell(0, 6, 
            "This model optimization meets green computing standards and demonstrates commitment to "
            "sustainable AI practices. The energy reduction and carbon footprint improvements align "
            "with ESG reporting requirements and contribute to environmental goals."
        )
        pdf.ln(3)
        
        # Optimization Techniques Applied
        pdf.set_font('helvetica', 'B', 12)
        pdf.cell(0, 8, 'Optimization Techniques Applied:', 0, 1)
        pdf.set_font('helvetica', '', 10)
        
        if optimized_metrics.get('pruning_rate', 0) > 0:
            pdf.cell(10, 6, '', 0, 0)
            pdf.cell(0, 6, f"Pruning: {optimized_metrics['pruning_rate']:.0f}% sparsity", 0, 1)
        
        if optimized_metrics.get('quantization', False):
            pdf.cell(10, 6, '', 0, 0)
            pdf.cell(0, 6, 'Quantization: INT8 precision', 0, 1)
        
        if optimized_metrics.get('quantum', False):
            pdf.cell(10, 6, '', 0, 0)
            pdf.cell(0, 6, 'Quantum Hybrid: Enabled (experimental)', 0, 1)
        
        pdf.ln(5)
        
        # Disclaimer
        pdf.set_font('helvetica', 'I', 9)
        pdf.set_text_color(120, 120, 120)
        pdf.multi_cell(0, 5,
            "DISCLAIMER: This report contains estimated values based on standard models and simulations. "
            "Actual results may vary. This is not a substitute for professional sustainability audit. "
            "Consult with experts for production implementation and ESG reporting."
        )
        
        # Footer Credit
        pdf.ln(10)
        pdf.set_font('helvetica', 'B', 9)
        pdf.set_text_color(102, 126, 234)
        pdf.cell(0, 5, 'Created by Ary HH (aryhharyanto@proton.me)', 0, 1, 'C')
        pdf.set_font('helvetica', 'I', 8)
        pdf.set_text_color(120, 120, 120)
        # Final clean up
        pdf.set_y(-15)
        
        # Output logic
        try:
            # fpdf2 vs fpdf1 detection
            is_fpdf2 = hasattr(pdf, "output_bytearray") or hasattr(pdf, "output_binary_string")
            
            if is_fpdf2:
                # fpdf2 returns bytearray if no arguments
                pdf_output = pdf.output()
            else:
                # fpdf1 returns string with dest='S'
                pdf_output = pdf.output(dest='S')
                
            # Convert any result to standard immutable bytes
            if isinstance(pdf_output, str):
                pdf_bytes = pdf_output.encode('latin-1', errors='replace')
            elif isinstance(pdf_output, (bytes, bytearray)):
                pdf_bytes = bytes(pdf_output)
            else:
                # Last ditch effort for unknown types
                pdf_bytes = bytes(pdf.output(dest='S'))
                
            # Validation
            if not pdf_bytes.startswith(b"%PDF-"):
                raise ValueError("Invalid PDF header detected")
                
            return pdf_bytes
            
        except Exception as e:
            # Let it bubble up to app.py
            raise RuntimeError(f"PDF generation failed: {str(e)}")
            
    except Exception as e:
        # Outer catch for class or layout errors
        raise RuntimeError(f"Report layout failed: {str(e)}")

def generate_excel_report(
    config: Dict,
    original_metrics: Dict,
    optimized_metrics: Dict
) -> bytes:
    """
    Generate Excel report dengan multiple sheets
    
    Args:
        config: Configuration dict
        original_metrics: Original model metrics
        optimized_metrics: Optimized model metrics
    
    Returns:
        Excel file as bytes
    """
    output = io.BytesIO()
    
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        # Sheet 1: Summary
        summary_data = {
            'Metric': [
                'Energy Consumption (kWh)',
                'Carbon Footprint (kgCO2)',
                'Model Accuracy (%)',
                'ESG Score (/100)',
                'Model Parameters (M)',
                'Training Time (hours)',
            ],
            'Original': [
                original_metrics['energy'],
                original_metrics['carbon'],
                original_metrics['accuracy'],
                '-',
                original_metrics['params'],
                original_metrics['training_time'],
            ],
            'Optimized': [
                optimized_metrics['energy'],
                optimized_metrics['carbon'],
                optimized_metrics['accuracy'],
                optimized_metrics['esg_score'],
                '-',
                '-',
            ],
            'Change (%)': [
                f"-{optimized_metrics['energy_saving_pct']:.1f}%",
                f"-{optimized_metrics['carbon_saving_pct']:.1f}%",
                f"-{optimized_metrics['accuracy_loss']:.2f}%",
                '-',
                '-',
                '-',
            ]
        }
        df_summary = pd.DataFrame(summary_data)
        df_summary.to_excel(writer, sheet_name='Summary', index=False)
        
        # Sheet 2: Configuration
        config_data = {
            'Parameter': [
                'User/Developer',
                'Analysis Date',
                'Model Type',
                'Hardware Simulation',
                'Carbon Intensity (kgCO2/kWh)',
                'PUE Factor',
                'Energy Reduction Target (%)',
                'Max Accuracy Loss (%)',
            ],
            'Value': [
                config['user_name'],
                config['analysis_date'].strftime('%Y-%m-%d'),
                config['model_type'],
                config['hardware_sim'],
                config['carbon_intensity'],
                config['pue_factor'],
                config['energy_reduction_target'],
                config['accuracy_loss_max'],
            ]
        }
        df_config = pd.DataFrame(config_data)
        df_config.to_excel(writer, sheet_name='Configuration', index=False)
        
        # Sheet 3: Savings Breakdown
        savings_data = {
            'Category': [
                'Energy Saving',
                'Carbon Reduction',
                'Accuracy Loss',
                'Annual Carbon Savings',
                'Cost Savings (Estimated)',
            ],
            'Value': [
                f"{optimized_metrics['energy_saving_pct']:.1f}%",
                f"{optimized_metrics['carbon_saving_kg']:.2f} kgCO2",
                f"{optimized_metrics['accuracy_loss']:.2f}%",
                f"{optimized_metrics['carbon_saving_kg'] * 365:.0f} kgCO2/year",
                f"${(optimized_metrics['energy_saving_pct'] * original_metrics['energy'] * 0.15):.2f}",  # Assumed $0.15/kWh
            ],
            'Notes': [
                'Percentage reduction in energy consumption',
                'Total CO2 emissions avoided',
                'Trade-off in model accuracy',
                'Projected annual environmental impact',
                'Based on average electricity cost',
            ]
        }
        df_savings = pd.DataFrame(savings_data)
        df_savings.to_excel(writer, sheet_name='Savings', index=False)
        
        # Sheet 4: Recommendations
        recommendations_data = {
            'No': [i+1 for i in range(len(optimized_metrics['recommendations']))],
            'Title': [rec['title'] for rec in optimized_metrics['recommendations']],
            'Description': [rec['description'] for rec in optimized_metrics['recommendations']],
            'Impact': [rec['impact'] for rec in optimized_metrics['recommendations']],
        }
        df_recommendations = pd.DataFrame(recommendations_data)
        df_recommendations.to_excel(writer, sheet_name='Recommendations', index=False)
        
        # Sheet 5: ESG Compliance
        esg_data = {
            'Component': [
                'Overall ESG Score',
                'Environmental Impact',
                'Social Responsibility',
                'Governance',
                'Compliance Status',
            ],
            'Score/Status': [
                f"{optimized_metrics['esg_score']:.1f}/100",
                'Reduced carbon footprint',
                'Ethical AI practices',
                'Transparent reporting',
                'COMPLIANT' if optimized_metrics['esg_score'] >= 60 else 'NEEDS IMPROVEMENT',
            ],
            'Notes': [
                'Combined ESG performance metric',
                f"Carbon reduction: {optimized_metrics['carbon_saving_pct']:.1f}%",
                f"Accuracy maintained: {optimized_metrics['accuracy']:.1f}%",
                'Documented optimization process',
                'Based on green computing standards',
            ]
        }
        df_esg = pd.DataFrame(esg_data)
        df_esg.to_excel(writer, sheet_name='ESG_Compliance', index=False)
    
    output.seek(0)
    return output.getvalue()

def generate_csv_report(
    config: Dict,
    original_metrics: Dict,
    optimized_metrics: Dict
) -> bytes:
    """
    Generate CSV report untuk data analysis
    
    Args:
        config: Configuration dict
        original_metrics: Original model metrics
        optimized_metrics: Optimized model metrics
    
    Returns:
        CSV file as bytes
    """
    # Combine all data into one comprehensive CSV
    data = {
        'timestamp': [datetime.now().strftime('%Y-%m-%d %H:%M:%S')],
        'user': [config['user_name']],
        'model_type': [config['model_type']],
        'hardware': [config['hardware_sim']],
        'carbon_intensity': [config['carbon_intensity']],
        'energy_original_kwh': [original_metrics['energy']],
        'energy_optimized_kwh': [optimized_metrics['energy']],
        'energy_saving_pct': [optimized_metrics['energy_saving_pct']],
        'carbon_original_kg': [original_metrics['carbon']],
        'carbon_optimized_kg': [optimized_metrics['carbon']],
        'carbon_reduction_kg': [optimized_metrics['carbon_saving_kg']],
        'carbon_reduction_pct': [optimized_metrics['carbon_saving_pct']],
        'accuracy_original_pct': [original_metrics['accuracy']],
        'accuracy_optimized_pct': [optimized_metrics['accuracy']],
        'accuracy_loss_pct': [optimized_metrics['accuracy_loss']],
        'esg_score': [optimized_metrics['esg_score']],
        'pruning_rate': [optimized_metrics.get('pruning_rate', 0)],
        'quantization_enabled': [optimized_metrics.get('quantization', False)],
        'quantum_enabled': [optimized_metrics.get('quantum', False)],
        'model_params_millions': [original_metrics['params']],
        'training_time_hours': [original_metrics['training_time']],
        'annual_carbon_savings_kg': [optimized_metrics['carbon_saving_kg'] * 365],
    }
    
    df = pd.DataFrame(data)
    
    output = io.BytesIO()
    df.to_csv(output, index=False)
    output.seek(0)
    return output.getvalue()
