# 7. TRAINING_DATA.CSV - Complete training dataset for ML models
training_data = []

# Create positive examples from 'treats' interactions
positive_interactions = df_interactions[df_interactions['interaction_type'] == 'treats']
for _, interaction in positive_interactions.iterrows():
    training_data.append({
        'drug_id': interaction['drug_id'],
        'disease_id': interaction['disease_id'],
        'label': 1,
        'confidence': interaction['confidence_score'],
        'evidence_level': interaction['evidence_level'],
        'clinical_phase': interaction['clinical_phase'],
        'split': np.random.choice(['train', 'val', 'test'], p=[0.7, 0.15, 0.15])
    })

# Create negative examples from other interaction types
negative_interactions = df_interactions[df_interactions['interaction_type'] != 'treats']
for _, interaction in negative_interactions.iterrows():
    training_data.append({
        'drug_id': interaction['drug_id'],
        'disease_id': interaction['disease_id'],
        'label': 0,
        'confidence': 1 - interaction['confidence_score'],  # Inverse confidence
        'evidence_level': interaction['evidence_level'],
        'clinical_phase': interaction['clinical_phase'],
        'split': np.random.choice(['train', 'val', 'test'], p=[0.7, 0.15, 0.15])
    })

# Generate additional random negative examples
all_drugs = df_drugs['drug_id'].tolist()
all_diseases = df_diseases['disease_id'].tolist()

existing_pairs = set()
for _, interaction in df_interactions.iterrows():
    existing_pairs.add((interaction['drug_id'], interaction['disease_id']))

# Add 150 random negative examples
for _ in range(150):
    drug_id = np.random.choice(all_drugs)
    disease_id = np.random.choice(all_diseases)
    
    if (drug_id, disease_id) not in existing_pairs:
        training_data.append({
            'drug_id': drug_id,
            'disease_id': disease_id,
            'label': 0,
            'confidence': np.random.uniform(0.1, 0.4),
            'evidence_level': 'low',
            'clinical_phase': 'none',
            'split': np.random.choice(['train', 'val', 'test'], p=[0.7, 0.15, 0.15])
        })
        existing_pairs.add((drug_id, disease_id))

df_training = pd.DataFrame(training_data)
df_training.to_csv(f'{csv_dest}/training_data.csv', index=False)

# 8. KNOWLEDGE_GRAPH_TRIPLES.CSV - RDF-style triples for graph construction
kg_triples = []

# Drug-Disease interactions from our interaction data
for _, interaction in df_interactions.iterrows():
    kg_triples.append({
        'subject': interaction['drug_id'],
        'predicate': interaction['interaction_type'],
        'object': interaction['disease_id'],
        'confidence': interaction['confidence_score'],
        'evidence_level': interaction['evidence_level'],
        'source': 'clinical_interactions'
    })

# Drug-Drug similarities based on mechanism of action
mechanism_groups = df_drugs.groupby('mechanism_of_action')['drug_id'].apply(list).to_dict()

for mechanism, drug_list in mechanism_groups.items():
    for i in range(len(drug_list)):
        for j in range(i+1, min(i+4, len(drug_list))):  # Limit connections
            similarity = np.random.uniform(0.6, 0.9)
            kg_triples.append({
                'subject': drug_list[i],
                'predicate': 'similar_mechanism',
                'object': drug_list[j],
                'confidence': similarity,
                'evidence_level': 'high',
                'source': 'molecular_similarity'
            })

# Drug-Drug similarities based on indication
indication_groups = df_drugs.groupby('indication')['drug_id'].apply(list).to_dict()

for indication, drug_list in indication_groups.items():
    for i in range(len(drug_list)):
        for j in range(i+1, min(i+3, len(drug_list))):
            similarity = np.random.uniform(0.5, 0.8)
            kg_triples.append({
                'subject': drug_list[i],
                'predicate': 'similar_indication',
                'object': drug_list[j],
                'confidence': similarity,
                'evidence_level': 'medium',
                'source': 'therapeutic_similarity'
            })

# Disease-Disease comorbidities (evidence-based pairs)
comorbidity_pairs = [
    ('disease_diabetes', 'disease_hypertension', 0.85, 'high'),
    ('disease_diabetes', 'disease_heart_failure', 0.72, 'high'),
    ('disease_diabetes', 'disease_obesity', 0.82, 'high'),
    ('disease_hypertension', 'disease_stroke', 0.78, 'high'),
    ('disease_hypertension', 'disease_heart_failure', 0.68, 'medium'),
    ('disease_arthritis', 'disease_depression', 0.65, 'medium'),
    ('disease_copd', 'disease_heart_failure', 0.68, 'medium'),
    ('disease_alzheimers', 'disease_depression', 0.58, 'medium'),
    ('disease_cancer', 'disease_depression', 0.55, 'medium'),
    ('disease_asthma', 'disease_copd', 0.62, 'medium')
]

for disease1, disease2, confidence, evidence in comorbidity_pairs:
    kg_triples.append({
        'subject': disease1,
        'predicate': 'comorbid_with',
        'object': disease2,
        'confidence': confidence,
        'evidence_level': evidence,
        'source': 'epidemiological_data'
    })

# Drug-Target relationships (synthetic but realistic)
target_relationships = [
    ('drug_aspirin', 'target_cox1', 0.95, 'inhibits'),
    ('drug_aspirin', 'target_cox2', 0.85, 'inhibits'), 
    ('drug_metformin', 'target_ampk', 0.92, 'activates'),
    ('drug_atorvastatin', 'target_hmgcoa_reductase', 0.98, 'inhibits'),
    ('drug_lisinopril', 'target_ace', 0.96, 'inhibits'),
    ('drug_warfarin', 'target_vitamin_k', 0.94, 'antagonizes'),
    ('drug_omeprazole', 'target_proton_pump', 0.97, 'inhibits')
]

for drug, target, confidence, interaction in target_relationships:
    kg_triples.append({
        'subject': drug,
        'predicate': interaction,
        'object': target,
        'confidence': confidence,
        'evidence_level': 'high',
        'source': 'molecular_targets'
    })

df_kg_triples = pd.DataFrame(kg_triples)
df_kg_triples.to_csv(f'{csv_dest}/knowledge_graph_triples.csv', index=False)

print("✅ Created training data and knowledge graph files")
print(f"   🤖 training_data.csv with {len(df_training)} training examples")
print(f"   🕸️ knowledge_graph_triples.csv with {len(df_kg_triples)} triples")