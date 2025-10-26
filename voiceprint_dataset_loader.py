"""
Voiceprint Tuplets Dataset Loader
For Real-Time Identity Verification in Remote HP Cyber System

This module provides utilities to load and process the voiceprint tuplets dataset
for training speaker verification models using triplet loss.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Tuple, List, Dict
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VoiceprintTupletsDataset:
    """
    Loader for voiceprint tuplets dataset.
    
    Tuplets format: (anchor, positive, negative)
    - Anchor: Reference voice sample
    - Positive: Another sample from same speaker (match=1)
    - Negative: Sample from different speaker (match=0)
    """
    
    def __init__(self, csv_path: str, audio_base_path: str = None):
        """
        Initialize dataset loader.
        
        Args:
            csv_path: Path to voiceprint_tuplets_dataset.csv
            audio_base_path: Base path to audio files directory
        """
        self.csv_path = Path(csv_path)
        self.audio_base_path = Path(audio_base_path) if audio_base_path else Path("audio_files")
        
        # Load CSV
        self.df = pd.read_csv(self.csv_path)
        logger.info(f"Loaded dataset with {len(self.df)} tuplets")
        
        # Dataset statistics
        self._compute_statistics()
    
    def _compute_statistics(self):
        """Compute and log dataset statistics."""
        self.num_tuplets = len(self.df)
        self.num_positive = (self.df['match_label'] == 1).sum()
        self.num_negative = (self.df['match_label'] == 0).sum()
        self.unique_speakers = len(set(
            list(self.df['anchor_speaker_id'].unique()) + 
            list(self.df['positive_speaker_id'].unique())
        ))
        
        logger.info(f"Dataset Statistics:")
        logger.info(f"  Total Tuplets: {self.num_tuplets}")
        logger.info(f"  Positive Matches: {self.num_positive}")
        logger.info(f"  Negative Mismatches: {self.num_negative}")
        logger.info(f"  Unique Speakers: {self.unique_speakers}")
        logger.info(f"  Positive/Negative Ratio: {self.num_positive/self.num_negative:.2f}")
    
    def get_tuplet(self, idx: int) -> Dict:
        """
        Get a single tuplet by index.
        
        Args:
            idx: Index of tuplet
            
        Returns:
            Dictionary with tuplet information
        """
        row = self.df.iloc[idx]
        
        return {
            'anchor': {
                'speaker_id': row['anchor_speaker_id'],
                'audio_path': str(self.audio_base_path / row['anchor_audio_path']),
            },
            'positive': {
                'speaker_id': row['positive_speaker_id'],
                'audio_path': str(self.audio_base_path / row['positive_audio_path']),
            },
            'negative': {
                'speaker_id': row['negative_speaker_id'],
                'audio_path': str(self.audio_base_path / row['negative_audio_path']),
            },
            'match_label': row['match_label'],
            'voice_authenticity': row['voice_authenticity'],
            'synthetic_detection': row['synthetic_detection'],
            'replay_detection': row['replay_detection'],
            'speaker_confidence': row['speaker_confidence'],
            'audio_quality': row['audio_quality'],
            'timestamp': row['timestamp'],
            'session_id': row['session_id'],
        }
    
    def get_batch(self, batch_size: int = 32, shuffle: bool = True) -> List[Dict]:
        """
        Get a batch of tuplets.
        
        Args:
            batch_size: Number of tuplets in batch
            shuffle: Whether to shuffle batch
            
        Returns:
            List of tuplet dictionaries
        """
        indices = np.arange(len(self.df))
        if shuffle:
            np.random.shuffle(indices)
        
        batch_indices = indices[:batch_size]
        batch = [self.get_tuplet(idx) for idx in batch_indices]
        
        return batch
    
    def get_by_speaker(self, speaker_id: str) -> List[Dict]:
        """
        Get all tuplets for a specific speaker.
        
        Args:
            speaker_id: Speaker ID (e.g., 'id10001')
            
        Returns:
            List of tuplets for that speaker
        """
        mask = self.df['anchor_speaker_id'] == speaker_id
        indices = self.df[mask].index.tolist()
        
        tuplets = [self.get_tuplet(idx) for idx in indices]
        logger.info(f"Found {len(tuplets)} tuplets for speaker {speaker_id}")
        
        return tuplets
    
    def get_by_session(self, session_id: str) -> List[Dict]:
        """
        Get all tuplets from a specific consultation session.
        
        Args:
            session_id: Session ID (e.g., 'session_001')
            
        Returns:
            List of tuplets from that session
        """
        mask = self.df['session_id'] == session_id
        indices = self.df[mask].index.tolist()
        
        tuplets = [self.get_tuplet(idx) for idx in indices]
        logger.info(f"Found {len(tuplets)} tuplets in session {session_id}")
        
        return tuplets
    
    def get_authentic_only(self) -> List[Dict]:
        """
        Get only authentic (non-synthetic, non-replayed) tuplets.
        
        Returns:
            List of authentic tuplets
        """
        mask = (self.df['voice_authenticity'] == 'authentic') & \
               (self.df['synthetic_detection'] == 0) & \
               (self.df['replay_detection'] == 0)
        indices = self.df[mask].index.tolist()
        
        tuplets = [self.get_tuplet(idx) for idx in indices]
        logger.info(f"Found {len(tuplets)} authentic tuplets")
        
        return tuplets
    
    def get_high_confidence(self, threshold: float = 0.90) -> List[Dict]:
        """
        Get tuplets with speaker confidence above threshold.
        
        Args:
            threshold: Confidence threshold (0.0-1.0)
            
        Returns:
            List of high-confidence tuplets
        """
        mask = self.df['speaker_confidence'] >= threshold
        indices = self.df[mask].index.tolist()
        
        tuplets = [self.get_tuplet(idx) for idx in indices]
        logger.info(f"Found {len(tuplets)} tuplets with confidence >= {threshold}")
        
        return tuplets
    
    def get_statistics_by_speaker(self) -> Dict:
        """
        Get statistics grouped by speaker.
        
        Returns:
            Dictionary with per-speaker statistics
        """
        stats = {}
        
        for speaker_id in self.df['anchor_speaker_id'].unique():
            speaker_tuplets = self.get_by_speaker(speaker_id)
            
            stats[speaker_id] = {
                'num_tuplets': len(speaker_tuplets),
                'avg_confidence': np.mean([t['speaker_confidence'] for t in speaker_tuplets]),
                'num_positive': sum(1 for t in speaker_tuplets if t['match_label'] == 1),
                'num_negative': sum(1 for t in speaker_tuplets if t['match_label'] == 0),
            }
        
        return stats
    
    def export_for_training(self, output_path: str, split_ratio: Tuple[float, float, float] = (0.7, 0.15, 0.15)):
        """
        Export dataset split into train/val/test sets.
        
        Args:
            output_path: Directory to save split datasets
            split_ratio: (train_ratio, val_ratio, test_ratio)
        """
        output_dir = Path(output_path)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Shuffle and split
        shuffled_df = self.df.sample(frac=1, random_state=42)
        
        train_size = int(len(shuffled_df) * split_ratio[0])
        val_size = int(len(shuffled_df) * split_ratio[1])
        
        train_df = shuffled_df[:train_size]
        val_df = shuffled_df[train_size:train_size+val_size]
        test_df = shuffled_df[train_size+val_size:]
        
        # Save splits
        train_df.to_csv(output_dir / 'train_tuplets.csv', index=False)
        val_df.to_csv(output_dir / 'val_tuplets.csv', index=False)
        test_df.to_csv(output_dir / 'test_tuplets.csv', index=False)
        
        logger.info(f"Exported dataset splits to {output_dir}")
        logger.info(f"  Train: {len(train_df)} tuplets")
        logger.info(f"  Val: {len(val_df)} tuplets")
        logger.info(f"  Test: {len(test_df)} tuplets")


# Example usage
if __name__ == "__main__":
    # Initialize dataset loader
    dataset = VoiceprintTupletsDataset(
        csv_path="voiceprint_tuplets_dataset.csv",
        audio_base_path="audio_files"
    )
    
    # Get statistics
    print("\n=== Dataset Statistics ===")
    stats = dataset.get_statistics_by_speaker()
    for speaker_id, speaker_stats in stats.items():
        print(f"\n{speaker_id}:")
        for key, value in speaker_stats.items():
            print(f"  {key}: {value}")
    
    # Get a single tuplet
    print("\n=== Sample Tuplet ===")
    tuplet = dataset.get_tuplet(0)
    print(f"Anchor: {tuplet['anchor']['audio_path']}")
    print(f"Positive: {tuplet['positive']['audio_path']}")
    print(f"Negative: {tuplet['negative']['audio_path']}")
    print(f"Confidence: {tuplet['speaker_confidence']}")
    
    # Get authentic tuplets only
    print("\n=== Authentic Tuplets ===")
    authentic = dataset.get_authentic_only()
    print(f"Found {len(authentic)} authentic tuplets")
    
    # Export for training
    print("\n=== Exporting for Training ===")
    dataset.export_for_training("dataset_splits")

