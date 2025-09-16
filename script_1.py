# Copy ML and Data Analysis files to proper folder
import shutil
import os

# 1. ML AND DATA ANALYSIS FOLDER
ml_analysis_dest = 'FINAL_DRUG_REPURPOSING_PLATFORM/ML_AND_DATA_ANALYSIS'

# Copy ML training script
shutil.copy2('complete_drug_repurposing_platform/ml_models/training/gnn_training.py', 
             f'{ml_analysis_dest}/gnn_training.py')

# Copy model evaluation script  
shutil.copy2('complete_drug_repurposing_platform/ml_models/evaluation/model_evaluation.py',
             f'{ml_analysis_dest}/model_evaluation.py')

# Copy data analysis notebook
shutil.copy2('complete_drug_repurposing_platform/ml_models/notebooks/data_analysis.py',
             f'{ml_analysis_dest}/data_analysis_notebook.py')

# Copy data loader utility
shutil.copy2('complete_drug_repurposing_platform/datasets/sample_data/data_loader.py',
             f'{ml_analysis_dest}/data_loader_utility.py')

print("✅ Copied ML and Data Analysis files:")
print("   📄 gnn_training.py - Advanced GAT training")
print("   📄 model_evaluation.py - Comprehensive evaluation")  
print("   📄 data_analysis_notebook.py - Complete data analysis")
print("   📄 data_loader_utility.py - Data loading utilities")