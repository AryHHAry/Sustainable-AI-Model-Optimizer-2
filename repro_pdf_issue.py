
import sys
import os
from datetime import datetime

# Add current directory to path
sys.path.append(os.getcwd())

from report_generator import generate_pdf_report

def test_pdf_gen():

    try:
        print("Attempting to generate PDF...")
        # Mocking config and metrics
        config = {
            'user_name': 'Test User',
            'analysis_date': datetime.now(),
            'model_type': 'PyTorch',
            'hardware_sim': 'GPU'
        }
        original = {'energy': 1.0, 'carbon': 0.5, 'accuracy': 95.0, 'params': 100}
        optimized = {
            'energy': 0.8, 'carbon': 0.4, 'accuracy': 94.0, 
            'energy_saving_pct': 20.0, 'carbon_saving_kg': 0.1, 
            'carbon_saving_pct': 20.0, 'accuracy_loss': 1.0, 
            'esg_score': 90.0,
            'recommendations': [{'title': 'Test', 'description': 'Test description'}]
        }

        # Check the logic of generate_pdf_report
        # We can't easily run it if no fpdf is installed, but we can check the return type
        # if we mock the FPDF import.
        
        result = generate_pdf_report(config, original, optimized)
        print(f"Result type: {type(result)}")
        
        if isinstance(result, bytes):
            print("SUCCESS: generate_pdf_report returned bytes.")
        else:
            print(f"FAILURE: generate_pdf_report returned {type(result)} instead of bytes.")
            
    except Exception as e:
        print(f"Caught exception: {e}")

if __name__ == "__main__":
    test_pdf_gen()
