# 5. DRUG_FEATURES.CSV - ML-ready drug features
drug_features_data = []

for _, drug in df_drugs.iterrows():
    features = {
        'drug_id': drug['drug_id'],
        'molecular_weight_norm': drug['molecular_weight'] / 1000,  # Normalized
        'approval_year_norm': (drug['approval_year'] - 1900) / 100,  # Normalized
        'has_pubchem_id': 1 if pd.notna(drug['pubchem_id']) else 0,
        'mechanism_encoded': hash(drug['mechanism_of_action']) % 100,  # Hash encoding
        'indication_encoded': hash(drug['indication']) % 50,
        'bioavailability': drug['bioavailability'],
        'half_life_norm': drug['half_life_hours'] / 48,  # Normalized
        'protein_binding': drug['protein_binding'],
        'solubility_encoded': {'high': 3, 'medium': 2, 'low': 1}[drug['solubility_class']],
        # Additional synthetic molecular descriptors
        'lipophilicity_score': np.random.uniform(0, 10),
        'polar_surface_area': np.random.uniform(20, 200),
        'hydrogen_donors': np.random.randint(0, 10),
        'hydrogen_acceptors': np.random.randint(0, 15),
        'rotatable_bonds': np.random.randint(0, 20),
        'aromatic_rings': np.random.randint(0, 5),
        'toxicity_score': np.random.uniform(0, 5),
        'druglikeness_score': np.random.uniform(0.1, 1.0),
        'blood_brain_barrier': np.random.uniform(0, 1),
        'cyp_inhibition': np.random.uniform(0, 1)
    }
    drug_features_data.append(features)

df_drug_features = pd.DataFrame(drug_features_data)
df_drug_features.to_csv(f'{csv_dest}/drug_features.csv', index=False)

# 6. DISEASE_FEATURES.CSV - ML-ready disease features  
disease_features_data = []

for _, disease in df_diseases.iterrows():
    features = {
        'disease_id': disease['disease_id'],
        'prevalence_norm': disease['prevalence_percent'] / 100,
        'mortality_norm': disease['mortality_rate'],
        'has_icd_code': 1 if pd.notna(disease['icd_code']) else 0,
        'description_length': len(disease['description']),
        'burden_dalys_norm': disease['global_burden_dalys'] / 50000,  # Normalized
        'age_onset_norm': disease['age_of_onset_avg'] / 100,  # Normalized
        'genetic_component': disease['genetic_component'],
        'chronic_encoded': {'chronic': 1, 'acute': 0, 'both': 0.5}[disease['chronic_vs_acute']],
        # Additional synthetic disease features
        'inflammatory_component': np.random.uniform(0, 1),
        'metabolic_involvement': np.random.uniform(0, 1),
        'neurological_component': np.random.uniform(0, 1),
        'autoimmune_component': np.random.uniform(0, 1),
        'infectious_component': np.random.uniform(0, 1),
        'cancer_related': np.random.uniform(0, 1),
        'cardiovascular_related': np.random.uniform(0, 1),
        'respiratory_related': np.random.uniform(0, 1),
        'endocrine_related': np.random.uniform(0, 1),
        'treatment_complexity': np.random.uniform(1, 10)
    }
    disease_features_data.append(features)

df_disease_features = pd.DataFrame(disease_features_data)
df_disease_features.to_csv(f'{csv_dest}/disease_features.csv', index=False)

print("✅ Created ML-ready feature datasets")
print(f"   🧬 drug_features.csv with {len(df_drug_features.columns)-1} features per drug")
print(f"   🏥 disease_features.csv with {len(df_disease_features.columns)-1} features per disease")