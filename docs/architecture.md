# Architecture

`synthetic pages/regions → regex baseline → field + confidence + evidence → review queue → field and quantity metrics`. The baseline is intentionally transparent, deterministic, and limited. Bounding-box-like regions model drawing evidence without using real plans. Confidence below 0.80 is queued for a person. Quantity evaluation reports exact-match accuracy and signed errors; it never hides a mismatch behind aggregate field accuracy.
