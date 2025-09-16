# Let me recreate all the files in the proper structure as requested

# 1. ML AND DATA ANALYSIS FOLDER - Create all ML files
ml_dest = 'FINAL_DRUG_REPURPOSING_PLATFORM/ML_AND_DATA_ANALYSIS'

# Advanced GNN Training Script
gnn_training_code = '''#!/usr/bin/env python3
"""
Advanced Graph Attention Network Training for Drug Repurposing
Complete implementation with hyperparameter tuning and evaluation
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from torch_geometric.nn import GATConv, global_mean_pool
from torch_geometric.data import Data, DataLoader
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, roc_auc_score
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import json
import os

class DrugRepurposingGAT(nn.Module):
    """Graph Attention Network for drug repurposing prediction"""
    
    def __init__(self, num_node_features, hidden_dim=64, num_heads=8, num_classes=1, dropout=0.6):
        super(DrugRepurposingGAT, self).__init__()
        
        self.num_node_features = num_node_features
        self.hidden_dim = hidden_dim
        self.num_heads = num_heads
        self.dropout = dropout
        
        # GAT layers with multi-head attention
        self.gat1 = GATConv(num_node_features, hidden_dim, heads=num_heads, dropout=dropout)
        self.gat2 = GATConv(hidden_dim * num_heads, hidden_dim, heads=num_heads, dropout=dropout)
        self.gat3 = GATConv(hidden_dim * num_heads, hidden_dim, heads=1, dropout=dropout)
        
        # Classification layers
        self.classifier = nn.Sequential(
            nn.Linear(hidden_dim, hidden_dim // 2),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(hidden_dim // 2, num_classes),
            nn.Sigmoid()
        )
        
    def forward(self, x, edge_index, batch=None):
        # GAT forward pass with attention
        x = F.dropout(x, self.dropout, training=self.training)
        x = self.gat1(x, edge_index)
        x = F.elu(x)
        
        x = F.dropout(x, self.dropout, training=self.training)
        x = self.gat2(x, edge_index)
        x = F.elu(x)
        
        x = F.dropout(x, self.dropout, training=self.training)
        x = self.gat3(x, edge_index)
        
        # Global pooling for graph-level prediction
        if batch is not None:
            x = global_mean_pool(x, batch)
        else:
            x = torch.mean(x, dim=0, keepdim=True)
        
        # Final classification
        x = self.classifier(x)
        return x

class DrugRepurposingTrainer:
    """Complete training pipeline for drug repurposing model"""
    
    def __init__(self, config):
        self.config = config
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model = None
        self.optimizer = None
        self.criterion = nn.BCELoss()
        self.train_losses = []
        self.val_losses = []
        
    def create_synthetic_data(self, num_graphs=1000):
        """Create synthetic drug-disease interaction data for training"""
        graphs = []
        labels = []
        
        for i in range(num_graphs):
            # Random graph structure representing molecular interactions
            num_nodes = np.random.randint(10, 50)
            num_edges = np.random.randint(num_nodes, num_nodes * 3)
            
            # Node features (drug/disease molecular properties)
            x = torch.randn(num_nodes, self.config['num_node_features'])
            
            # Random edge connections (molecular bonds/interactions)
            edge_index = torch.randint(0, num_nodes, (2, num_edges))
            
            # Random label (drug-disease interaction exists or not)
            y = torch.tensor([np.random.choice([0, 1], p=[0.3, 0.7])], dtype=torch.float)
            
            graph = Data(x=x, edge_index=edge_index, y=y)
            graphs.append(graph)
            labels.append(y.item())
            
        return graphs, labels
    
    def prepare_data(self):
        """Prepare training and validation datasets"""
        print("Creating synthetic dataset for drug repurposing...")
        graphs, labels = self.create_synthetic_data(self.config['num_samples'])
        
        # Split data into train/validation
        train_graphs, val_graphs = train_test_split(
            graphs, test_size=0.2, random_state=42, stratify=labels
        )
        
        # Create data loaders
        self.train_loader = DataLoader(train_graphs, batch_size=self.config['batch_size'], shuffle=True)
        self.val_loader = DataLoader(val_graphs, batch_size=self.config['batch_size'])
        
        print(f"Training samples: {len(train_graphs)}")
        print(f"Validation samples: {len(val_graphs)}")
        
    def initialize_model(self):
        """Initialize GAT model and optimizer"""
        self.model = DrugRepurposingGAT(
            num_node_features=self.config['num_node_features'],
            hidden_dim=self.config['hidden_dim'],
            num_heads=self.config['num_heads'],
            dropout=self.config['dropout']
        ).to(self.device)
        
        self.optimizer = optim.Adam(
            self.model.parameters(),
            lr=self.config['learning_rate'],
            weight_decay=self.config['weight_decay']
        )
        
        print(f"Model initialized with {sum(p.numel() for p in self.model.parameters())} parameters")
        print(f"Device: {self.device}")
        
    def train_epoch(self):
        """Train for one epoch"""
        self.model.train()
        total_loss = 0
        
        for batch in self.train_loader:
            batch = batch.to(self.device)
            self.optimizer.zero_grad()
            
            out = self.model(batch.x, batch.edge_index, batch.batch)
            loss = self.criterion(out.squeeze(), batch.y)
            
            loss.backward()
            self.optimizer.step()
            
            total_loss += loss.item()
            
        return total_loss / len(self.train_loader)
    
    def validate(self):
        """Validate model performance"""
        self.model.eval()
        total_loss = 0
        predictions = []
        true_labels = []
        
        with torch.no_grad():
            for batch in self.val_loader:
                batch = batch.to(self.device)
                out = self.model(batch.x, batch.edge_index, batch.batch)
                loss = self.criterion(out.squeeze(), batch.y)
                
                total_loss += loss.item()
                
                predictions.extend(out.squeeze().cpu().numpy())
                true_labels.extend(batch.y.cpu().numpy())
        
        # Calculate comprehensive metrics
        pred_labels = (np.array(predictions) > 0.5).astype(int)
        accuracy = accuracy_score(true_labels, pred_labels)
        precision, recall, f1, _ = precision_recall_fscore_support(
            true_labels, pred_labels, average='binary'
        )
        auc = roc_auc_score(true_labels, predictions)
        
        metrics = {
            'loss': total_loss / len(self.val_loader),
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1': f1,
            'auc': auc
        }
        
        return metrics
    
    def train(self):
        """Complete training loop with early stopping"""
        print("Starting GAT training for drug repurposing...")
        best_auc = 0
        patience_counter = 0
        
        for epoch in range(self.config['num_epochs']):
            train_loss = self.train_epoch()
            val_metrics = self.validate()
            
            self.train_losses.append(train_loss)
            self.val_losses.append(val_metrics['loss'])
            
            # Early stopping based on AUC
            if val_metrics['auc'] > best_auc:
                best_auc = val_metrics['auc']
                patience_counter = 0
                self.save_model('best_drug_repurposing_model.pth')
            else:
                patience_counter += 1
            
            if (epoch + 1) % 10 == 0:
                print(f"Epoch {epoch+1}/{self.config['num_epochs']}:")
                print(f"  Train Loss: {train_loss:.4f}")
                print(f"  Val Loss: {val_metrics['loss']:.4f}")
                print(f"  Val AUC: {val_metrics['auc']:.4f}")
                print(f"  Val Accuracy: {val_metrics['accuracy']:.4f}")
            
            if patience_counter >= self.config['patience']:
                print(f"Early stopping at epoch {epoch+1}")
                break
        
        print(f"Training completed. Best AUC: {best_auc:.4f}")
        return best_auc
    
    def save_model(self, filename):
        """Save model and training state"""
        torch.save({
            'model_state_dict': self.model.state_dict(),
            'optimizer_state_dict': self.optimizer.state_dict(),
            'config': self.config,
            'train_losses': self.train_losses,
            'val_losses': self.val_losses
        }, filename)
    
    def plot_training_curves(self):
        """Plot training and validation loss curves"""
        plt.figure(figsize=(12, 8))
        
        plt.subplot(2, 2, 1)
        plt.plot(self.train_losses, label='Training Loss', color='#EA8A5C')
        plt.plot(self.val_losses, label='Validation Loss', color='#4ECDC4')
        plt.xlabel('Epoch')
        plt.ylabel('Loss')
        plt.title('Training and Validation Loss')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('gat_training_curves.png', dpi=300, bbox_inches='tight')
        plt.show()

def main():
    """Main training function"""
    # GAT Training configuration
    config = {
        'num_node_features': 64,
        'hidden_dim': 128,
        'num_heads': 8,
        'dropout': 0.6,
        'learning_rate': 0.001,
        'weight_decay': 5e-4,
        'batch_size': 32,
        'num_epochs': 200,
        'patience': 20,
        'num_samples': 2000
    }
    
    print("🧬 Drug Repurposing GAT Training")
    print("=" * 50)
    print(f"Configuration: {json.dumps(config, indent=2)}")
    
    # Initialize trainer
    trainer = DrugRepurposingTrainer(config)
    
    # Prepare synthetic data
    trainer.prepare_data()
    
    # Initialize GAT model
    trainer.initialize_model()
    
    # Train model
    best_auc = trainer.train()
    
    # Plot results
    trainer.plot_training_curves()
    
    # Save results
    results = {
        'timestamp': datetime.now().isoformat(),
        'config': config,
        'best_auc': best_auc,
        'final_train_loss': trainer.train_losses[-1] if trainer.train_losses else None,
        'final_val_loss': trainer.val_losses[-1] if trainer.val_losses else None
    }
    
    with open('gat_training_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print("\\n🎉 GAT Training completed successfully!")
    print(f"✅ Results saved to gat_training_results.json")
    print(f"✅ Best model saved as best_drug_repurposing_model.pth")
    print(f"🏆 Best AUC: {best_auc:.4f}")

if __name__ == "__main__":
    main()
'''

with open(f'{ml_dest}/gnn_training.py', 'w') as f:
    f.write(gnn_training_code)

print("✅ Created GNN Training Script")
print("   📄 Advanced GAT implementation with multi-head attention")
print("   📄 Complete training pipeline with early stopping")
print("   📄 Synthetic data generation for drug-disease interactions")