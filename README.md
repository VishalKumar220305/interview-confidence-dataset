# Interview Confidence Audio Dataset

A labeled dataset for classifying speaker confidence (LOW / MEDIUM / HIGH) in mock interview answers, built from publicly available YouTube mock-interview videos.

## Overview

This project collects and labels short audio/text clips of interview answers to support future machine learning work on confidence classification from speech.

- **Source:** 48 YouTube mock interview videos
- **Unit of analysis:** individual interview answers, segmented by timestamp
- **Labels:** LOW / MEDIUM / HIGH confidence
- **Format:** structured CSV, `data/labeled_samples.csv`

## Motivation

Confidence in how someone speaks (tone, pacing, filler words, clarity) is a signal that's hard to quantify but easy to notice. This dataset is a first step toward building models that can estimate confidence level from audio or transcribed text — useful for interview-prep tools, coaching apps, or public speaking feedback systems.

## Repository Structure

```
interview-confidence-dataset/
├── README.md
├── labeling_guidelines.md
├── data/
│   └── labeled_samples.csv        # or a sample subset if the full data isn't public
├── notebooks/
│   └── explore_dataset.ipynb      # basic stats, label distribution, charts
└── scripts/
    └── load_data.py               # simple loader + summary stats
```

## Labeling Schema

| Label  | Criteria (fill in with your actual rules) |
|--------|---------------------------------------------|
| LOW    | e.g., frequent filler words, long pauses, hesitant tone, trailing off |
| MEDIUM | e.g., occasional hesitation but generally clear and steady |
| HIGH   | e.g., fluent delivery, minimal filler words, steady pace, clear structure |

See [`labeling_guidelines.md`](./labeling_guidelines.md) for the full rubric and edge-case notes.

## Dataset Fields

| Column           | Description                                          |
|------------------|-------------------------------------------------------|
| sample_id        | Row index for the labeled clip                        |
| video_url        | Source YouTube video link                              |
| start_time       | Start of the answer clip (MM:SS)                        |
| end_time         | End of the answer clip (MM:SS)                           |
| confidence_label | LOW / MEDIUM / HIGH                                       |
| timestamp_flag   | Flags rows where the timestamp format needs a manual check (a few entries got auto-converted to HH:MM:SS by Excel) |

## Dataset Stats

- Total labeled samples: **150**
- Label distribution: LOW **50**, MEDIUM **50**, HIGH **50** (perfectly balanced)
- Unique source videos: **48**

Reproduce these numbers with:
```bash
python scripts/load_data.py
```

## Known Data Quality Notes

- 5 rows have timestamps that were auto-formatted by Excel as `HH:MM:SS` instead of `MM:SS` (flagged in `timestamp_flag`). Worth a manual pass to confirm the intended duration before any downstream use.
- Some rows had stray values in extra spreadsheet columns (likely accidental input) — these were dropped during cleaning.

## Tools Used

- YouTube (source videos)
- Excel (annotation and structuring)
- Python / pandas (cleaning and stats)

## Future Work

- Train a baseline classifier (e.g., logistic regression on prosodic features, or a text-based model on transcripts)
- Expand dataset size and role diversity
- Add inter-annotator agreement if labeled by more than one person

## License

Specify a license for your code and, separately, note that underlying video content belongs to original YouTube creators — this dataset only references timestamps/labels, not redistributed video/audio, unless you have rights to share it.