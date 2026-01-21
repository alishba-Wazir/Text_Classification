## 📊 Data Statistics

- **Training samples:** 3,564 (Urdu)
- **Dev/Test samples:** 178 (Urdu)
- **Label distribution:**
  - Polarized (1): ~70%
  - Not Polarized (0): ~30%

---

## 🧠 Model

- **Base Model:** UrduBERT (pretrained transformer for Urdu language)
- **Fine-tuning:** Binary classification head
- **Evaluation Metric:** Macro F1

---

## 🏆 Codabench Competition Results (Official)

### Urdu Language Track

| Metric | Score |
|------|------|
| Accuracy | **0.8192** |
| Precision | **0.8538** |
| Recall | **0.8952** |
| F1 (Binary) | **0.874** |
| F1 (Macro) | **0.777** |
| F1 (Micro) | **0.8192** |

> **Note:** These results were obtained from the **official Codabench evaluation server** on the hidden test set and are not local validation scores.

---

### 🔮 Prediction Distribution (Test Set)

- Not Polarized (0): 58 samples
- Polarized (1): 119 samples

The predicted distribution aligns with the class imbalance present in the dataset.
