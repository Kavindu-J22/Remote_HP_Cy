#!/usr/bin/env python3
"""
Voiceprint Tuplets Dataset Loader - 5000 Tuplets Version
Load and process the 5000 tuplets dataset for speaker verification training
"""

import csv
import random
from typing import List, Dict, Tuple, Optional
from collections import defaultdict

class VoiceprintTupletsDataset5000:
    """
    Load and process 5000 voiceprint tuplets dataset
    
    Features:
    - Load CSV dataset
    - Generate batches for training
    - Filter by speaker, session, authenticity
    - Compute statistics
    - Export train/val/test splits
    """
    
    def __init__(self, csv_path: str, audio_base_path: Optional[str] = None):
        """
        Initialize dataset loader
        
        Args:
            csv_path: Path to CSV file
            audio_base_path: Optional base path for audio files
        """
        self.csv_path = csv_path
        self.audio_base_path = audio_base_path
        self.tuplets = []
        self.speakers = set()
        self.sessions = set()
        
        self._load_csv()
    
    def _load_csv(self):
        """Load CSV file"""
        print(f"📂 Loading dataset from {self.csv_path}...")
        
        with open(self.csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Convert numeric fields
                row['match_label'] = int(row['match_label'])
                row['synthetic_detection'] = int(row['synthetic_detection'])
                row['replay_detection'] = int(row['replay_detection'])
                row['speaker_confidence'] = float(row['speaker_confidence'])
                
                self.tuplets.append(row)
                self.speakers.add(row['anchor_speaker_id'])
                self.sessions.add(row['session_id'])
        
        print(f"✅ Loaded {len(self.tuplets)} tuplets")
        print(f"   Speakers: {len(self.speakers)}")
        print(f"   Sessions: {len(self.sessions)}")
    
    @property
    def num_tuplets(self) -> int:
        """Total number of tuplets"""
        return len(self.tuplets)
    
    @property
    def num_positive(self) -> int:
        """Number of positive matches"""
        return sum(1 for t in self.tuplets if t['match_label'] == 1)
    
    @property
    def num_negative(self) -> int:
        """Number of negative mismatches"""
        return sum(1 for t in self.tuplets if t['match_label'] == 0)
    
    def get_tuplet(self, idx: int) -> Dict:
        """Get single tuplet by index"""
        if idx >= len(self.tuplets):
            raise IndexError(f"Index {idx} out of range")
        
        row = self.tuplets[idx]
        return {
            'anchor': {
                'speaker_id': row['anchor_speaker_id'],
                'audio_path': row['anchor_audio_path']
            },
            'positive': {
                'speaker_id': row['positive_speaker_id'],
                'audio_path': row['positive_audio_path']
            },
            'negative': {
                'speaker_id': row['negative_speaker_id'],
                'audio_path': row['negative_audio_path']
            },
            'match_label': row['match_label'],
            'voice_authenticity': row['voice_authenticity'],
            'synthetic_detection': row['synthetic_detection'],
            'replay_detection': row['replay_detection'],
            'speaker_confidence': row['speaker_confidence'],
            'audio_quality': row['audio_quality'],
            'timestamp': row['timestamp'],
            'session_id': row['session_id']
        }
    
    def get_batch(self, batch_size: int = 32, shuffle: bool = True) -> List[Dict]:
        """Generate batch of tuplets"""
        indices = list(range(len(self.tuplets)))
        if shuffle:
            random.shuffle(indices)
        
        batch = []
        for idx in indices[:batch_size]:
            batch.append(self.get_tuplet(idx))
        
        return batch
    
    def get_by_speaker(self, speaker_id: str) -> List[Dict]:
        """Get all tuplets for a specific speaker"""
        tuplets = []
        for idx, row in enumerate(self.tuplets):
            if row['anchor_speaker_id'] == speaker_id:
                tuplets.append(self.get_tuplet(idx))
        return tuplets
    
    def get_by_session(self, session_id: str) -> List[Dict]:
        """Get all tuplets for a specific session"""
        tuplets = []
        for idx, row in enumerate(self.tuplets):
            if row['session_id'] == session_id:
                tuplets.append(self.get_tuplet(idx))
        return tuplets
    
    def get_authentic_only(self) -> List[Dict]:
        """Get only authentic tuplets"""
        tuplets = []
        for idx, row in enumerate(self.tuplets):
            if row['voice_authenticity'] == 'authentic':
                tuplets.append(self.get_tuplet(idx))
        return tuplets
    
    def get_high_confidence(self, threshold: float = 0.90) -> List[Dict]:
        """Get tuplets with confidence above threshold"""
        tuplets = []
        for idx, row in enumerate(self.tuplets):
            if float(row['speaker_confidence']) >= threshold:
                tuplets.append(self.get_tuplet(idx))
        return tuplets
    
    def get_statistics(self) -> Dict:
        """Compute dataset statistics"""
        positive = [t for t in self.tuplets if t['match_label'] == 1]
        negative = [t for t in self.tuplets if t['match_label'] == 0]
        
        avg_pos_conf = sum(float(t['speaker_confidence']) for t in positive) / len(positive) if positive else 0
        avg_neg_conf = sum(float(t['speaker_confidence']) for t in negative) / len(negative) if negative else 0
        
        return {
            'total_tuplets': len(self.tuplets),
            'positive_matches': len(positive),
            'negative_mismatches': len(negative),
            'unique_speakers': len(self.speakers),
            'unique_sessions': len(self.sessions),
            'avg_confidence_positive': round(avg_pos_conf, 2),
            'avg_confidence_negative': round(avg_neg_conf, 2),
            'high_quality_samples': sum(1 for t in self.tuplets if t['audio_quality'] == 'high'),
            'medium_quality_samples': sum(1 for t in self.tuplets if t['audio_quality'] == 'medium'),
            'authentic_samples': sum(1 for t in self.tuplets if t['voice_authenticity'] == 'authentic')
        }
    
    def export_for_training(self, output_dir: str, split_ratio: Tuple[float, float, float] = (0.7, 0.15, 0.15)):
        """
        Export dataset as train/val/test splits
        
        Args:
            output_dir: Output directory
            split_ratio: (train, val, test) ratio
        """
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        # Shuffle and split
        indices = list(range(len(self.tuplets)))
        random.shuffle(indices)
        
        train_size = int(len(indices) * split_ratio[0])
        val_size = int(len(indices) * split_ratio[1])
        
        train_indices = indices[:train_size]
        val_indices = indices[train_size:train_size + val_size]
        test_indices = indices[train_size + val_size:]
        
        # Write splits
        headers = list(self.tuplets[0].keys())
        
        for split_name, split_indices in [('train', train_indices), ('val', val_indices), ('test', test_indices)]:
            output_path = os.path.join(output_dir, f'{split_name}_tuplets.csv')
            with open(output_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=headers)
                writer.writeheader()
                for idx in split_indices:
                    writer.writerow(self.tuplets[idx])
            print(f"✅ Exported {split_name}: {len(split_indices)} tuplets")

if __name__ == "__main__":
    # Example usage
    dataset = VoiceprintTupletsDataset5000("voiceprint_tuplets_dataset_5000.csv")
    
    print("\n📊 Dataset Statistics:")
    stats = dataset.get_statistics()
    for key, value in stats.items():
        print(f"   {key}: {value}")
    
    print("\n📝 Sample Tuplet:")
    tuplet = dataset.get_tuplet(0)
    print(f"   Anchor: {tuplet['anchor']['speaker_id']}")
    print(f"   Positive: {tuplet['positive']['speaker_id']}")
    print(f"   Negative: {tuplet['negative']['speaker_id']}")
    print(f"   Match: {tuplet['match_label']}")
    print(f"   Confidence: {tuplet['speaker_confidence']}")
    
    print("\n🎉 Dataset loader ready for training!")

