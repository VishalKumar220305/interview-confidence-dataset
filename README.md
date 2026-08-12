# Interview Confidence Audio Dataset

A labeled dataset for classifying speaker confidence (LOW / MEDIUM / HIGH) in mock interview answers, built from publicly available YouTube mock-interview videos.

## Overview

This project collects and labels short audio/text clips of interview answers to support future machine learning work on confidence classification from speech.

- **Source:** ~40 YouTube mock interview videos across multiple roles
- **Unit of analysis:** individual interview answers, segmented by timestamp
- **Labels:** LOW / MEDIUM / HIGH confidence
- **Format:** structured spreadsheet (CSV/Excel) with metadata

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

| Column          | Description                                   |
|-----------------|------------------------------------------------|
| video_id        | YouTube video identifier or source reference   |
| role            | Job role/domain of the mock interview          |
| question_type   | e.g., behavioral, technical, situational        |
| start_timestamp | Start of the answer clip                        |
| end_timestamp   | End of the answer clip                           |
| transcript      | (optional) text of the answer                   |
| confidence_label| LOW / MEDIUM / HIGH                              |

## Dataset Stats

- Total labeled samples: **[X]**
- Label distribution: LOW **[X]**, MEDIUM **[X]**, HIGH **[X]**
- Roles covered: **[list roles]**

*(Generate these with `scripts/load_data.py` or the notebook, then paste the numbers here.)*

## Tools Used

- YouTube (source videos)
- Excel (annotation and structuring)
- [Add: Audacity / pydub / ffmpeg, etc. if used for audio segmentation]

## Future Work

- Train a baseline classifier (e.g., logistic regression on prosodic features, or a text-based model on transcripts)
- Expand dataset size and role diversity
- Add inter-annotator agreement if labeled by more than one person

## License

Specify a license for your code and, separately, note that underlying video content belongs to original YouTube creators — this dataset only references timestamps/labels, not redistributed video/audio, unless you have rights to share it.