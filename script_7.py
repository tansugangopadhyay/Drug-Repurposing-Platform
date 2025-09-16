# 3. DRUG_DISEASE_INTERACTIONS.CSV - Complete interactions dataset
interactions_data = {
    'drug_id': [
        'drug_aspirin', 'drug_aspirin', 'drug_aspirin', 'drug_aspirin',
        'drug_metformin', 'drug_metformin', 'drug_metformin',
        'drug_dexamethasone', 'drug_dexamethasone', 'drug_dexamethasone',
        'drug_ibuprofen', 'drug_ibuprofen', 'drug_ibuprofen',
        'drug_penicillin', 'drug_penicillin',
        'drug_hydroxychloroquine', 'drug_hydroxychloroquine', 'drug_hydroxychloroquine',
        'drug_remdesivir', 'drug_remdesivir',
        'drug_warfarin', 'drug_warfarin', 'drug_warfarin',
        'drug_atorvastatin', 'drug_atorvastatin', 'drug_atorvastatin',
        'drug_lisinopril', 'drug_lisinopril', 'drug_lisinopril',
        'drug_omeprazole', 'drug_omeprazole',
        'drug_simvastatin', 'drug_simvastatin',
        'drug_amoxicillin', 'drug_amoxicillin',
        'drug_prednisone', 'drug_prednisone', 'drug_prednisone',
        'drug_losartan', 'drug_losartan',
        'drug_amlodipine', 'drug_amlodipine'
    ],
    'disease_id': [
        'disease_hypertension', 'disease_heart_failure', 'disease_alzheimers', 'disease_stroke',
        'disease_diabetes', 'disease_cancer', 'disease_obesity',
        'disease_covid19', 'disease_arthritis', 'disease_asthma',
        'disease_arthritis', 'disease_migraine', 'disease_hypertension',
        'disease_covid19', 'disease_arthritis',
        'disease_arthritis', 'disease_covid19', 'disease_cancer',
        'disease_covid19', 'disease_cancer',
        'disease_heart_failure', 'disease_stroke', 'disease_hypertension',
        'disease_hypertension', 'disease_heart_failure', 'disease_diabetes',
        'disease_hypertension', 'disease_heart_failure', 'disease_diabetes',
        'disease_cancer', 'disease_depression',
        'disease_hypertension', 'disease_heart_failure',
        'disease_covid19', 'disease_arthritis',
        'disease_arthritis', 'disease_asthma', 'disease_copd',
        'disease_hypertension', 'disease_heart_failure',
        'disease_hypertension', 'disease_heart_failure'
    ],
    'confidence_score': [
        0.82, 0.75, 0.65, 0.71, 0.95, 0.68, 0.62, 0.88, 0.91, 0.73,
        0.85, 0.58, 0.45, 0.35, 0.28, 0.78, 0.42, 0.51, 0.89, 0.67,
        0.83, 0.87, 0.56, 0.72, 0.69, 0.61, 0.89, 0.74, 0.72, 0.56,
        0.48, 0.76, 0.68, 0.32, 0.29, 0.84, 0.79, 0.75, 0.86, 0.77,
        0.81, 0.75
    ],
    'interaction_type': [
        'treats', 'treats', 'treats', 'treats', 'treats', 'treats', 'treats', 'treats', 'treats', 'treats',
        'treats', 'treats', 'contraindicated', 'ineffective', 'ineffective', 'treats', 'investigational', 'investigational',
        'treats', 'treats', 'treats', 'treats', 'treats', 'treats', 'treats', 'treats', 'treats', 'treats', 'treats',
        'treats', 'treats', 'treats', 'treats', 'ineffective', 'ineffective', 'treats', 'treats', 'treats',
        'treats', 'treats', 'treats', 'treats'
    ],
    'evidence_level': [
        'high', 'medium', 'low', 'medium', 'high', 'medium', 'medium', 'high', 'high', 'medium',
        'high', 'low', 'medium', 'low', 'low', 'medium', 'low', 'low', 'high', 'medium',
        'high', 'high', 'medium', 'medium', 'medium', 'medium', 'high', 'medium', 'medium', 'medium',
        'low', 'medium', 'medium', 'low', 'low', 'medium', 'medium', 'medium', 'high', 'medium',
        'high', 'medium'
    ],
    'clinical_phase': [
        'approved', 'approved', 'phase2', 'approved', 'approved', 'phase3', 'phase2', 'approved', 'approved', 'phase1',
        'approved', 'phase1', 'approved', 'failed', 'failed', 'approved', 'phase3', 'phase1', 'approved', 'phase2',
        'approved', 'approved', 'phase2', 'approved', 'approved', 'phase2', 'approved', 'approved', 'approved', 'phase2',
        'phase1', 'approved', 'approved', 'failed', 'failed', 'approved', 'approved', 'approved', 'approved', 'approved',
        'approved', 'approved'
    ]
}

df_interactions = pd.DataFrame(interactions_data)
df_interactions.to_csv(f'{csv_dest}/drug_disease_interactions.csv', index=False)

# 4. CLINICAL_TRIALS.CSV - Complete clinical trials dataset
np.random.seed(42)  # For reproducible results
trials_data = {
    'trial_id': [f'NCT{str(i).zfill(8)}' for i in range(10001, 10101)],  # 100 trials
    'title': [
        f'Study of {np.random.choice(df_drugs["drug_name"].tolist())} for {np.random.choice(df_diseases["disease_name"].tolist())}'
        for _ in range(100)
    ],
    'phase': np.random.choice(['Phase 1', 'Phase 2', 'Phase 3', 'Phase 4'], 100, p=[0.15, 0.35, 0.35, 0.15]),
    'status': np.random.choice(['Completed', 'Active', 'Recruiting', 'Terminated'], 100, p=[0.45, 0.25, 0.25, 0.05]),
    'participants': np.random.randint(20, 5000, 100),
    'start_date': pd.date_range('2015-01-01', '2024-12-31', periods=100).strftime('%Y-%m-%d'),
    'primary_endpoint': [
        f'Primary efficacy endpoint at {np.random.choice([28, 56, 90, 180])} days'
        for _ in range(100)
    ],
    'sponsor_type': np.random.choice(['Industry', 'Academic', 'Government'], 100, p=[0.6, 0.3, 0.1]),
    'study_design': np.random.choice(['Randomized Controlled Trial', 'Observational', 'Single Arm'], 100, p=[0.7, 0.2, 0.1])
}

df_trials = pd.DataFrame(trials_data)
df_trials.to_csv(f'{csv_dest}/clinical_trials.csv', index=False)

print("✅ Created drug_disease_interactions.csv and clinical_trials.csv")
print(f"   🔗 {len(df_interactions)} drug-disease interactions")
print(f"   📋 {len(df_trials)} clinical trials with comprehensive data")