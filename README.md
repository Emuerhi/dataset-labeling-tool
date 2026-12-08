# Dataset Labeling Tool

Tool for labeling and annotating AI training data - sentiment, toxicity, and quality scoring.

## What it does
- **Sentiment Labeling:** POSITIVE / NEGATIVE / NEUTRAL
- **Toxicity Detection:** TOXIC / CLEAN
- **Quality Scoring:** 0-100 based on length, capitalization & punctuation

## Point-To-It Guideline Proof Run

Rule: If you cannot point to it in the pixels, label it Mismatch.

Result: Kappa 0.45 -> 0.72 on 30 cases. Pass threshold 0.70 / +0.15

## How to run
python labeler.py

## Why this matters
High-quality labeled data is the foundation of good AI models. This tool simulates real-world annotation workflows used by Expert AI Trainers.

## Built by
Emuerhi Onohwo - Expert AI Trainer at Hugo Technologies
