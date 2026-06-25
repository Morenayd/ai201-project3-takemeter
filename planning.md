# Community Classification Plan

## Community

### What community did you choose and why?

I chose **r/unpopularopinion** because it is a community I am familiar with and naturally interested in. The recommended options were not communities I knew well enough to confidently label, but I already understand the type of discourse that happens in unpopular opinion spaces. I also personally enjoy engaging with unpopular opinions online, so the community felt easier and more interesting to work with.

### Why is this community a good fit for a classification task?

r/unpopularopinion is a good fit for a classification task because people post for different reasons. Some users are genuinely trying to explain a belief, some are sharing emotional personal opinions, and others seem to be posting provocative takes mainly to generate engagement.

The discourse is also highly varied because posts can be about almost anything: food, culture, music, relationships, politics, lifestyle, school, work, and everyday social behavior. This makes the classification task interesting because the model cannot rely only on topic. It has to look at the wording, tone, reasoning, and apparent intent behind the post.

---

## Labels

### 1. `solid_analysis`

A `solid_analysis` post is an opinion that is supported by reasoning, evidence, examples, or a clear attempt to analyze why the author believes the opinion is true.

**Examples:**

1. **YouTube and the Internet were better when people created content as a hobby instead of a job.**  
   The author explains that older online content felt less money-driven and more connected to everyday people. The post gives reasons, comparisons, and acknowledges possible counterarguments.

2. **Officers should be held twice as accountable for committing crimes as ordinary people because they are violating the public trust.**  
   This post makes a clear argument based on responsibility, public trust, and the special role officers hold in society.

---

### 2. `engagement_farming`

An `engagement_farming` post is a post that appears mainly designed to provoke reactions, generate disagreement, or trigger engagement, often using exaggerated or inflammatory wording without much analysis.

**Examples:**

1. **Drake is the most overrated rapper and I’m tired of pretending that he’s good.**  
   The post uses strong, aggressive wording and gives little thoughtful analysis beyond saying Drake is bad and overrated.

2. **Gen Z gets way too much credit for being tech savvy when they’re really not.**  
   This post makes a broad generalization about an entire generation and is likely to provoke disagreement without giving enough support.

---

### 3. `emotional_opinion`

An `emotional_opinion` post is a personal opinion that is mostly based on feeling, preference, discomfort, or individual experience rather than analysis, evidence, or a broader argument.

**Examples:**

1. **Kissing your kids on the mouth is not normal. Kindly stop it.**  
   This is a strong personal discomfort-based opinion, but it does not provide much reasoning or evidence.

2. **Listening to music while you study or do work is incredibly distracting and makes it harder to focus.**  
   This is mostly based on personal experience and preference, even though others may experience it differently.

---

## Hard Edge Cases

Some posts will be genuinely ambiguous between two labels. For example, a post can be emotionally driven but still sound like engagement farming because of how strongly it is worded. A post saying that a popular food is “trash” may simply be a personal emotional opinion, but it may also be written in a way that seems designed to annoy people and generate comments.

Another difficult edge case is when a post contains real analysis but discusses a sensitive or controversial topic. For example, a detailed post about body positivity, obesity, parenting, religion, or gender roles may create strong reactions, but that does not automatically make it engagement farming.

When I encounter these cases during annotation, I will label the post based on the strongest signal in the wording and structure of the post:

- If the post gives reasons, examples, or careful explanation, I will label it `solid_analysis`.
- If the post is mostly personal feeling or preference, I will label it `emotional_opinion`.
- If the post uses exaggerated, hostile, or bait-like wording with little support, I will label it `engagement_farming`.

I will focus more on the content of the post itself than on whether the topic could make people angry.

---

## Data Collection Plan

### Where will you collect examples?

I collected examples from **r/unpopularopinion**.

### How many examples per label?

Initial dataset:

| Label | Count |
|---|---:|
| `solid_analysis` | 145 |
| `emotional_opinion` | 101 |
| `engagement_farming` | 54 |

After pruning and balancing:

| Label | Count |
|---|---:|
| `solid_analysis` | 111 |
| `emotional_opinion` | 89 |
| `engagement_farming` | 52 |

Total after pruning: **252 posts**

### What will you do if a label is underrepresented after 200 examples?

If a label is underrepresented, I will collect more examples that match that label. For example, if `engagement_farming` remains too small, I will look for posts with more exaggerated, provocative, or low-analysis wording.

I can also reduce the number of examples from overrepresented labels to make the dataset more balanced. Since I already collected more than 200 examples, pruning is a useful way to reduce imbalance. If needed, I can also use class weighting during model training so the model does not ignore the smaller label.

---

## Evaluation Metrics

Accuracy alone is not enough for this task because the labels are not perfectly balanced. A model could get high accuracy by performing well on the larger classes while doing poorly on the smaller `engagement_farming` class.

I will use the following metrics:

### Accuracy

Accuracy will show the overall percentage of posts the model classifies correctly. This is useful as a general performance measure, but it will not be the main metric because of class imbalance.

### Precision

Precision will show how often the model is correct when it predicts a specific label. This is important because I want to know whether posts labeled as `engagement_farming`, `solid_analysis`, or `emotional_opinion` are actually good matches for those categories.

### Recall

Recall will show how many posts from each label the model successfully finds. This is especially important for the smaller `engagement_farming` class because I do not want the model to miss most of those examples.

### F1 Score

F1 score balances precision and recall. I will pay close attention to **macro F1** because it treats all labels equally, even when one label has fewer examples. This makes it a better metric for this task than accuracy alone.

### Confusion Matrix

I will also use a confusion matrix to see which labels the model mixes up most often. This will help identify edge cases, such as whether the model frequently confuses `emotional_opinion` with `engagement_farming`.

---

## Definition of Success

This classifier would be genuinely useful if it can consistently identify the intent and tone of unpopular opinion posts, not just their topic.

For this project, I would consider the model successful if it achieves:

- At least **75% overall accuracy**
- At least **0.70 macro F1 score**
- No label with extremely poor recall, especially `engagement_farming`

For deployment in a real community tool, I would want stronger performance, around:

- **80%+ accuracy**
- **0.75+ macro F1 score**
- Reasonable precision and recall across all labels

A “good enough” version for a real community tool would not need to be perfect, but it should be reliable enough to assist human moderators or researchers. It should help organize posts by tone and intent while still allowing humans to review uncertain or ambiguous cases.

---

## AI Tool Plan

I used AI as part of the labeling process, but I did not rely on it blindly.

First, I collected posts from r/unpopularopinion and created my label definitions. Then I used **Codex** to help label the dataset based on those definitions. The input to Codex included the post text and the available label categories: `solid_analysis`, `emotional_opinion`, and `engagement_farming`.

I expected Codex to produce an initial label for each post. After that, I manually reviewed the labels and corrected cases where the AI misunderstood the tone, intent, or reasoning behind the post.

This was important because the labels are subjective and some posts are ambiguous. Codex helped speed up the first pass, but human review was necessary to make the labels more consistent and accurate.

To verify the output, I checked whether each label matched the label definitions. I paid special attention to edge cases where a post could fit more than one category. When the AI labeled something as `engagement_farming`, I checked whether the post was actually bait-like or just emotionally worded. When it labeled something as `solid_analysis`, I checked whether the post truly contained reasoning and not just a confident opinion.
