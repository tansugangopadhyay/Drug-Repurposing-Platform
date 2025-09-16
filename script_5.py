# Data Loader Utility
data_loader_code = '''#!/usr/bin/env python3
"""
Data Loading Utilities for Drug Repurposing Platform
Complete data pipeline with preprocessing and validation
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
import os
import json
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
import logging
import warnings
warnings.filterwarnings('ignore')

class DrugRepurposingDataLoader:
    """
    Comprehensive data loader for drug repurposing platform with ML preprocessing
    """
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.drugs_df = None
        self.diseases_df = None
        self.interactions_df = None
        self.trials_df = None
        
        # Setup logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
    def create_sample_data(self) -> Dict[str, pd.DataFrame]:
        """Create comprehensive sample datasets for the platform"""
        
        self.logger.info("Creating sample datasets for drug repurposing platform...")
        
        # 1. DRUGS DATASET - Comprehensive drug properties
        drugs_data = {
            'drug_id': [
                'drug_aspirin', 'drug_metformin', 'drug_dexamethasone', 'drug_ibuprofen',
                'drug_penicillin', 'drug_hydroxychloroquine', 'drug_remdesivir', 'drug_warfarin',
                'drug_atorvastatin', 'drug_lisinopril', 'drug_omeprazole', 'drug_simvastatin',
                'drug_amoxicillin', 'drug_prednisone', 'drug_losartan', 'drug_amlodipine'
            ],
            'drug_name': [
                'Aspirin', 'Metformin', 'Dexamethasone', 'Ibuprofen',
                'Penicillin', 'Hydroxychloroquine', 'Remdesivir', 'Warfarin',
                'Atorvastatin', 'Lisinopril', 'Omeprazole', 'Simvastatin',
                'Amoxicillin', 'Prednisone', 'Losartan', 'Amlodipine'
            ],
            'pubchem_id': [
                '2244', '4091', '5743', '3672', '5904', '3652', '121304016', '54678486',
                '60823', '5362119', '4594', '54454', '33613', '5755', '3961', '2162'
            ],
            'molecular_formula': [
                'C9H8O4', 'C4H11N5', 'C22H29FO5', 'C13H18O2', 'C16H18N2O4S', 'C18H26ClN3O',
                'C27H35N6O8P', 'C19H16O4', 'C33H35FN2O5', 'C21H31N3O5', 'C17H19N3O3S',
                'C25H38O5', 'C16H19N3O5S', 'C21H28O5', 'C22H23ClN6O', 'C20H25N2O5'
            ],
            'molecular_weight': [
                180.16, 129.16, 392.46, 206.29, 334.4, 335.87, 602.58, 308.33,
                558.64, 405.49, 345.42, 418.57, 365.4, 360.44, 422.91, 408.44
            ],
            'mechanism_of_action': [
                'COX inhibitor', 'Biguanide', 'Glucocorticoid', 'COX inhibitor',
                'Beta-lactam', 'Antimalarial', 'RNA polymerase inhibitor', 'Vitamin K antagonist',
                'HMG-CoA reductase inhibitor', 'ACE inhibitor', 'Proton pump inhibitor', 'HMG-CoA reductase inhibitor',
                'Beta-lactam', 'Glucocorticoid', 'ARB', 'Calcium channel blocker'
            ],
            'indication': [
                'Anti-inflammatory', 'Diabetes', 'Immunosuppressant', 'Pain relief',
                'Antibiotic', 'Antimalarial', 'Antiviral', 'Anticoagulant',
                'Cholesterol', 'Hypertension', 'Acid reflux', 'Cholesterol',
                'Antibiotic', 'Immunosuppressant', 'Hypertension', 'Hypertension'
            ],
            'approval_year': [
                1897, 1957, 1958, 1961, 1942, 1955, 2020, 1954,
                1996, 1987, 1988, 1991, 1972, 1955, 1995, 1987
            ]
        }
        
        self.drugs_df = pd.DataFrame(drugs_data)
        
        # 2. DISEASES DATASET - Comprehensive disease information
        diseases_data = {
            'disease_id': [
                'disease_diabetes', 'disease_hypertension', 'disease_alzheimers', 'disease_cancer',
                'disease_covid19', 'disease_arthritis', 'disease_depression', 'disease_heart_failure',
                'disease_asthma', 'disease_stroke', 'disease_obesity', 'disease_osteoporosis',
                'disease_parkinsons', 'disease_epilepsy', 'disease_copd', 'disease_migraine'
            ],
            'disease_name': [
                'Type 2 Diabetes', 'Hypertension', "Alzheimer's Disease", 'Cancer',
                'COVID-19', 'Rheumatoid Arthritis', 'Depression', 'Heart Failure',
                'Asthma', 'Stroke', 'Obesity', 'Osteoporosis',
                "Parkinson's Disease", 'Epilepsy', 'COPD', 'Migraine'
            ],
            'icd_code': [
                'E11', 'I10', 'G30', 'C80', 'U07.1', 'M06', 'F33', 'I50',
                'J45', 'I64', 'E66', 'M80', 'G20', 'G40', 'J44', 'G43'
            ],
            'description': [
                'Metabolic disorder characterized by high blood sugar',
                'Elevated blood pressure condition',
                'Progressive neurodegenerative disorder',
                'Malignant neoplastic disease',
                'Coronavirus disease 2019',
                'Autoimmune inflammatory joint disease',
                'Major depressive disorder',
                'Heart pumping dysfunction',
                'Chronic respiratory condition with airway inflammation',
                'Cerebrovascular accident with brain tissue damage',
                'Excessive body weight and fat accumulation',
                'Bone density loss and fracture risk',
                'Progressive neurodegenerative movement disorder',
                'Recurrent seizure disorder',
                'Chronic obstructive pulmonary disease',
                'Recurrent severe headache disorder'
            ],
            'prevalence_percent': [
                10.5, 45.4, 6.2, 38.4, 15.2, 1.3, 8.4, 6.2,
                7.7, 2.8, 36.2, 10.3, 0.3, 0.5, 6.4, 12.0
            ],
            'mortality_rate': [
                0.045, 0.125, 0.83, 0.156, 0.018, 0.003, 0.014, 0.089,
                0.011, 0.087, 0.037, 0.02, 0.056, 0.003, 0.067, 0.001
            ]
        }
        
        self.diseases_df = pd.DataFrame(diseases_data)
        
        # 3. INTERACTIONS DATASET - Drug-disease interactions
        interactions_data = []
        
        # Predefined high-quality interactions
        predefined_interactions = [
            ('drug_aspirin', 'disease_hypertension', 0.82, 'treats', 'high'),
            ('drug_aspirin', 'disease_heart_failure', 0.75, 'treats', 'medium'),
            ('drug_aspirin', 'disease_alzheimers', 0.65, 'treats', 'low'),
            ('drug_metformin', 'disease_diabetes', 0.95, 'treats', 'high'),
            ('drug_metformin', 'disease_cancer', 0.68, 'treats', 'medium'),
            ('drug_dexamethasone', 'disease_covid19', 0.88, 'treats', 'high'),
            ('drug_dexamethasone', 'disease_arthritis', 0.91, 'treats', 'high'),
            ('drug_ibuprofen', 'disease_arthritis', 0.85, 'treats', 'high'),
            ('drug_remdesivir', 'disease_covid19', 0.89, 'treats', 'high'),
            ('drug_warfarin', 'disease_heart_failure', 0.83, 'treats', 'high'),
            ('drug_atorvastatin', 'disease_hypertension', 0.72, 'treats', 'medium'),
            ('drug_lisinopril', 'disease_hypertension', 0.89, 'treats', 'high'),
            ('drug_hydroxychloroquine', 'disease_arthritis', 0.78, 'treats', 'medium'),
            ('drug_prednisone', 'disease_arthritis', 0.84, 'treats', 'high'),
            ('drug_amlodipine', 'disease_hypertension', 0.81, 'treats', 'high')
        ]
        
        for drug_id, disease_id, confidence, interaction_type, evidence in predefined_interactions:
            interactions_data.append({
                'drug_id': drug_id,
                'disease_id': disease_id,
                'confidence_score': confidence,
                'interaction_type': interaction_type,
                'evidence_level': evidence,
                'clinical_phase': 'approved' if confidence > 0.8 else 'phase3' if confidence > 0.7 else 'phase2'
            })
        
        # Add some negative interactions
        negative_interactions = [
            ('drug_ibuprofen', 'disease_hypertension', 0.45, 'contraindicated', 'medium'),
            ('drug_penicillin', 'disease_covid19', 0.35, 'ineffective', 'low'),
            ('drug_hydroxychloroquine', 'disease_covid19', 0.42, 'investigational', 'low')
        ]
        
        for drug_id, disease_id, confidence, interaction_type, evidence in negative_interactions:
            interactions_data.append({
                'drug_id': drug_id,
                'disease_id': disease_id,
                'confidence_score': confidence,
                'interaction_type': interaction_type,
                'evidence_level': evidence,
                'clinical_phase': 'failed' if interaction_type == 'ineffective' else 'phase1'
            })
        
        self.interactions_df = pd.DataFrame(interactions_data)
        
        # 4. CLINICAL TRIALS DATASET
        trials_data = {
            'trial_id': [f'NCT{str(i).zfill(8)}' for i in range(10001, 10051)],
            'phase': np.random.choice(['Phase 1', 'Phase 2', 'Phase 3', 'Phase 4'], 50, p=[0.2, 0.3, 0.3, 0.2]),
            'status': np.random.choice(['Completed', 'Active', 'Recruiting'], 50, p=[0.4, 0.3, 0.3]),
            'participants': np.random.randint(50, 2000, 50),
            'drug_focus': np.random.choice(self.drugs_df['drug_name'].tolist(), 50),
            'disease_focus': np.random.choice(self.diseases_df['disease_name'].tolist(), 50)
        }
        
        self.trials_df = pd.DataFrame(trials_data)
        
        datasets = {
            'drugs': self.drugs_df,
            'diseases': self.diseases_df,
            'interactions': self.interactions_df,
            'trials': self.trials_df
        }
        
        self.logger.info(f"✅ Created comprehensive sample datasets:")
        self.logger.info(f"   🧬 {len(self.drugs_df)} drugs with molecular properties")
        self.logger.info(f"   🏥 {len(self.diseases_df)} diseases with epidemiological data")
        self.logger.info(f"   🔗 {len(self.interactions_df)} drug-disease interactions")
        self.logger.info(f"   📋 {len(self.trials_df)} clinical trials")
        
        return datasets
    
    def prepare_ml_features(self) -> Dict[str, pd.DataFrame]:
        """Prepare machine learning ready features"""
        
        self.logger.info("Preparing ML-ready feature datasets...")
        
        if self.drugs_df is None:
            self.create_sample_data()
        
        # DRUG FEATURES
        drug_features = []
        for _, drug in self.drugs_df.iterrows():
            features = {
                'drug_id': drug['drug_id'],
                # Normalized molecular properties
                'molecular_weight_norm': drug['molecular_weight'] / 1000,
                'approval_year_norm': (drug['approval_year'] - 1900) / 100,
                'has_pubchem': 1 if pd.notna(drug['pubchem_id']) else 0,
                # Encoded categorical features
                'mechanism_encoded': hash(drug['mechanism_of_action']) % 100,
                'indication_encoded': hash(drug['indication']) % 50,
                # Synthetic molecular descriptors
                'lipophilicity': np.random.uniform(0, 10),
                'bioavailability': np.random.uniform(0.1, 1.0),
                'toxicity_score': np.random.uniform(0, 5),
                'target_specificity': np.random.uniform(0, 1),
                'half_life_hours': np.random.uniform(0.5, 48),
                # Additional descriptors
                'polar_surface_area': np.random.uniform(20, 200),
                'hydrogen_bond_donors': np.random.randint(0, 10),
                'hydrogen_bond_acceptors': np.random.randint(0, 15),
                'rotatable_bonds': np.random.randint(0, 20)
            }
            drug_features.append(features)
        
        drug_features_df = pd.DataFrame(drug_features)
        
        # DISEASE FEATURES  
        disease_features = []
        for _, disease in self.diseases_df.iterrows():
            features = {
                'disease_id': disease['disease_id'],
                # Normalized epidemiological data
                'prevalence_norm': disease['prevalence_percent'] / 100,
                'mortality_norm': disease['mortality_rate'],
                'has_icd': 1 if pd.notna(disease['icd_code']) else 0,
                'description_length': len(disease['description']),
                # Synthetic disease characteristics
                'genetic_component': np.random.uniform(0, 1),
                'environmental_factors': np.random.uniform(0, 1),
                'age_of_onset': np.random.uniform(0, 100),
                'disease_complexity': np.random.uniform(1, 10),
                'treatment_difficulty': np.random.uniform(1, 5),
                # Additional disease features
                'chronic_vs_acute': np.random.choice([0, 1]),
                'inflammatory_component': np.random.uniform(0, 1),
                'metabolic_involvement': np.random.uniform(0, 1),
                'neurological_component': np.random.uniform(0, 1)
            }
            disease_features.append(features)
        
        disease_features_df = pd.DataFrame(disease_features)
        
        features = {
            'drug_features': drug_features_df,
            'disease_features': disease_features_df
        }
        
        self.logger.info(f"✅ Prepared ML features:")
        self.logger.info(f"   🧬 {len(drug_features_df.columns)-1} drug features per entity")
        self.logger.info(f"   🏥 {len(disease_features_df.columns)-1} disease features per entity")
        
        return features
    
    def create_training_dataset(self, test_size: float = 0.2, val_size: float = 0.1) -> Dict[str, np.ndarray]:
        """Create comprehensive training dataset for ML models"""
        
        self.logger.info("Creating training dataset for GAT model...")
        
        # Get features
        features = self.prepare_ml_features()
        drug_features_df = features['drug_features']
        disease_features_df = features['disease_features']
        
        # Create training pairs
        training_data = []
        
        # Positive examples from interactions
        positive_interactions = self.interactions_df[self.interactions_df['interaction_type'] == 'treats']
        for _, interaction in positive_interactions.iterrows():
            training_data.append({
                'drug_id': interaction['drug_id'],
                'disease_id': interaction['disease_id'],
                'label': 1,
                'confidence': interaction['confidence_score'],
                'source': 'positive_interaction'
            })
        
        # Negative examples from failed/contraindicated interactions  
        negative_interactions = self.interactions_df[
            self.interactions_df['interaction_type'].isin(['contraindicated', 'ineffective'])
        ]
        for _, interaction in negative_interactions.iterrows():
            training_data.append({
                'drug_id': interaction['drug_id'],
                'disease_id': interaction['disease_id'],
                'label': 0,
                'confidence': 1 - interaction['confidence_score'],
                'source': 'negative_interaction'
            })
        
        # Generate additional negative examples (random non-interacting pairs)
        all_drugs = self.drugs_df['drug_id'].tolist()
        all_diseases = self.diseases_df['disease_id'].tolist()
        
        existing_pairs = set()
        for _, interaction in self.interactions_df.iterrows():
            existing_pairs.add((interaction['drug_id'], interaction['disease_id']))
        
        # Add 150 random negative examples
        negative_count = 0
        while negative_count < 150:
            drug_id = np.random.choice(all_drugs)
            disease_id = np.random.choice(all_diseases)
            
            if (drug_id, disease_id) not in existing_pairs:
                training_data.append({
                    'drug_id': drug_id,
                    'disease_id': disease_id,
                    'label': 0,
                    'confidence': np.random.uniform(0.1, 0.4),
                    'source': 'random_negative'
                })
                existing_pairs.add((drug_id, disease_id))
                negative_count += 1
        
        training_df = pd.DataFrame(training_data)
        
        # Merge with features
        ml_dataset = training_df.merge(
            drug_features_df.add_prefix('drug_'), 
            left_on='drug_id', 
            right_on='drug_drug_id'
        ).merge(
            disease_features_df.add_prefix('disease_'), 
            left_on='disease_id', 
            right_on='disease_disease_id'
        )
        
        # Select feature columns
        feature_cols = [col for col in ml_dataset.columns 
                       if col not in ['drug_id', 'disease_id', 'label', 'confidence', 'source',
                                    'drug_drug_id', 'disease_disease_id']]
        
        X = ml_dataset[feature_cols].values
        y = ml_dataset['label'].values
        
        # Train/val/test split
        X_temp, X_test, y_temp, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42, stratify=y
        )
        
        val_size_adj = val_size / (1 - test_size)
        X_train, X_val, y_train, y_val = train_test_split(
            X_temp, y_temp, test_size=val_size_adj, random_state=42, stratify=y_temp
        )
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_val_scaled = scaler.transform(X_val)
        X_test_scaled = scaler.transform(X_test)
        
        dataset = {
            'X_train': X_train_scaled,
            'X_val': X_val_scaled,
            'X_test': X_test_scaled,
            'y_train': y_train,
            'y_val': y_val,
            'y_test': y_test,
            'feature_names': feature_cols,
            'scaler': scaler,
            'raw_data': ml_dataset
        }
        
        self.logger.info(f"✅ Created training dataset:")
        self.logger.info(f"   📊 Training samples: {len(X_train_scaled):,}")
        self.logger.info(f"   📊 Validation samples: {len(X_val_scaled):,}")  
        self.logger.info(f"   📊 Test samples: {len(X_test_scaled):,}")
        self.logger.info(f"   📊 Features: {len(feature_cols):,}")
        self.logger.info(f"   ⚖️ Positive/Negative ratio: {np.sum(y_train)}/{len(y_train)-np.sum(y_train)}")
        
        return dataset
    
    def create_knowledge_graph_triples(self) -> pd.DataFrame:
        """Create RDF-style triples for knowledge graph construction"""
        
        self.logger.info("Creating knowledge graph triples...")
        
        triples = []
        
        # Drug-Disease interactions
        for _, interaction in self.interactions_df.iterrows():
            triples.append({
                'subject': interaction['drug_id'],
                'predicate': interaction['interaction_type'],
                'object': interaction['disease_id'],
                'confidence': interaction['confidence_score'],
                'evidence_level': interaction['evidence_level'],
                'source': 'clinical_data'
            })
        
        # Drug-Drug similarities (based on mechanism of action)
        drugs_by_mechanism = self.drugs_df.groupby('mechanism_of_action')['drug_id'].apply(list).to_dict()
        
        for mechanism, drug_list in drugs_by_mechanism.items():
            for i in range(len(drug_list)):
                for j in range(i+1, min(i+3, len(drug_list))):  # Limit connections
                    similarity = np.random.uniform(0.6, 0.9)
                    triples.append({
                        'subject': drug_list[i],
                        'predicate': 'similar_mechanism',
                        'object': drug_list[j],
                        'confidence': similarity,
                        'evidence_level': 'high',
                        'source': 'molecular_data'
                    })
        
        # Disease-Disease comorbidities
        comorbidity_pairs = [
            ('disease_diabetes', 'disease_hypertension', 0.85),
            ('disease_diabetes', 'disease_heart_failure', 0.72),
            ('disease_hypertension', 'disease_stroke', 0.78),
            ('disease_arthritis', 'disease_depression', 0.65),
            ('disease_copd', 'disease_heart_failure', 0.68),
            ('disease_obesity', 'disease_diabetes', 0.82)
        ]
        
        for disease1, disease2, confidence in comorbidity_pairs:
            triples.append({
                'subject': disease1,
                'predicate': 'comorbid_with',
                'object': disease2,
                'confidence': confidence,
                'evidence_level': 'high',
                'source': 'epidemiological_data'
            })
        
        kg_triples_df = pd.DataFrame(triples)
        
        self.logger.info(f"✅ Created knowledge graph:")
        self.logger.info(f"   🕸️ {len(kg_triples_df):,} triples")
        self.logger.info(f"   🔗 {len(kg_triples_df['predicate'].unique())} relationship types")
        self.logger.info(f"   📊 Average confidence: {kg_triples_df['confidence'].mean():.3f}")
        
        return kg_triples_df
    
    def validate_data_quality(self) -> Dict[str, Dict]:
        """Comprehensive data quality validation"""
        
        self.logger.info("Validating data quality...")
        
        if self.drugs_df is None:
            self.create_sample_data()
        
        quality_report = {}
        
        # Drugs data quality
        quality_report['drugs'] = {
            'total_records': len(self.drugs_df),
            'missing_values': self.drugs_df.isnull().sum().to_dict(),
            'duplicate_ids': self.drugs_df['drug_id'].duplicated().sum(),
            'unique_mechanisms': self.drugs_df['mechanism_of_action'].nunique(),
            'completeness_score': (1 - self.drugs_df.isnull().sum().sum() / 
                                 (len(self.drugs_df) * len(self.drugs_df.columns))) * 100
        }
        
        # Diseases data quality
        quality_report['diseases'] = {
            'total_records': len(self.diseases_df),
            'missing_values': self.diseases_df.isnull().sum().to_dict(),
            'duplicate_ids': self.diseases_df['disease_id'].duplicated().sum(),
            'unique_icd_codes': self.diseases_df['icd_code'].nunique(),
            'completeness_score': (1 - self.diseases_df.isnull().sum().sum() / 
                                 (len(self.diseases_df) * len(self.diseases_df.columns))) * 100
        }
        
        # Interactions data quality
        quality_report['interactions'] = {
            'total_records': len(self.interactions_df),
            'missing_values': self.interactions_df.isnull().sum().to_dict(),
            'duplicate_pairs': self.interactions_df[['drug_id', 'disease_id']].duplicated().sum(),
            'confidence_stats': {
                'mean': self.interactions_df['confidence_score'].mean(),
                'std': self.interactions_df['confidence_score'].std(),
                'min': self.interactions_df['confidence_score'].min(),
                'max': self.interactions_df['confidence_score'].max()
            },
            'interaction_types': self.interactions_df['interaction_type'].value_counts().to_dict()
        }
        
        # Overall quality score
        overall_completeness = np.mean([
            quality_report['drugs']['completeness_score'],
            quality_report['diseases']['completeness_score'],
        ])
        
        quality_report['overall'] = {
            'completeness_score': overall_completeness,
            'quality_grade': 'Excellent' if overall_completeness >= 95 else 
                           'Good' if overall_completeness >= 85 else 
                           'Fair' if overall_completeness >= 75 else 'Poor'
        }
        
        self.logger.info(f"✅ Data quality validation complete:")
        self.logger.info(f"   📊 Overall Quality: {quality_report['overall']['quality_grade']}")
        self.logger.info(f"   📊 Completeness: {overall_completeness:.1f}%")
        
        return quality_report
    
    def export_datasets(self, output_dir: str = "exported_data"):
        """Export all datasets to CSV files"""
        
        os.makedirs(output_dir, exist_ok=True)
        
        if self.drugs_df is None:
            self.create_sample_data()
        
        # Export raw datasets
        self.drugs_df.to_csv(f'{output_dir}/drugs.csv', index=False)
        self.diseases_df.to_csv(f'{output_dir}/diseases.csv', index=False)
        self.interactions_df.to_csv(f'{output_dir}/drug_disease_interactions.csv', index=False)
        self.trials_df.to_csv(f'{output_dir}/clinical_trials.csv', index=False)
        
        # Export processed features
        features = self.prepare_ml_features()
        features['drug_features'].to_csv(f'{output_dir}/drug_features.csv', index=False)
        features['disease_features'].to_csv(f'{output_dir}/disease_features.csv', index=False)
        
        # Export knowledge graph
        kg_triples = self.create_knowledge_graph_triples()
        kg_triples.to_csv(f'{output_dir}/knowledge_graph_triples.csv', index=False)
        
        # Export training data
        ml_dataset = self.create_training_dataset()
        training_df = pd.DataFrame({
            'drug_id': ml_dataset['raw_data']['drug_id'],
            'disease_id': ml_dataset['raw_data']['disease_id'],
            'label': ml_dataset['raw_data']['label'],
            'confidence': ml_dataset['raw_data']['confidence'],
            'split': np.random.choice(['train', 'val', 'test'], 
                                    len(ml_dataset['raw_data']), 
                                    p=[0.7, 0.15, 0.15])
        })
        training_df.to_csv(f'{output_dir}/training_data.csv', index=False)
        
        # Export data summary
        quality_report = self.validate_data_quality()
        data_summary = {
            'datasets': {
                'drugs': len(self.drugs_df),
                'diseases': len(self.diseases_df),
                'interactions': len(self.interactions_df),
                'trials': len(self.trials_df)
            },
            'quality_report': quality_report,
            'export_timestamp': pd.Timestamp.now().isoformat()
        }
        
        with open(f'{output_dir}/data_summary.json', 'w') as f:
            json.dump(data_summary, f, indent=2, default=str)
        
        self.logger.info(f"✅ Exported all datasets to '{output_dir}/':")
        self.logger.info(f"   📄 8 CSV files + 1 JSON summary")

def main():
    """Example usage of the data loader"""
    
    print("🧬 DRUG REPURPOSING PLATFORM - DATA LOADER")
    print("=" * 60)
    
    # Initialize loader
    loader = DrugRepurposingDataLoader()
    
    # Create and validate data
    datasets = loader.create_sample_data()
    quality_report = loader.validate_data_quality()
    
    # Prepare ML features
    features = loader.prepare_ml_features()
    
    # Create training dataset
    ml_data = loader.create_training_dataset()
    
    # Create knowledge graph
    kg_triples = loader.create_knowledge_graph_triples()
    
    # Export everything
    loader.export_datasets("complete_datasets")
    
    print("\\n🎉 DATA LOADING COMPLETE!")
    print(f"✅ Quality Grade: {quality_report['overall']['quality_grade']}")
    print(f"✅ ML Dataset: {len(ml_data['X_train']):,} training samples")
    print(f"✅ Knowledge Graph: {len(kg_triples):,} triples")
    print(f"✅ All datasets exported to 'complete_datasets/'")
    print("=" * 60)

if __name__ == "__main__":
    main()
'''

with open(f'{ml_dest}/data_loader_utility.py', 'w') as f:
    f.write(data_loader_code)

print("✅ Created Data Loader Utility")
print("   📄 Comprehensive data pipeline")
print("   📄 ML feature engineering")
print("   📄 Knowledge graph triple generation")
print("   📄 Data quality validation framework")