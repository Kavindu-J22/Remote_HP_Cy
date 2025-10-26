#!/usr/bin/env python3
"""
Generate 5000 Voiceprint Tuplets Dataset
Creates a comprehensive dataset for speaker verification training
"""

import csv
from datetime import datetime, timedelta
import random

def generate_5000_tuplets(output_file="voiceprint_tuplets_dataset_5000.csv"):
    """
    Generate 5000 tuplets dataset with:
    - 3000 positive matches (same speaker)
    - 2000 negative mismatches (different speakers)
    """
    
    # Configuration
    num_positive = 3000
    num_negative = 2000
    num_speakers = 100  # 100 unique speakers
    num_sessions = 50   # 50 consultation sessions
    
    # Speaker IDs
    speakers = [f"id{10000 + i}" for i in range(num_speakers)]
    
    # Session IDs
    sessions = [f"session_{i:03d}" for i in range(1, num_sessions + 1)]
    
    # Audio quality options
    qualities = ["high", "high", "high", "medium"]  # 75% high, 25% medium
    
    # Confidence score ranges
    positive_confidence = [0.90, 0.91, 0.92, 0.93, 0.94, 0.95, 0.96, 0.97, 0.98, 0.99]
    negative_confidence = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45]
    
    # Start timestamp
    start_time = datetime(2024, 10, 26, 8, 0, 0)
    
    print("🎤 Generating 5000 Voiceprint Tuplets Dataset...")
    print(f"   Positive matches: {num_positive}")
    print(f"   Negative mismatches: {num_negative}")
    print(f"   Unique speakers: {num_speakers}")
    print(f"   Unique sessions: {num_sessions}")
    print()
    
    tuplets = []
    current_time = start_time
    
    # Generate positive matches (same speaker)
    print("📝 Generating positive matches (same speaker)...")
    for i in range(num_positive):
        if (i + 1) % 500 == 0:
            print(f"   Progress: {i + 1}/{num_positive}")
        
        # Select random speaker
        speaker = random.choice(speakers)
        
        # Select random session
        session = random.choice(sessions)
        
        # Generate audio paths
        anchor_path = f"{speaker}/Y8hIVOBuels/{i:05d}.wav"
        positive_path = f"{speaker}/1zcIwhmdeo4/{i:05d}.wav"
        
        # Select random negative speaker (different from anchor)
        negative_speaker = random.choice([s for s in speakers if s != speaker])
        negative_path = f"{negative_speaker}/vNCVj7yLWPU/{i:05d}.wav"
        
        # Create tuplet
        tuplet = {
            'anchor_speaker_id': speaker,
            'anchor_audio_path': anchor_path,
            'positive_speaker_id': speaker,
            'positive_audio_path': positive_path,
            'negative_speaker_id': negative_speaker,
            'negative_audio_path': negative_path,
            'match_label': 1,
            'voice_authenticity': 'authentic',
            'synthetic_detection': 0,
            'replay_detection': 0,
            'speaker_confidence': round(random.choice(positive_confidence), 2),
            'audio_quality': random.choice(qualities),
            'timestamp': current_time.isoformat() + 'Z',
            'session_id': session
        }
        
        tuplets.append(tuplet)
        current_time += timedelta(minutes=15)
    
    # Generate negative mismatches (different speakers)
    print("📝 Generating negative mismatches (different speakers)...")
    for i in range(num_negative):
        if (i + 1) % 500 == 0:
            print(f"   Progress: {i + 1}/{num_negative}")
        
        # Select two different random speakers
        anchor_speaker = random.choice(speakers)
        negative_speaker = random.choice([s for s in speakers if s != anchor_speaker])
        
        # Select random session
        session = random.choice(sessions)
        
        # Generate audio paths
        anchor_path = f"{anchor_speaker}/Y8hIVOBuels/{num_positive + i:05d}.wav"
        negative_path = f"{negative_speaker}/1zcIwhmdeo4/{num_positive + i:05d}.wav"
        
        # Select another different speaker for positive (should not match)
        positive_speaker = random.choice([s for s in speakers if s != anchor_speaker and s != negative_speaker])
        positive_path = f"{positive_speaker}/vNCVj7yLWPU/{num_positive + i:05d}.wav"
        
        # Create tuplet
        tuplet = {
            'anchor_speaker_id': anchor_speaker,
            'anchor_audio_path': anchor_path,
            'positive_speaker_id': positive_speaker,
            'positive_audio_path': positive_path,
            'negative_speaker_id': negative_speaker,
            'negative_audio_path': negative_path,
            'match_label': 0,
            'voice_authenticity': 'authentic',
            'synthetic_detection': 0,
            'replay_detection': 0,
            'speaker_confidence': round(random.choice(negative_confidence), 2),
            'audio_quality': random.choice(qualities),
            'timestamp': current_time.isoformat() + 'Z',
            'session_id': session
        }
        
        tuplets.append(tuplet)
        current_time += timedelta(minutes=15)
    
    # Shuffle tuplets
    print("🔀 Shuffling tuplets...")
    random.shuffle(tuplets)
    
    # Write to CSV
    print(f"💾 Writing to {output_file}...")
    
    headers = [
        'anchor_speaker_id', 'anchor_audio_path', 'positive_speaker_id', 'positive_audio_path',
        'negative_speaker_id', 'negative_audio_path', 'match_label', 'voice_authenticity',
        'synthetic_detection', 'replay_detection', 'speaker_confidence', 'audio_quality',
        'timestamp', 'session_id'
    ]
    
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(tuplets)
    
    print()
    print("✅ Dataset generation complete!")
    print(f"   File: {output_file}")
    print(f"   Total tuplets: {len(tuplets)}")
    print(f"   Positive matches: {sum(1 for t in tuplets if t['match_label'] == 1)}")
    print(f"   Negative mismatches: {sum(1 for t in tuplets if t['match_label'] == 0)}")
    print(f"   Unique speakers: {len(set(t['anchor_speaker_id'] for t in tuplets))}")
    print(f"   Unique sessions: {len(set(t['session_id'] for t in tuplets))}")
    print()
    
    # Calculate statistics
    positive_tuplets = [t for t in tuplets if t['match_label'] == 1]
    negative_tuplets = [t for t in tuplets if t['match_label'] == 0]
    
    avg_positive_conf = sum(t['speaker_confidence'] for t in positive_tuplets) / len(positive_tuplets)
    avg_negative_conf = sum(t['speaker_confidence'] for t in negative_tuplets) / len(negative_tuplets)
    
    print("📊 Statistics:")
    print(f"   Avg confidence (positive): {avg_positive_conf:.2f}")
    print(f"   Avg confidence (negative): {avg_negative_conf:.2f}")
    print(f"   High quality samples: {sum(1 for t in tuplets if t['audio_quality'] == 'high')}")
    print(f"   Medium quality samples: {sum(1 for t in tuplets if t['audio_quality'] == 'medium')}")
    print()

if __name__ == "__main__":
    generate_5000_tuplets()
    print("🎉 Done! Your 5000 tuplets dataset is ready for training!")

