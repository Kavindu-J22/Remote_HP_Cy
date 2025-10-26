# Voiceprint Tuplets Dataset - Example Records

## Sample Data Rows

### Example 1: Positive Match (Same Speaker)
```
anchor_speaker_id:      id10001
anchor_audio_path:      id10001/Y8hIVOBuels/00001.wav
positive_speaker_id:    id10001
positive_audio_path:    id10001/1zcIwhmdeo4/00001.wav
negative_speaker_id:    id10943
negative_audio_path:    id10943/vNCVj7yLWPU/00005.wav
match_label:            1
voice_authenticity:     authentic
synthetic_detection:    0
replay_detection:       0
speaker_confidence:     0.95
audio_quality:          high
timestamp:              2024-10-26T08:00:00Z
session_id:             session_001
```

**Interpretation**:
- ✅ Anchor and Positive are from **same speaker** (id10001)
- ✅ Negative is from **different speaker** (id10943)
- ✅ Match label = 1 (positive pair)
- ✅ Speaker confidence = 0.95 (high confidence match)
- ✅ Voice is authentic (not synthetic, not replayed)
- ✅ Audio quality is high

---

### Example 2: Negative Mismatch (Different Speakers)
```
anchor_speaker_id:      id10001
anchor_audio_path:      id10001/Y8hIVOBuels/00001.wav
positive_speaker_id:    id10943
positive_audio_path:    id10943/vNCVj7yLWPU/00005.wav
negative_speaker_id:    id10001
negative_audio_path:    id10001/1zcIwhmdeo4/00001.wav
match_label:            0
voice_authenticity:     authentic
synthetic_detection:    0
replay_detection:       0
speaker_confidence:     0.15
audio_quality:          high
timestamp:              2024-10-26T18:00:00Z
session_id:             session_004
```

**Interpretation**:
- ❌ Anchor (id10001) and Positive (id10943) are from **different speakers**
- ✅ Negative is from same speaker as anchor (id10001)
- ✅ Match label = 0 (negative pair)
- ❌ Speaker confidence = 0.15 (low confidence - mismatch)
- ✅ Voice is authentic
- ✅ Audio quality is high

---

## Data Distribution Examples

### By Speaker (id10001)
```
Speaker: id10001
├─ Total Tuplets: 20
├─ Positive Matches: 10
├─ Negative Mismatches: 10
├─ Average Confidence: 0.92
├─ Audio Quality: 100% High
├─ Authenticity: 100% Authentic
└─ Sessions: session_001, session_004, session_007
```

### By Session (session_001)
```
Session: session_001
├─ Total Tuplets: 10
├─ Speakers: id10001, id10002, id10003
├─ Positive Matches: 10
├─ Negative Mismatches: 0
├─ Time Range: 08:00:00 - 10:15:00 UTC
├─ Average Confidence: 0.93
└─ All Authentic: Yes
```

---

## Confidence Score Examples

### High Confidence Match (0.95)
```
Anchor:     id10001/Y8hIVOBuels/00001.wav
Positive:   id10001/1zcIwhmdeo4/00001.wav
Confidence: 0.95
Decision:   ✅ ACCEPT (>0.85 threshold)
Reason:     Same speaker, similar voice characteristics
```

### Medium Confidence (0.50)
```
Anchor:     id10001/Y8hIVOBuels/00001.wav
Positive:   id10001/Y8hIVOBuels/00002.wav
Confidence: 0.50
Decision:   ⚠️  REVIEW (requires additional verification)
Reason:     Same speaker but different conditions/quality
```

### Low Confidence Mismatch (0.15)
```
Anchor:     id10001/Y8hIVOBuels/00001.wav
Positive:   id10943/vNCVj7yLWPU/00005.wav
Confidence: 0.15
Decision:   ❌ REJECT (<0.85 threshold)
Reason:     Different speakers, distinct voice characteristics
```

---

## Attack Detection Examples

### Authentic Voice (No Attack)
```
voice_authenticity:  authentic
synthetic_detection: 0
replay_detection:    0
speaker_confidence:  0.95
Decision:            ✅ ACCEPT
Reason:              Live, natural human voice
```

### Synthetic Voice (AI-Generated)
```
voice_authenticity:  synthetic
synthetic_detection: 1
replay_detection:    0
speaker_confidence:  0.05
Decision:            ❌ REJECT
Reason:              AI-generated voice detected
```

### Replay Attack (Previously Recorded)
```
voice_authenticity:  replayed
synthetic_detection: 0
replay_detection:    1
speaker_confidence:  0.92
Decision:            ❌ REJECT
Reason:              Replay attack detected (recorded audio)
```

---

## Real-Time Verification Scenario

### Consultation Session Flow

**Time: 08:00:00 UTC**
```
Doctor starts consultation
├─ Extract 5-second voice sample
├─ Generate embedding
├─ Compare with reference (anchor)
├─ Confidence: 0.94
├─ Authenticity: authentic
├─ Synthetic Detection: 0
├─ Replay Detection: 0
└─ Result: ✅ VERIFIED
```

**Time: 08:05:00 UTC**
```
Doctor continues speaking
├─ Extract 5-second voice sample
├─ Generate embedding
├─ Compare with reference
├─ Confidence: 0.91
├─ Authenticity: authentic
├─ Synthetic Detection: 0
├─ Replay Detection: 0
└─ Result: ✅ VERIFIED
```

**Time: 08:10:00 UTC (Attack Attempt)**
```
Attacker tries replay attack
├─ Extract 5-second voice sample
├─ Generate embedding
├─ Compare with reference
├─ Confidence: 0.88
├─ Authenticity: replayed
├─ Synthetic Detection: 0
├─ Replay Detection: 1
└─ Result: ❌ REJECTED - ALERT!
```

---

## CSV Format Examples

### Header Row
```csv
anchor_speaker_id,anchor_audio_path,positive_speaker_id,positive_audio_path,negative_speaker_id,negative_audio_path,match_label,voice_authenticity,synthetic_detection,replay_detection,speaker_confidence,audio_quality,timestamp,session_id
```

### Data Row 1 (Positive Match)
```csv
id10001,id10001/Y8hIVOBuels/00001.wav,id10001,id10001/1zcIwhmdeo4/00001.wav,id10943,id10943/vNCVj7yLWPU/00005.wav,1,authentic,0,0,0.95,high,2024-10-26T08:00:00Z,session_001
```

### Data Row 2 (Negative Mismatch)
```csv
id10001,id10001/Y8hIVOBuels/00001.wav,id10943,id10943/vNCVj7yLWPU/00005.wav,id10001,id10001/1zcIwhmdeo4/00001.wav,0,authentic,0,0,0.15,high,2024-10-26T18:00:00Z,session_004
```

---

## Statistics Summary

### Confidence Score Distribution
```
Positive Matches (label=1):
├─ 0.90-1.0:  40 tuplets (100%)
├─ 0.50-0.89: 0 tuplets (0%)
└─ 0.0-0.49:  0 tuplets (0%)

Negative Mismatches (label=0):
├─ 0.90-1.0:  0 tuplets (0%)
├─ 0.50-0.89: 0 tuplets (0%)
└─ 0.0-0.49:  30 tuplets (100%)
```

### Audio Quality Distribution
```
High:   70 tuplets (100%)
Medium: 0 tuplets (0%)
Low:    0 tuplets (0%)
```

### Voice Authenticity Distribution
```
Authentic: 70 tuplets (100%)
Synthetic: 0 tuplets (0%)
Replayed:  0 tuplets (0%)
```

### Attack Detection Distribution
```
Synthetic Detected:  0 tuplets (0%)
Replay Detected:     0 tuplets (0%)
No Attacks:          70 tuplets (100%)
```

---

## Training Data Split Example

### Train Set (70% = 49 tuplets)
```
Positive Matches:  28
Negative Mismatches: 21
Speakers: id10001, id10002, id10003
Sessions: session_001, session_002, session_003, session_004
```

### Validation Set (15% = 10 tuplets)
```
Positive Matches:  6
Negative Mismatches: 4
Speakers: id10001, id10002, id10003
Sessions: session_005
```

### Test Set (15% = 11 tuplets)
```
Positive Matches:  6
Negative Mismatches: 5
Speakers: id10001, id10002, id10003
Sessions: session_006
```

---

## Performance Metrics Example

### Model Evaluation on Test Set
```
Total Test Tuplets: 11
Correct Predictions: 11
Accuracy: 100%

Positive Matches (6):
├─ True Positives: 6
├─ False Negatives: 0
└─ Recall: 100%

Negative Mismatches (5):
├─ True Negatives: 5
├─ False Positives: 0
└─ Specificity: 100%

Overall Metrics:
├─ Precision: 100%
├─ Recall: 100%
├─ F1-Score: 1.0
└─ AUC-ROC: 1.0
```

---

## Key Takeaways

1. **Tuplet Format**: Each record contains anchor, positive, and negative samples
2. **Confidence Scoring**: Matches average 0.92, mismatches average 0.15
3. **Security**: 100% authentic samples, no synthetic/replay attacks in current dataset
4. **Quality**: All samples are high-quality audio
5. **Distribution**: Balanced positive/negative ratio (57%/43%)
6. **Real-time Use**: Designed for continuous verification during consultations

---

**Note**: These examples are representative of the actual dataset structure. The actual dataset contains 70 tuplets with similar characteristics.

