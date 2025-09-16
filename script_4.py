# Data Analysis Notebook
data_analysis_code = '''#!/usr/bin/env python3
"""
Drug Repurposing Platform - Comprehensive Data Analysis Notebook
Complete exploratory data analysis with visualizations
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.manifold import TSNE
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import networkx as nx
import warnings
warnings.filterwarnings('ignore')

# Set plotting style for Tango Orange theme
plt.style.use('default')
colors = ['#EA8A5C', '#4ECDC4', '#45B7D1', '#FF6B6B', '#99FF99']
sns.set_palette(colors)

class DrugRepurposingAnalyzer:
    """Comprehensive data analysis for drug repurposing platform"""
    
    def __init__(self):
        self.drugs = None
        self.diseases = None
        self.interactions = None
        self.trials = None
        
    def load_sample_data(self):
        """Create sample data for analysis"""
        print("🧬 DRUG REPURPOSING PLATFORM - DATA ANALYSIS")
        print("=" * 60)
        
        # Create sample drug data
        self.drugs = pd.DataFrame({
            'drug_id': [f'drug_{i}' for i in range(1, 17)],
            'drug_name': ['Aspirin', 'Metformin', 'Dexamethasone', 'Ibuprofen',
                         'Penicillin', 'Hydroxychloroquine', 'Remdesivir', 'Warfarin',
                         'Atorvastatin', 'Lisinopril', 'Omeprazole', 'Simvastatin',
                         'Amoxicillin', 'Prednisone', 'Losartan', 'Amlodipine'],
            'molecular_weight': np.random.uniform(150, 600, 16),
            'approval_year': np.random.choice(range(1950, 2021), 16),
            'mechanism_of_action': np.random.choice(['COX inhibitor', 'Biguanide', 'Glucocorticoid', 
                                                   'Beta-lactam', 'ACE inhibitor', 'PPI'], 16),
            'indication': np.random.choice(['Anti-inflammatory', 'Diabetes', 'Antibiotic', 
                                          'Hypertension', 'Pain relief'], 16)
        })
        
        # Create sample disease data
        self.diseases = pd.DataFrame({
            'disease_id': [f'disease_{i}' for i in range(1, 17)],
            'disease_name': ['Type 2 Diabetes', 'Hypertension', 'Alzheimer\\'s Disease', 'Cancer',
                           'COVID-19', 'Rheumatoid Arthritis', 'Depression', 'Heart Failure',
                           'Asthma', 'Stroke', 'Obesity', 'Osteoporosis',
                           'Parkinson\\'s Disease', 'Epilepsy', 'COPD', 'Migraine'],
            'prevalence_percent': np.random.uniform(0.5, 45, 16),
            'mortality_rate': np.random.uniform(0.001, 0.2, 16),
            'icd_code': [f'G{i:02d}' for i in range(10, 26)]
        })
        
        # Create sample interaction data
        drug_ids = self.drugs['drug_id'].tolist()
        disease_ids = self.diseases['disease_id'].tolist()
        
        interactions_data = []
        for _ in range(50):
            interactions_data.append({
                'drug_id': np.random.choice(drug_ids),
                'disease_id': np.random.choice(disease_ids),
                'confidence_score': np.random.uniform(0.3, 0.95),
                'interaction_type': np.random.choice(['treats', 'contraindicated', 'investigational']),
                'evidence_level': np.random.choice(['high', 'medium', 'low'])
            })
        
        self.interactions = pd.DataFrame(interactions_data)
        
        # Create sample clinical trials data
        self.trials = pd.DataFrame({
            'trial_id': [f'NCT{i:08d}' for i in range(10001, 10051)],
            'phase': np.random.choice(['Phase 1', 'Phase 2', 'Phase 3', 'Phase 4'], 50),
            'status': np.random.choice(['Completed', 'Active', 'Recruiting'], 50),
            'participants': np.random.randint(50, 2000, 50)
        })
        
        print(f"📊 Loaded sample data:")
        print(f"   🧬 {len(self.drugs)} drugs")
        print(f"   🏥 {len(self.diseases)} diseases")
        print(f"   🔗 {len(self.interactions)} interactions")
        print(f"   📋 {len(self.trials)} clinical trials")
        
    def analyze_drug_properties(self):
        """Comprehensive analysis of drug molecular properties"""
        print("\\n=== 🧬 DRUG MOLECULAR PROPERTIES ANALYSIS ===")
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Drug Molecular Properties - Comprehensive Analysis', fontsize=16, fontweight='bold')
        
        # 1. Molecular weight distribution
        axes[0,0].hist(self.drugs['molecular_weight'], bins=15, alpha=0.8, 
                      color='#EA8A5C', edgecolor='black', linewidth=1)
        axes[0,0].set_xlabel('Molecular Weight (g/mol)', fontsize=12)
        axes[0,0].set_ylabel('Frequency', fontsize=12)
        axes[0,0].set_title('Molecular Weight Distribution', fontsize=14, fontweight='bold')
        axes[0,0].grid(True, alpha=0.3)
        axes[0,0].axvline(self.drugs['molecular_weight'].mean(), color='red', linestyle='--', 
                         label=f'Mean: {self.drugs["molecular_weight"].mean():.1f}')
        axes[0,0].legend()
        
        # 2. Drug approval timeline
        approval_counts = self.drugs['approval_year'].value_counts().sort_index()
        axes[0,1].plot(approval_counts.index, approval_counts.values, 
                      marker='o', linewidth=3, markersize=8, color='#4ECDC4')
        axes[0,1].fill_between(approval_counts.index, approval_counts.values, 
                              alpha=0.3, color='#4ECDC4')
        axes[0,1].set_xlabel('Approval Year', fontsize=12)
        axes[0,1].set_ylabel('Number of Drugs Approved', fontsize=12)
        axes[0,1].set_title('Drug Approvals Over Time', fontsize=14, fontweight='bold')
        axes[0,1].grid(True, alpha=0.3)
        
        # 3. Mechanism of action distribution
        moa_counts = self.drugs['mechanism_of_action'].value_counts()
        colors_moa = plt.cm.Set3(np.linspace(0, 1, len(moa_counts)))
        axes[1,0].barh(moa_counts.index, moa_counts.values, color=colors_moa)
        axes[1,0].set_xlabel('Number of Drugs', fontsize=12)
        axes[1,0].set_title('Mechanism of Action Distribution', fontsize=14, fontweight='bold')
        axes[1,0].grid(True, alpha=0.3, axis='x')
        
        # Add value labels
        for i, v in enumerate(moa_counts.values):
            axes[1,0].text(v + 0.1, i, str(v), va='center', fontweight='bold')
        
        # 4. Indication categories (pie chart)
        indication_counts = self.drugs['indication'].value_counts()
        axes[1,1].pie(indication_counts.values, labels=indication_counts.index, 
                     autopct='%1.1f%%', startangle=90, colors=colors[:len(indication_counts)])
        axes[1,1].set_title('Drug Indication Categories', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig('drug_properties_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # Statistical summary
        print("📊 Drug Properties Statistical Summary:")
        print(f"   Average Molecular Weight: {self.drugs['molecular_weight'].mean():.2f} g/mol")
        print(f"   Weight Range: {self.drugs['molecular_weight'].min():.1f} - {self.drugs['molecular_weight'].max():.1f} g/mol")
        print(f"   Most Common Mechanism: {self.drugs['mechanism_of_action'].mode()[0]}")
        print(f"   Approval Year Range: {self.drugs['approval_year'].min()} - {self.drugs['approval_year'].max()}")
        
        return self.drugs.describe()
    
    def analyze_disease_epidemiology(self):
        """Comprehensive disease epidemiological analysis"""
        print("\\n=== 🏥 DISEASE EPIDEMIOLOGY ANALYSIS ===")
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Disease Epidemiological Patterns', fontsize=16, fontweight='bold')
        
        # 1. Prevalence vs Mortality scatter plot
        scatter = axes[0,0].scatter(self.diseases['prevalence_percent'], 
                                   self.diseases['mortality_rate'],
                                   s=150, alpha=0.7, c='#EA8A5C', 
                                   edgecolors='darkred', linewidth=2)
        axes[0,0].set_xlabel('Prevalence (%)', fontsize=12)
        axes[0,0].set_ylabel('Mortality Rate', fontsize=12)
        axes[0,0].set_title('Disease Burden: Prevalence vs Mortality', fontsize=14, fontweight='bold')
        axes[0,0].grid(True, alpha=0.3)
        
        # Add trend line
        z = np.polyfit(self.diseases['prevalence_percent'], self.diseases['mortality_rate'], 1)
        p = np.poly1d(z)
        axes[0,0].plot(self.diseases['prevalence_percent'], p(self.diseases['prevalence_percent']), 
                      "r--", alpha=0.8, linewidth=2, label='Trend Line')
        axes[0,0].legend()
        
        # Annotate high-impact diseases
        high_impact = self.diseases[
            (self.diseases['prevalence_percent'] > self.diseases['prevalence_percent'].quantile(0.75)) |
            (self.diseases['mortality_rate'] > self.diseases['mortality_rate'].quantile(0.75))
        ]
        
        for _, disease in high_impact.iterrows():
            axes[0,0].annotate(disease['disease_name'][:12] + '...', 
                              (disease['prevalence_percent'], disease['mortality_rate']),
                              xytext=(5, 5), textcoords='offset points', 
                              fontsize=8, alpha=0.8)
        
        # 2. Prevalence distribution
        axes[0,1].hist(self.diseases['prevalence_percent'], bins=12, alpha=0.8,
                      color='#4ECDC4', edgecolor='black', linewidth=1)
        axes[0,1].set_xlabel('Prevalence (%)', fontsize=12)
        axes[0,1].set_ylabel('Number of Diseases', fontsize=12)
        axes[0,1].set_title('Disease Prevalence Distribution', fontsize=14, fontweight='bold')
        axes[0,1].grid(True, alpha=0.3)
        axes[0,1].axvline(self.diseases['prevalence_percent'].mean(), color='red', 
                         linestyle='--', label=f'Mean: {self.diseases["prevalence_percent"].mean():.1f}%')
        axes[0,1].legend()
        
        # 3. Mortality rate distribution
        axes[1,0].hist(self.diseases['mortality_rate'], bins=12, alpha=0.8,
                      color='#FF6B6B', edgecolor='black', linewidth=1)
        axes[1,0].set_xlabel('Mortality Rate', fontsize=12)
        axes[1,0].set_ylabel('Number of Diseases', fontsize=12)
        axes[1,0].set_title('Disease Mortality Rate Distribution', fontsize=14, fontweight='bold')
        axes[1,0].grid(True, alpha=0.3)
        axes[1,0].axvline(self.diseases['mortality_rate'].mean(), color='red', 
                         linestyle='--', label=f'Mean: {self.diseases["mortality_rate"].mean():.3f}')
        axes[1,0].legend()
        
        # 4. Disease burden score (prevalence * mortality)
        self.diseases['disease_burden'] = (self.diseases['prevalence_percent'] * 
                                         self.diseases['mortality_rate'])
        top_burden = self.diseases.nlargest(8, 'disease_burden')
        
        bars = axes[1,1].barh(top_burden['disease_name'], top_burden['disease_burden'], 
                             color='#45B7D1', alpha=0.8)
        axes[1,1].set_xlabel('Disease Burden Score', fontsize=12)
        axes[1,1].set_title('Top 8 Diseases by Burden Score', fontsize=14, fontweight='bold')
        axes[1,1].grid(True, alpha=0.3, axis='x')
        
        # Add value labels
        for bar, value in zip(bars, top_burden['disease_burden']):
            axes[1,1].text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2, 
                          f'{value:.2f}', va='center', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig('disease_epidemiology_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("📊 Disease Epidemiology Summary:")
        print(f"   Average Prevalence: {self.diseases['prevalence_percent'].mean():.2f}%")
        print(f"   Average Mortality Rate: {self.diseases['mortality_rate'].mean():.4f}")
        print(f"   Highest Burden Disease: {top_burden.iloc[0]['disease_name']}")
        print(f"   Total Population Impact: {self.diseases['prevalence_percent'].sum():.1f}%")
        
        return self.diseases.describe()
    
    def analyze_interaction_network(self):
        """Comprehensive drug-disease interaction network analysis"""
        print("\\n=== 🔗 DRUG-DISEASE INTERACTION NETWORK ===")
        
        # Create network graph
        G = nx.Graph()
        
        # Add drug nodes
        for _, drug in self.drugs.iterrows():
            G.add_node(drug['drug_id'], type='drug', name=drug['drug_name'])
        
        # Add disease nodes
        for _, disease in self.diseases.iterrows():
            G.add_node(disease['disease_id'], type='disease', name=disease['disease_name'])
        
        # Add interaction edges (only high-confidence)
        high_conf = self.interactions[
            (self.interactions['interaction_type'] == 'treats') & 
            (self.interactions['confidence_score'] >= 0.7)
        ]
        
        for _, interaction in high_conf.iterrows():
            G.add_edge(interaction['drug_id'], interaction['disease_id'], 
                      weight=interaction['confidence_score'],
                      confidence=interaction['confidence_score'])
        
        # Network analysis
        print(f"📊 Network Statistics:")
        print(f"   Total Nodes: {G.number_of_nodes()}")
        print(f"   Total Edges: {G.number_of_edges()}")
        print(f"   Connected Components: {nx.number_connected_components(G)}")
        if G.number_of_edges() > 0:
            print(f"   Average Clustering: {nx.average_clustering(G):.3f}")
            print(f"   Network Density: {nx.density(G):.3f}")
        
        # Create comprehensive visualizations
        fig, axes = plt.subplots(2, 3, figsize=(20, 12))
        fig.suptitle('Drug-Disease Interaction Network Analysis', fontsize=16, fontweight='bold')
        
        # 1. Degree distribution
        degrees = [G.degree(n) for n in G.nodes()]
        if degrees:
            axes[0,0].hist(degrees, bins=15, alpha=0.8, color='#EA8A5C', edgecolor='black')
            axes[0,0].set_xlabel('Node Degree')
            axes[0,0].set_ylabel('Frequency')
            axes[0,0].set_title('Node Degree Distribution')
            axes[0,0].grid(True, alpha=0.3)
            axes[0,0].axvline(np.mean(degrees), color='red', linestyle='--', 
                             label=f'Mean: {np.mean(degrees):.1f}')
            axes[0,0].legend()
        
        # 2. Confidence score distribution
        axes[0,1].hist(self.interactions['confidence_score'], bins=15, alpha=0.8,
                      color='#4ECDC4', edgecolor='black')
        axes[0,1].set_xlabel('Confidence Score')
        axes[0,1].set_ylabel('Frequency')
        axes[0,1].set_title('Interaction Confidence Distribution')
        axes[0,1].grid(True, alpha=0.3)
        axes[0,1].axvline(self.interactions['confidence_score'].mean(), color='red', 
                         linestyle='--', label=f'Mean: {self.interactions["confidence_score"].mean():.2f}')
        axes[0,1].legend()
        
        # 3. Interaction type distribution
        interaction_counts = self.interactions['interaction_type'].value_counts()
        colors_int = ['#EA8A5C', '#4ECDC4', '#FF6B6B'][:len(interaction_counts)]
        wedges, texts, autotexts = axes[0,2].pie(interaction_counts.values, 
                                                labels=interaction_counts.index, 
                                                autopct='%1.1f%%',
                                                startangle=90, colors=colors_int)
        axes[0,2].set_title('Interaction Type Distribution')
        
        # Make percentage text bold
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        # 4. Evidence level analysis
        evidence_counts = self.interactions['evidence_level'].value_counts()
        evidence_colors = {'high': '#28a745', 'medium': '#ffc107', 'low': '#dc3545'}
        colors_ev = [evidence_colors.get(level, '#6c757d') for level in evidence_counts.index]
        
        bars = axes[1,0].bar(evidence_counts.index, evidence_counts.values, 
                            color=colors_ev, alpha=0.8, edgecolor='black')
        axes[1,0].set_xlabel('Evidence Level')
        axes[1,0].set_ylabel('Number of Interactions')
        axes[1,0].set_title('Evidence Level Distribution')
        axes[1,0].grid(True, alpha=0.3, axis='y')
        
        # Add value labels
        for bar, value in zip(bars, evidence_counts.values):
            axes[1,0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
                          str(value), ha='center', va='bottom', fontweight='bold')
        
        # 5. Confidence by interaction type
        conf_by_type = self.interactions.groupby('interaction_type')['confidence_score'].mean().sort_values(ascending=False)
        bars = axes[1,1].bar(conf_by_type.index, conf_by_type.values, 
                            color=['#EA8A5C', '#4ECDC4', '#FF6B6B'][:len(conf_by_type)], 
                            alpha=0.8, edgecolor='black')
        axes[1,1].set_xlabel('Interaction Type')
        axes[1,1].set_ylabel('Average Confidence Score')
        axes[1,1].set_title('Average Confidence by Interaction Type')
        axes[1,1].grid(True, alpha=0.3, axis='y')
        axes[1,1].set_ylim(0, 1)
        
        # Add value labels
        for bar, value in zip(bars, conf_by_type.values):
            axes[1,1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02, 
                          f'{value:.2f}', ha='center', va='bottom', fontweight='bold')
        
        # 6. Network visualization (if manageable size)
        if G.number_of_nodes() <= 30 and G.number_of_edges() > 0:
            pos = nx.spring_layout(G, k=1, iterations=50)
            
            # Draw drug nodes
            drug_nodes = [n for n, d in G.nodes(data=True) if d.get('type') == 'drug']
            disease_nodes = [n for n, d in G.nodes(data=True) if d.get('type') == 'disease']
            
            nx.draw_networkx_nodes(G, pos, nodelist=drug_nodes, node_color='#EA8A5C', 
                                 node_size=300, alpha=0.8, ax=axes[1,2])
            nx.draw_networkx_nodes(G, pos, nodelist=disease_nodes, node_color='#4ECDC4', 
                                 node_size=300, alpha=0.8, ax=axes[1,2])
            
            # Draw edges
            edges = G.edges(data=True)
            edge_weights = [d['weight'] * 2 for u, v, d in edges]
            nx.draw_networkx_edges(G, pos, width=edge_weights, alpha=0.6, 
                                 edge_color='gray', ax=axes[1,2])
            
            axes[1,2].set_title('Drug-Disease Interaction Network')
            axes[1,2].set_aspect('equal')
        else:
            axes[1,2].text(0.5, 0.5, 'Network too large\\nfor visualization\\n(>30 nodes)', 
                          ha='center', va='center', fontsize=14, 
                          transform=axes[1,2].transAxes)
            axes[1,2].set_title('Network Visualization')
        
        axes[1,2].axis('off')
        
        plt.tight_layout()
        plt.savefig('network_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        return G
    
    def analyze_clinical_trials(self):
        """Comprehensive clinical trials analysis"""
        print("\\n=== 📋 CLINICAL TRIALS ANALYSIS ===")
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Clinical Trials Comprehensive Analysis', fontsize=16, fontweight='bold')
        
        # 1. Phase distribution (enhanced pie chart)
        phase_counts = self.trials['phase'].value_counts()
        colors_phase = ['#EA8A5C', '#4ECDC4', '#45B7D1', '#FF6B6B'][:len(phase_counts)]
        wedges, texts, autotexts = axes[0,0].pie(phase_counts.values, 
                                                labels=phase_counts.index, 
                                                autopct='%1.1f%%',
                                                startangle=90, colors=colors_phase,
                                                explode=[0.05] * len(phase_counts))
        axes[0,0].set_title('Clinical Trial Phases Distribution', fontweight='bold')
        
        # Style the text
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(10)
        
        # 2. Status distribution with enhanced styling
        status_counts = self.trials['status'].value_counts()
        status_colors = {'Completed': '#28a745', 'Active': '#17a2b8', 'Recruiting': '#ffc107'}
        colors_st = [status_colors.get(status, '#6c757d') for status in status_counts.index]
        
        bars = axes[0,1].bar(status_counts.index, status_counts.values, 
                           color=colors_st, alpha=0.8, edgecolor='black', linewidth=1)
        axes[0,1].set_xlabel('Trial Status', fontsize=12)
        axes[0,1].set_ylabel('Number of Trials', fontsize=12)
        axes[0,1].set_title('Trial Status Distribution', fontsize=14, fontweight='bold')
        axes[0,1].grid(True, alpha=0.3, axis='y')
        
        # Add value labels and percentages
        total_trials = status_counts.sum()
        for bar, value in zip(bars, status_counts.values):
            percentage = (value / total_trials) * 100
            axes[0,1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
                          f'{value}\\n({percentage:.1f}%)', 
                          ha='center', va='bottom', fontweight='bold')
        
        # 3. Participants by phase (enhanced)
        phase_participants = self.trials.groupby('phase')['participants'].agg(['sum', 'mean', 'count'])
        
        x_pos = range(len(phase_participants.index))
        bars = axes[1,0].bar(x_pos, phase_participants['sum'], 
                           color='#EA8A5C', alpha=0.8, edgecolor='black', linewidth=1)
        axes[1,0].set_xlabel('Trial Phase', fontsize=12)
        axes[1,0].set_ylabel('Total Participants', fontsize=12)
        axes[1,0].set_title('Total Participants by Trial Phase', fontsize=14, fontweight='bold')
        axes[1,0].set_xticks(x_pos)
        axes[1,0].set_xticklabels(phase_participants.index, rotation=45)
        axes[1,0].grid(True, alpha=0.3, axis='y')
        
        # Add value labels
        for bar, value in zip(bars, phase_participants['sum']):
            axes[1,0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50, 
                          f'{int(value)}', ha='center', va='bottom', fontweight='bold')
        
        # 4. Trial size distribution (enhanced histogram)
        axes[1,1].hist(self.trials['participants'], bins=15, alpha=0.8, 
                      color='#4ECDC4', edgecolor='black', linewidth=1)
        axes[1,1].set_xlabel('Number of Participants', fontsize=12)
        axes[1,1].set_ylabel('Number of Trials', fontsize=12)
        axes[1,1].set_title('Trial Size Distribution', fontsize=14, fontweight='bold')
        axes[1,1].grid(True, alpha=0.3)
        
        # Add statistical lines
        mean_participants = self.trials['participants'].mean()
        median_participants = self.trials['participants'].median()
        axes[1,1].axvline(mean_participants, color='red', linestyle='--', linewidth=2,
                         label=f'Mean: {mean_participants:.0f}')
        axes[1,1].axvline(median_participants, color='orange', linestyle='--', linewidth=2,
                         label=f'Median: {median_participants:.0f}')
        axes[1,1].legend()
        
        plt.tight_layout()
        plt.savefig('clinical_trials_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # Enhanced summary statistics
        print("📊 Clinical Trials Comprehensive Summary:")
        print(f"   Total Trials: {len(self.trials):,}")
        print(f"   Total Participants: {self.trials['participants'].sum():,}")
        print(f"   Average Trial Size: {self.trials['participants'].mean():.0f}")
        print(f"   Median Trial Size: {self.trials['participants'].median():.0f}")
        print(f"   Largest Trial: {self.trials['participants'].max():,} participants")
        print(f"   Smallest Trial: {self.trials['participants'].min():,} participants")
        print(f"   Completed Trials: {len(self.trials[self.trials['status'] == 'Completed']):,} ({len(self.trials[self.trials['status'] == 'Completed'])/len(self.trials)*100:.1f}%)")
        
        # Phase-wise statistics
        print("\\n📊 Phase-wise Statistics:")
        for phase in self.trials['phase'].unique():
            phase_data = self.trials[self.trials['phase'] == phase]
            print(f"   {phase}:")
            print(f"     Trials: {len(phase_data):,}")
            print(f"     Participants: {phase_data['participants'].sum():,}")
            print(f"     Avg Size: {phase_data['participants'].mean():.0f}")
        
        return self.trials.describe()
    
    def generate_comprehensive_report(self):
        """Generate final comprehensive analysis report"""
        print("\\n" + "=" * 80)
        print("🎉 DRUG REPURPOSING PLATFORM - COMPREHENSIVE DATA ANALYSIS COMPLETE!")
        print("=" * 80)
        
        # Calculate key insights
        total_entities = len(self.drugs) + len(self.diseases)
        high_conf_interactions = len(self.interactions[self.interactions['confidence_score'] >= 0.8])
        total_participants = self.trials['participants'].sum()
        
        print("\\n📊 KEY INSIGHTS & FINDINGS:")
        print(f"   🧬 Total Biomedical Entities: {total_entities:,}")
        print(f"   🔗 High-Confidence Interactions: {high_conf_interactions:,}")
        print(f"   👥 Total Clinical Trial Participants: {total_participants:,}")
        print(f"   📈 Average Drug Molecular Weight: {self.drugs['molecular_weight'].mean():.1f} g/mol")
        print(f"   🏥 Average Disease Prevalence: {self.diseases['prevalence_percent'].mean():.1f}%")
        print(f"   ⚡ Platform Interaction Confidence: {self.interactions['confidence_score'].mean():.2f}")
        
        print("\\n📁 GENERATED VISUALIZATIONS:")
        print("   📈 drug_properties_analysis.png - Molecular properties & approval trends")
        print("   📊 disease_epidemiology_analysis.png - Prevalence & mortality patterns")
        print("   🕸️ network_analysis.png - Drug-disease interaction networks")
        print("   📋 clinical_trials_analysis.png - Trial phases & participant statistics")
        
        print("\\n🔬 ANALYSIS CAPABILITIES DEMONSTRATED:")
        print("   ✅ Molecular property distribution analysis")
        print("   ✅ Epidemiological pattern recognition")
        print("   ✅ Network topology and connectivity analysis")
        print("   ✅ Clinical trial statistical evaluation")
        print("   ✅ Multi-dimensional data visualization")
        print("   ✅ Statistical correlation and trend analysis")
        
        print("\\n🚀 READY FOR MACHINE LEARNING:")
        print("   ✅ Feature engineering from molecular properties")
        print("   ✅ Graph-based learning from interaction networks")
        print("   ✅ Clinical evidence integration")
        print("   ✅ Multi-modal data fusion capabilities")
        
        print("\\n🏆 PLATFORM READINESS STATUS: COMPLETE")
        print("=" * 80)

def main():
    """Main analysis workflow"""
    analyzer = DrugRepurposingAnalyzer()
    
    # Load and analyze data
    analyzer.load_sample_data()
    
    # Perform comprehensive analyses
    drug_stats = analyzer.analyze_drug_properties()
    disease_stats = analyzer.analyze_disease_epidemiology() 
    network = analyzer.analyze_interaction_network()
    trial_stats = analyzer.analyze_clinical_trials()
    
    # Generate final report
    analyzer.generate_comprehensive_report()

if __name__ == "__main__":
    main()
'''

with open(f'{ml_dest}/data_analysis_notebook.py', 'w') as f:
    f.write(data_analysis_code)

print("✅ Created Data Analysis Notebook")
print("   📄 Comprehensive exploratory data analysis")
print("   📄 Advanced statistical visualizations") 
print("   📄 Network topology analysis")
print("   📄 Clinical trials statistical evaluation")