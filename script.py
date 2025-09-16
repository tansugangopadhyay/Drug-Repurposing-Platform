import os
import shutil

# Create the proper folder structure as requested
# Remove existing and create fresh structure
if os.path.exists('FINAL_DRUG_REPURPOSING_PLATFORM'):
    shutil.rmtree('FINAL_DRUG_REPURPOSING_PLATFORM')

# Create main folders as requested
os.makedirs('FINAL_DRUG_REPURPOSING_PLATFORM/ML_AND_DATA_ANALYSIS', exist_ok=True)
os.makedirs('FINAL_DRUG_REPURPOSING_PLATFORM/CSV_AND_TRAINING_DATA', exist_ok=True)
os.makedirs('FINAL_DRUG_REPURPOSING_PLATFORM/COMPLETE_WEB_APPLICATION', exist_ok=True)

print("✅ Created proper folder structure as requested")
print("📁 FINAL_DRUG_REPURPOSING_PLATFORM/")
print("   ├── 📁 ML_AND_DATA_ANALYSIS/")
print("   ├── 📁 CSV_AND_TRAINING_DATA/") 
print("   └── 📁 COMPLETE_WEB_APPLICATION/")