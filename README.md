# r/unpopularopinion Post Classifier

This project classifies posts from r/unpopularopinion into three labels:

- `solid_analysis`
- `emotional_opinion`
- `engagement_farming`

I wanted the labels to be about the way a post is written, not just what the post is about. A post about a controversial topic can still be thoughtful, and a post about a normal topic can still be bait. So I focused on tone, reasoning, and intent.

For the project, I needed to choose a community, define labels, collect and label examples, train/evaluate a model, compare it to a baseline, analyze the mistakes, explain my AI use, and include an interface. This README follows that order.

## Community

I chose r/unpopularopinion because it already has a wide mix of writing styles. People post serious arguments, personal complaints, jokes, ragebait, random preferences, and sometimes actual analysis. That made it a good fit for classification because the model could not just learn topics. It had to learn patterns in how people explain themselves.

I also chose it because I understand the community pretty well. Since the labels are subjective, that helped when I had to make decisions about weird or borderline posts.

## Labels

### `solid_analysis`

A `solid_analysis` post gives an opinion and actually tries to explain it. It might use examples, comparisons, evidence, a clear argument, or some kind of structure.

Examples:

- "YouTube and the Internet were better when people created content as a hobby instead of a job."
- "Officers should be held twice as accountable for committing crimes as ordinary people because they are violating the public trust."

The important part is not that the post is perfectly researched. The important part is that the author is trying to make an argument instead of only stating a feeling.

### `emotional_opinion`

An `emotional_opinion` post is mostly based on feeling, personal preference, discomfort, or personal experience.

Examples:

- "Kissing your kids on the mouth is not normal. Kindly stop it."
- "Listening to music while you study is distracting and makes it harder to focus."

These posts can still have some reasoning, but the reasoning usually comes from the author's personal reaction rather than outside evidence or a broader argument.

### `engagement_farming`

An `engagement_farming` post seems mainly written to get reactions. These posts often use exaggerated, hostile, or bait-like wording, and they usually do not have much real support.

Examples:

- "Drake is the most overrated rapper and I'm tired of pretending that he's good."
- "Babies that are going to be born severely disabled should be aborted."

For this label, I looked for posts that felt more like they were trying to make people argue than trying to explain a belief.

## Labeling Decisions

The hardest part was separating emotional posts from bait. A post can use strong language and still be genuine. For example:

> "It's super fucked up that male victims of sexual assault are only talked about as an argument against women..."

I labeled this as `emotional_opinion`. It is angry, but it is not just trying to farm comments. The post is expressing frustration about something the author sees as unfair.

Another hard case was when a post had structure but was still bait. One example was a post written from the point of view of a bear explaining why it could beat a human in a fight. It had a setup and "reasons," but the point was obviously absurdist engagement, so I labeled it `engagement_farming`.

My general rule was:

- If the post was trying to explain or persuade with reasons, I used `solid_analysis`.
- If it was mostly a personal feeling or preference, I used `emotional_opinion`.
- If it was mostly written to provoke, I used `engagement_farming`.

## Data

I collected posts from r/unpopularopinion and removed posts that were deleted, removed, duplicated, or not useful for this task.

Dataset size:

| Stage | Count |
|---|---:|
| Initial collection | 300 |
| After pruning | 252 |

Final label distribution:

| Label | Count | Percent |
|---|---:|---:|
| `solid_analysis` | 111 | 44% |
| `emotional_opinion` | 89 | 35% |
| `engagement_farming` | 52 | 21% |

The dataset is not perfectly balanced. `engagement_farming` is the smallest class, but I kept the distribution because that was closer to what I actually found after cleaning the data.

The labeled dataset is included as `unpopularopinion_top300_labeled.numbers`.

## Labeling Process

I labeled the posts using the definitions above. I also used Codex for part of the first pass, but I did not keep those labels without checking them. I manually reviewed the labels and corrected a lot of the AI-labeled examples.

The most common corrections were:

- Posts marked as `engagement_farming` that were really just strongly worded emotional opinions.
- Posts marked as `solid_analysis` that were actually personal opinions with light reasoning.

After reviewing the labels, I tightened my definition of `solid_analysis`. I decided that a post needed developed reasoning, not just one sentence explaining a preference.

## Model

I fine-tuned `distilbert-base-uncased` for three-way text classification.

Training setup:

| Setting | Value |
|---|---:|
| Train/eval split | 80/20 |
| Test set size | 43 |
| Learning rate | 2e-5 |
| Epochs | 3 |
| Train batch size | 16 |
| Eval batch size | 32 |
| Warmup steps | 50 |
| Weight decay | 0.01 |
| Max token length | 512 |

I used DistilBERT because it was small enough to train quickly but still strong enough for this kind of text classification. The posts were tokenized with the DistilBERT tokenizer, padded, and truncated to 512 tokens.

I used 2e-5 because it is a normal learning rate for fine-tuning a transformer. Since the dataset was small, I did not want the model to update too aggressively.

## Baseline

For the baseline, I used a zero-shot GPT prompt. I gave the model the label definitions and asked it to return only one label.

The baseline test set was small, so I treated it as a rough comparison rather than a perfect benchmark.

Baseline results:

| Label | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| `solid_analysis` | 0.00 | 0.00 | 0.00 | 1 |
| `emotional_opinion` | 0.20 | 1.00 | 0.33 | 1 |
| `engagement_farming` | 1.00 | 0.40 | 0.57 | 5 |
| Macro avg | 0.40 | 0.47 | 0.30 | 7 |

Baseline accuracy: 0.43

## Fine-Tuned Results

The fine-tuned model did better than the baseline.

| Metric | Baseline | Fine-tuned model |
|---|---:|---:|
| Accuracy | 0.43 | 0.77 |
| Macro F1 | 0.30 | 0.77 |

Per-class results:

| Label | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| `solid_analysis` | 0.85 | 0.92 | 0.88 | 12 |
| `emotional_opinion` | 1.00 | 0.53 | 0.70 | 15 |
| `engagement_farming` | 0.64 | 0.88 | 0.74 | 16 |
| Macro avg | 0.83 | 0.78 | 0.77 | 43 |
| Weighted avg | 0.82 | 0.77 | 0.76 | 43 |

Confusion matrix:

| True label / Predicted label | `solid_analysis` | `emotional_opinion` | `engagement_farming` |
|---|---:|---:|---:|
| `solid_analysis` | 11 | 0 | 1 |
| `emotional_opinion` | 0 | 8 | 7 |
| `engagement_farming` | 2 | 0 | 14 |

The biggest issue was `emotional_opinion` getting predicted as `engagement_farming`. This happened 7 times. The model was good at finding obvious analysis posts, but it struggled with emotional writing that was genuine instead of bait.

## Error Analysis

### Emotional opinion predicted as engagement farming

Example:

> "It's super fucked up that male victims of sexual assault are only talked about as an argument against women..."

True label: `emotional_opinion`  
Predicted label: `engagement_farming`

This mistake makes sense because the post has strong wording and a confrontational tone. But I still think the true label is `emotional_opinion` because the author is expressing frustration, not just trying to provoke.

### Engagement farming predicted as solid analysis

Example:

> "Why I, a black bear (21 F) believe I could beat a human in a fight. First, I am going to set some ground rules..."

True label: `engagement_farming`  
Predicted label: `solid_analysis`

The model probably saw the structure and treated it as analysis. But structure alone does not make something a serious argument. In this case, the structure was part of the joke/bait.

### Solid analysis predicted as engagement farming

Example:

> "Telling a guy to 'Just be confident' as dating advice is like telling a depressed person to 'Just cheer up'..."

True label: `solid_analysis`  
Predicted label: `engagement_farming`

This post is emotional, but it also makes an analogy and explains why the advice is bad. The model seemed to overfocus on the emotional wording.

## Confidence Scores

The confidence scores were not very reliable.

| Confidence range | Correct | Total | Accuracy |
|---|---:|---:|---:|
| 34-36% | 14 | 24 | 58% |
| 37-39% | 6 | 13 | 46% |
| 40-41% | 6 | 6 | 100% |

The model's highest confidence range did best, but the middle range did worse than the lower range. So I would not treat the confidence score as a clean probability. I would use the predicted label, but I would be careful about reading too much into the exact percentage.

## Human Label Check

I had another person label 100+ posts so I could compare our decisions. The disagreements helped me see where my own labeling was inconsistent.

One disagreement was about a post saying cereal with water is better than cereal with milk. I labeled it `emotional_opinion`, and the other person labeled it `engagement_farming`. I kept it as `emotional_opinion` because the author gave personal reasons and seemed to actually believe it, even if the opinion was strange.

Another disagreement was about a post comparing stealthing to lying about birth control. I first saw it as emotional because the topic was sensitive, but the other person argued that it had a clear logical structure. I changed that one to `solid_analysis`.

This helped me separate "controversial topic" from "engagement farming." A post can be controversial and still be making an argument.

## AI Usage

I used AI in two places.

First, I used Codex to help label about 100 posts. I gave it the post text and my label definitions. I then reviewed those labels myself and corrected the ones that did not match my definitions.

Second, I used Claude after training to help organize the error patterns. I had already identified the misclassified examples. Claude helped summarize the main patterns, but I checked the examples myself before writing the analysis.

I did not use AI labels or AI analysis without reviewing them.

## Gradio Interface

I made a simple Gradio interface in `gradio_interface.py`.

To run it:

```bash
pip install gradio torch transformers
python gradio_interface.py
```

Then open:

```text
http://localhost:7860
```

The interface lets you paste a post and see:

- the predicted label
- the confidence score
- the probability distribution across all three labels
- a short label description

Important note: the interface expects the fine-tuned model to be saved in a folder called `takemeter-model`. The model weights are not committed to this repo, so the interface needs that folder locally to load the actual fine-tuned model.

## Files

| File | Purpose |
|---|---|
| `README.md` | Project writeup |
| `planning.md` | Original project plan |
| `unpopularopinion_top300_labeled.numbers` | Labeled dataset |
| `gradio_interface.py` | Local Gradio interface |
| `evaluation/evaluation_results (1) updated.json` | Final evaluation numbers |
| `evaluation/confusion_matrix updated.png` | Final confusion matrix |

## Summary

The fine-tuned model reached 77% accuracy and 0.77 macro F1. It learned the main difference between analysis, emotional opinion, and engagement farming, but it still struggled with the boundary between emotional language and bait.

That boundary was also the hardest part for me as a human labeler, so the model's mistakes matched the hardest part of the task.
