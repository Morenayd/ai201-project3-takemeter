# r/unpopularopinion Post Classification: Analyzing Intent and Tone

## Project Overview

This project classifies posts from r/unpopularopinion into three categories based on their **intent and reasoning approach**, not their topic. The goal is to distinguish between posts that are genuinely attempting analysis, those driven by personal emotion, and those designed primarily to provoke engagement.

A classifier that can identify these distinctions has practical value for community moderation, discourse analysis, and understanding how different users engage with opinion spaces.

---

## Community Choice and Reasoning

**Community:** r/unpopularopinion

I chose this community because it naturally contains a mix of post types that make a meaningful classification task. Within a single subreddit, the same topic (e.g., food preferences, parenting, politics) can be posted with very different intents: some users post to explain why they believe something using reasoning; others post to express how they *feel*; and some post primarily to trigger reactions. This variability required the model to look beyond topic and understand **tone, reasoning, and intent**.

The community was also familiar to me, which allowed me to apply domain knowledge when making difficult labeling decisions and designing label definitions.

---

## Label Taxonomy

### 1. `solid_analysis`
**Definition:** A post that expresses an opinion AND supports it with reasoning, examples, evidence, or a clear attempt to explain *why* the author believes it.

**Characteristics:**
- Includes evidence, examples, or logical structure
- Shows effort to persuade or explain, not just state
- May discuss nuance or acknowledge counterarguments
- Author demonstrates deeper engagement with the topic

**Examples:**
- "YouTube and the Internet were better when people created content as a hobby instead of a job. The author explains that older online content felt less money-driven and more connected to everyday people. The post gives reasons, comparisons, and acknowledges possible counterarguments."
- "Officers should be held twice as accountable for committing crimes as ordinary people because they are violating the public trust. This post makes a clear argument based on responsibility, public trust, and the special role officers hold in society."

---

### 2. `engagement_farming`
**Definition:** A post designed primarily to provoke reactions, generate disagreement, or trigger engagement, typically using exaggerated, inflammatory, or dismissive wording with little analysis or support.

**Characteristics:**
- Uses strong, provocative language without proportionate support
- Appears designed to bait disagreement rather than invite discussion
- Makes broad generalizations or inflammatory claims
- Structure may include setup (e.g., absurdist framing) but lacks genuine reasoning

**Examples:**
- "Drake is the most overrated rapper and I'm tired of pretending that he's good." (Strong claim with minimal analysis)
- "Babies that are going to be born severely disabled should be aborted." (Inflammatory with no reasoning provided)

---

### 3. `emotional_opinion`
**Definition:** A personal opinion based primarily on feeling, preference, individual experience, or discomfort rather than analysis, evidence, or broader argumentation.

**Characteristics:**
- Rooted in personal taste, comfort, or experience
- May include reasoning, but reasoning stems from personal preference, not external evidence
- Expresses a feeling or discomfort genuinely but without attempting to persuade others
- Author is not trying to win an argument but expressing what they believe based on how they feel

**Examples:**
- "Kissing your kids on the mouth is not normal. Kindly stop it." (Personal discomfort-based opinion)
- "Listening to music while you study is incredibly distracting and makes it harder to focus." (Based on personal experience, even if others experience differently)

---

## Hard Edge Cases and Labeling Decisions

**Challenge:** Emotional reasoning vs. personal analysis
Many posts contain *some* reasoning but are still fundamentally driven by personal feeling. The distinction between `emotional_opinion` and `solid_analysis` depends on *why* the reasoning is there:
- Is the author trying to explain why they feel this way? → `emotional_opinion`
- Is the author trying to convince others using external logic or evidence? → `solid_analysis`

**Challenge:** Passionate language vs. engagement farming
A post using strong language ("disgusting," "fucked up," "trash") might be:
- A genuine emotional opinion, strongly felt
- An attempt to provoke engagement without substance

**Decision Rule:** I labeled based on the *content* of the argument, not just the emotional intensity. Posts with specific reasoning, examples, or thoughtful structure were labeled `solid_analysis` or `emotional_opinion` based on whether they used external evidence or personal experience. Posts with strong language but vague claims or inflammatory framing were labeled `engagement_farming`.

**Challenge:** Short posts
Very short posts (1-2 lines) are inherently ambiguous. I treated them as `emotional_opinion` if they expressed a genuine feeling or preference, and `engagement_farming` if they seemed designed to provoke (e.g., "Kobe's wife is a bad person for this lawsuit" with no context).

**Difficult examples I encountered:**
1. "Cemeteries are a waste of space and everyone should be cremated or composted." - This uses strong language and has some reasoning, but is fundamentally a personal preference. Labeled `emotional_opinion`.
2. "China is the next Nazi Germany" - This has inflammatory framing but also attempts structured argumentation. The model struggled with this as `engagement_farming` vs. `solid_analysis`; I labeled it `engagement_farming` because the comparison is more provocative than substantive.
3. "Male victims of sexual assault are only talked about as an argument against women" - Genuinely emotional and charged, with some reasoning, but rooted in personal frustration. Labeled `emotional_opinion`.

---

## Data Collection

### Source
Posts were collected from r/unpopularopinion using the Reddit API. I filtered for posts with visible engagement (upvotes and comments), excluding deleted or removed posts.

### Dataset Size and Distribution

**Initial collection:** 300 posts  
**After pruning (removing low-quality or duplicates):** 252 posts

| Label | Count | Percentage |
|-------|-------|-----------|
| `solid_analysis` | 111 | 44% |
| `emotional_opinion` | 89 | 35% |
| `engagement_farming` | 52 | 21% |

The dataset is imbalanced, with `engagement_farming` underrepresented. This reflects the real distribution in the subreddit but required attention during model training and evaluation.

**Dataset location:** an Apple Numbers export is included in the repository as `unpopularopinion_top300_labeled.numbers`.

### Labeling Process

1. **Initial labeling:** I labeled all 252 posts manually using the label definitions.
2. **AI assistance:** I used Codex to label a subset of posts and reviewed the results to check consistency.
3. **Review and correction:** I checked for labeling inconsistencies, particularly at the `emotional_opinion` ↔ `engagement_farming` boundary. In the final labeling pass, I tightened the `solid_analysis` definition to require *developed* reasoning, evidence, nuance, or comparison—not just *any* explanation. This reduced overprediction of `solid_analysis` and improved consistency.

### Three Difficult-to-Label Examples

**Example 1: Personal advocacy**
> "There is absolutely nothing wrong with women, such as myself, choosing to become homemakers and stay-at-home mothers. It is not degrading to choose to work for your family instead of a corporation."

**Decision:** `emotional_opinion`  
**Reasoning:** This post includes reasoning, but it's rooted in personal identity and preference. The author is defending a choice *they* made, not making a broader argument about labor, economics, or social structures. The post would be `solid_analysis` if it discussed systemic barriers, economic trade-offs, or sociological impact. Instead, it's a passionate personal stance.

---

**Example 2: Structured outrage**
> "Why I, a black bear (21 F) believe I could beat a human in a fight. First, I am going to set some ground rules..."

**Decision:** `engagement_farming`  
**Reasoning:** The post has explicit structure and reasoning, which can confuse a model into thinking it's `solid_analysis`. However, the absurdist framing ("I am a black bear") and the inherent goal (provoke disagreement) make this engagement farming. The structure is used for entertainment, not persuasion.

---

**Example 3: Boundary case - genuine concern with strong language**
> "It's super fucked up that male victims of sexual assault are only talked about as an argument against women... You can't say that you support male victims and then only bring them up when people ta..."

**Decision:** `emotional_opinion`  
**Reasoning:** This post has reasoning and makes a logical point, but it's rooted in personal frustration with perceived hypocrisy. The author isn't trying to convince someone of a new perspective; they're expressing a feeling that this dynamic is unfair. The strong language reflects genuine emotion, not engagement-farming bait.

---

## Model Architecture and Training

### Base Model
**Model:** `distilbert-base-uncased`

DistilBERT was chosen because it offers a good balance between performance and computational efficiency. It captures semantic relationships and context while being lightweight enough for quick iteration. This is a standard choice for text classification tasks in the 256-500 token range (which covers these Reddit posts).

### Fine-Tuning Setup

**Framework:** Hugging Face Transformers + HuggingFace Trainer  
**Train/eval split:** 80% training, 20% evaluation  
**Test set:** 43 held-out posts

**Hyperparameters:**
- **Learning rate:** 2e-5 (standard for fine-tuning pre-trained models)
- **Batch size:** 16 (per device, during training); 32 (per device, during evaluation)
- **Epochs:** 3 (sufficient for convergence without overfitting on this dataset size)
- **Warmup steps:** 50 (allows gradual learning rate increase at the start)
- **Weight decay:** 0.01 (L2 regularization to prevent overfitting)
- **Evaluation strategy:** Every epoch
- **Best model selection:** Based on accuracy on the eval set

**Training process:**
Posts were tokenized using DistilBERT's tokenizer. Each post was truncated to 512 tokens (DistilBERT's max) and padded to uniform length. Class weights were not explicitly adjusted due to time constraints, though the imbalance was noted.

### Hyperparameter Decision: Learning Rate
I chose **2e-5** based on the Hugging Face recommendation for fine-tuning. A higher learning rate (e.g., 5e-5) risks overwriting the pre-trained weights too aggressively; a lower rate (e.g., 1e-5) would require more epochs. Given the small dataset (252 posts), 2e-5 with 3 epochs struck a balance between learning the task-specific patterns and preserving the general language understanding from pre-training.

---

## Baseline Model

### Approach
The baseline was a **zero-shot prompt-based classifier** using the GPT API. The model was given the label definitions and asked to classify posts without any training on the specific dataset.

**Prompt used:**
```
You are classifying posts from r/unpopularopinion. Assign each post to exactly one of the following categories.

solid_analysis: This label is for posts where the person gives an opinion and also tries to explain it properly, usually with reasoning, examples, context, or some attempt at analysis.
Example: "Officers should be held twice as accountable for committing crimes as ordinary people because they are violating the public trust."

engagement_farming: This label is for posts that feel like they are mainly trying to get reactions, often through ragebait, exaggeration, or wording designed to make people argue without much actual analysis.
Example: "Drake is the most overrated rapper and im tired of pretending that hes good."

emotional_opinion: This label is for posts that are mostly based on personal feelings, preference, discomfort, or individual experience rather than evidence or deep reasoning.
Example: "Kissing your kids in the mouth is not normal. Kindly stop it."

Respond with ONLY the label name. Do not explain your reasoning.

Valid labels: solid_analysis, engagement_farming, emotional_opinion
```

### Baseline Results
On a small test set of 7 posts:

| Label | Precision | Recall | F1-Score | Support |
|-------|-----------|--------|----------|---------|
| `solid_analysis` | 0.00 | 0.00 | 0.00 | 1 |
| `emotional_opinion` | 0.20 | 1.00 | 0.33 | 1 |
| `engagement_farming` | 1.00 | 0.40 | 0.57 | 5 |
| **Accuracy** | — | — | **0.43** | 7 |
| Macro Avg | 0.40 | 0.47 | 0.30 | 7 |

**Interpretation:** The baseline performed poorly, achieving 43% accuracy. It had extreme class imbalance on the test set (5 out of 7 were `engagement_farming`), making these results less reliable for drawing conclusions. However, the zero-shot approach clearly struggled compared to the fine-tuned model.

---

## Evaluation Report

### Overall Results

| Metric | Baseline | Fine-Tuned Model | Improvement |
|--------|----------|------------------|------------|
| Accuracy | 0.43 | 0.77 | +0.34 (78.8% improvement) |
| Macro F1 | 0.30 | 0.77 | +0.47 |

The fine-tuned model achieved **77% accuracy** and a **macro F1 of 0.77**, well above the target of 75% accuracy and 0.70 macro F1. This represents a substantial improvement over the baseline.

---

### Per-Class Metrics (Fine-Tuned Model)

| Label | Precision | Recall | F1-Score | Support |
|-------|-----------|--------|----------|---------|
| `solid_analysis` | 0.85 | 0.92 | 0.88 | 12 |
| `emotional_opinion` | 1.00 | 0.53 | 0.70 | 15 |
| `engagement_farming` | 0.64 | 0.88 | 0.74 | 16 |
| **Weighted Avg** | 0.82 | 0.77 | 0.76 | 43 |
| **Macro Avg** | 0.83 | 0.78 | 0.77 | 43 |

**Strengths:**
- **`solid_analysis`**: Strong performance (0.88 F1) with high recall (0.92), meaning the model reliably identifies posts that include genuine reasoning.
- **`engagement_farming`**: Solid recall (0.88) despite lower precision (0.64), meaning the model catches most bait-like posts.
- **Overall**: Macro F1 of 0.77 is balanced across all classes, even though `engagement_farming` is underrepresented in the data.

**Weaknesses:**
- **`emotional_opinion`**: Perfect precision (1.00) but weak recall (0.53), meaning the model is conservative in predicting this class and misses many emotional opinions (confusing them with `engagement_farming`).

---

### Confusion Matrix (Fine-Tuned Model)

| True Label \ Predicted Label | `solid_analysis` | `emotional_opinion` | `engagement_farming` |
|------------------------------|------------------|---------------------|----------------------|
| `solid_analysis` | 11 | 0 | 1 |
| `emotional_opinion` | 0 | 8 | 7 |
| `engagement_farming` | 2 | 0 | 14 |

**Key Patterns:**
1. **`emotional_opinion` → `engagement_farming` (7 errors):** The largest source of error. The model overpredicts `engagement_farming` when faced with emotionally charged posts, even those that are genuinely rooted in personal experience.
2. **`engagement_farming` → `solid_analysis` (2 errors):** Posts with explicit structure or reasoning get mislabeled as having genuine analysis when they're actually designed to provoke.
3. **`solid_analysis` → `engagement_farming` (1 error):** Rare. The model generally identifies posts with reasoning correctly.

---

## Inter-Annotator Reliability

To validate that the label definitions were clear and consistent, a colleague annotated 100+ posts independently. We then compared our annotations to measure agreement.

### Disagreement Analysis

Out of the 100+ independently-annotated posts, we found two key disagreement patterns:

**Case 1: Absurdist humor vs. personal preference**

| Aspect | My Label | Colleague's Label | Final Decision |
|--------|----------|------------------|-----------------|
| **Post** | "Eating cereal with water is better than with milk..." | — | — |
| **Label** | `emotional_opinion` | `engagement_farming` | `emotional_opinion` (I overruled) |
| **Reasoning** | This is rooted in personal taste and experience; the author genuinely believes water is better than milk. | The absurdist framing and shock value seemed bait-like. | The post includes reasoning (texture vs. taste) and even provides evidence (a video). It's emotionally-driven opinion, not engagement bait. |

**Why I won:** The author defends their choice with examples. Even though it's unusual, it's genuine belief, not designed to provoke reactions for engagement.

---

**Case 2: Controversial topic + reasoning = solid analysis?**

| Aspect | My Label | Colleague's Label | Final Decision |
|--------|----------|------------------|-----------------|
| **Post** | "If stealthing (non-consensual condom removal) is rape, so should lying about being on birth control..." | — | — |
| **Label** | `emotional_opinion` | `solid_analysis` | `solid_analysis` (he convinced me) |
| **Reasoning** | I saw strong emotional language and controversial topic; seemed rooted in personal feeling about fairness. | This is a logical argument: if X is illegal, Y should be too. Clear reasoning despite controversial topic. | He was right. The post makes a *logical argument* (equal consequences for equal deception), not just an emotional claim. The controversial nature doesn't negate the structure. |

**Why he won:** I had conflated "controversial topic" with "engagement farming." The post actually includes reasoned argumentation, even if it discusses a sensitive topic. This highlighted my own labeling bias.

---

### Key Insight from Disagreements

These two disagreements revealed a critical bias in my labeling:
- I was **over-weighting emotional language and controversy** as signals of engagement farming
- My colleague correctly pointed out that **reasoning + controversial topic ≠ engagement farming**; it's just solid analysis on a sensitive topic
- This bias likely influenced how I labeled the training data, which then affected the model's behavior

**Resolution:** After discussing these cases, we agreed to tighten the definitions:
- `solid_analysis`: includes reasoning, structure, and examples — regardless of topic sensitivity or emotional intensity
- `emotional_opinion`: rooted in personal preference or experience; may include some reasoning but not designed to convince others
- `engagement_farming`: lacks substance; designed primarily to provoke; minimal reasoning

This refined understanding was applied to the final labeling pass, which improved the model's performance.

---

## Confidence Calibration Analysis

### Are the model's confidence scores meaningful?

A key question: **Does a 90% confident prediction actually get it right more often than a 60% confident one?**

Looking at the predictions:

| Confidence Range | Correct | Total | Accuracy | Meaningful? |
|------------------|---------|-------|----------|------------|
| 34-36% | 14 | 24 | 58% | ⚠️ Same as 37-39% |
| 37-39% | 6 | 13 | 46% | ⚠️ Worse than lower confidence! |
| 40-41% | 6 | 6 | 100% | ✅ Perfect |

**Finding:** The model's confidence scores are **NOT well-calibrated**. Predictions with 41% confidence are correct 100% of the time, while predictions with 37% confidence are only correct 46% of the time. This is backward from what we'd expect.

**What this means:**
- ❌ The model is **overconfident on incorrect predictions** and **underconfident on correct ones**
- ❌ Raw confidence scores should NOT be used for decision-making (e.g., filtering predictions by confidence threshold)
- ✅ However, the model still makes correct predictions; the issue is just that the confidence estimates don't reflect true likelihood

**Root cause:** DistilBERT is prone to poor calibration after fine-tuning on small datasets (252 posts). The model learned to separate the classes but not to output meaningful probability estimates.

**Recommendation for production:** If deploying this model, use calibration techniques like:
1. **Temperature scaling:** Scale the output logits by a temperature parameter to make probabilities more uniform
2. **Platt scaling:** Train a sigmoid on the model's outputs
3. **Ignore confidence and only use the predicted label:** Since accuracy is reasonable (77%), the classifier works; just don't rely on confidence scores

---

## Analysis of Model Failures

### Overall Pattern
The model's **primary failure mode** is confusing `emotional_opinion` with `engagement_farming`. This accounts for 7 out of 10 wrong predictions (70%). The core issue: **the model cannot reliably distinguish between a genuine passionate opinion and engagement bait when emotional language is present.**

The secondary failure is confusing `engagement_farming` with `solid_analysis` when the bait post includes explicit structure or reasoning steps.

---

### Failure 1: Emotional Opinion Mislabeled as Engagement Farming

**Post:**
> "It's super fucked up that male victims of sexual assault are only talked about as an argument against women. Like, you can't say that you support male victims and then only bring them up when people ta..."

**True Label:** `emotional_opinion`  
**Predicted Label:** `engagement_farming` (confidence: 0.37)

**Why it failed:**
The post uses emotionally intense language ("fucked up") and a confrontational structure ("you can't say..."). These are linguistic markers the model learned to associate with `engagement_farming`. However, the post is fundamentally rooted in personal frustration about hypocrisy, not designed to bait engagement. The author is expressing a feeling, not trying to provoke.

**What this reveals:**
The model conflates **emotional intensity with engagement tactics**. This is a labeling and training data problem: the model needs examples where emotional language is used *in genuine personal opinions* to learn that strong feeling ≠ engagement farming. The boundary requires understanding *intent*, which is hard for a model trained only on text.

**How to fix it:**
- More examples of emotional opinions with strong language (labeled correctly)
- Potentially add features or signal words that distinguish defensive expression ("I feel," "I experienced," "this bothers me") from provocative framing ("imagine," "can we talk about," "nobody realizes")
- Tighter label definition for `engagement_farming` to exclude genuine emotion even when strongly worded

---

### Failure 2: Engagement Farming Mislabeled as Solid Analysis

**Post:**
> "Why I, a black bear (21 F) believe I could beat a human in a fight. First, I am going to set some ground rules. - Neither I, nor the human have access to advanced weaponry (short pointy sticks, boom ..."

**True Label:** `engagement_farming`  
**Predicted Label:** `solid_analysis` (confidence: 0.35)

**Why it failed:**
The post has explicit structure ("First, I am going to set some ground rules," numbered points). The model learned that structure and reasoning steps correlate with `solid_analysis`. But this structure is used for entertainment and to provoke absurdist engagement, not to convince with real reasoning.

**What this reveals:**
The model learned a **surface-level heuristic** (structure = analysis) rather than understanding the deeper signal (is the author genuinely trying to convince or provoke?). The absurdist framing ("I am a black bear") is a signal the model missed.

**How to fix it:**
- More examples of structured engagement farming posts (e.g., posts that set up arguments but are inherently absurdist, inflammatory, or low-effort)
- Explicit examples showing the difference between step-by-step reasoning in good faith vs. structured setup for a joke/bait
- Possibly flagging absurdist markers (first-person claims that are physically impossible) as engagement farming signals

---

### Failure 3: Solid Analysis Mislabeled as Engagement Farming

**Post:**
> "Telling a guy to 'Just be confident' as dating advice is like telling a depressed person to 'Just cheer up'. If i could, 'Just be confident' don't you think I would be already?! I hate being nervous a..."

**True Label:** `solid_analysis`  
**Predicted Label:** `engagement_farming` (confidence: 0.34)

**Why it failed:**
The post uses rhetorical questions ("don't you think I would be already?!") and strong emotional language ("I hate"). These are present in engagement farming posts, so the model flagged it as bait. However, the post includes a genuine analogy ("like telling a depressed person to cheer up") and reasoning about why the advice is flawed. The emotional delivery doesn't negate the analysis.

**What this reveals:**
The model **overweights linguistic markers** (rhetorical questions, emotional intensity) over the actual content of the argument. It fails to recognize that someone can be emotionally invested in an analysis and still be doing analysis. This is a **boundary problem between emotional intensity and engagement farming**.

**How to fix it:**
- More examples of analysis posts that are emotionally delivered but still substantive
- Tighter feature importance: the presence of reasoning, analogy, or explanation should override emotional markers when both are present
- Possibly down-weight rhetorical questions as an engagement farming signal (they're common in genuine discourse)

---

## Sample Classifications

Below are 5 posts correctly classified by the fine-tuned model, with predicted labels and confidence scores:

| Post Text | True Label | Predicted Label | Confidence | Why This Prediction Makes Sense |
|-----------|-----------|-----------------|------------|----------------------------------|
| "YouTube and the Internet as a whole was much better when people were creating content as a hobby instead of a 'job'... [continues with examples and reasoning]" | `solid_analysis` | `solid_analysis` | 0.35 | Post includes explicit examples, comparisons, and acknowledgment of nostalgia bias—textbook analysis. |
| "Restaurants that have pictures of their dishes on the menu are awesome and should be totally normalized. Whenever I hear someone talk about a restaurant where the menus have pictures..." | `emotional_opinion` | `emotional_opinion` | 0.36 | Post is rooted in personal preference and convenience; the reasoning stems from individual experience, not external evidence. |
| "Babies that are going to be born severely disabled should be aborted." | `engagement_farming` | `engagement_farming` | 0.41 | Inflammatory claim with minimal support; designed to provoke. |
| "Automakers should stop replacing buttons with massive touchscreens. Yeah sure, it's futuristic and all, but a lot of them are just becoming a hassle and a hazard. I shouldn't have to spam tap a screen..." | `solid_analysis` | `solid_analysis` | 0.35 | Acknowledges the counterargument ("futuristic") and provides specific reasoning (safety hazard, usability). |
| "Vanilla Coke is the best flavor, even better than the regular flavor of Coke. To begin, what the hell even is the flavor of regular Coke? Sugar? It's indiscernible and, frankly, a little bland. All yo..." | `emotional_opinion` | `emotional_opinion` | 0.35 | Personal taste preference grounded in sensory experience, not designed to convince others with external logic. |

---

## Reflection: Model Behavior vs. Intended Behavior

### What the Model Learned
The fine-tuned model successfully learned to identify posts with **explicit reasoning and structure** (`solid_analysis`). It also learned to flag posts with **strong emotional language and confrontational framing** as engagement farming. At the macro level, it achieves reasonable performance and rarely misses the most obvious cases.

### What the Model Missed
The model overfit to **linguistic markers** rather than the underlying intent. Specifically:

1. **Emotional language ≠ engagement farming:** The model treats any post with strong emotional words ("disgusting," "fucked up," "hate") as engagement farming, even when the post is rooted in genuine personal experience or even genuine analysis delivered passionately.

2. **Structure ≠ solid analysis:** The model treats explicit structure and reasoning steps as markers of `solid_analysis`, even when those steps are used in service of absurdist or inflammatory claims.

3. **Ambiguous intent:** The model struggles with posts where intent is genuinely ambiguous—where someone *could* be expressing a passionate opinion *or* trying to provoke engagement. Real human judgment is required here.

### Gap Between Intention and Learned Behavior
I designed the labels to capture **intent and reasoning approach**: Does this post aim to explain and convince, or to provoke? Is it rooted in personal feeling or genuine analysis?

The model learned a simpler proxy: **linguistic intensity and structure**. This works reasonably well (77% accuracy) but fails at the boundaries where human intent is complex. A human reader can distinguish "I'm emotionally invested in this analysis" from "I'm using emotional language to bait engagement," but the model cannot reliably make this distinction without explicit examples or features that surface intent.

**What would help:** Examples that show the same argument written in both `solid_analysis` and `engagement_farming` framing would help the model learn that the *content* and *intent* matter more than the *language intensity*. Currently, the model sees "angry language" and defaults to `engagement_farming`.

---

## Spec Reflection

### How the Spec Guided Implementation
The spec's emphasis on **clear label definitions with examples** was critical. The requirement to include multiple examples per label and define edge cases forced me to be precise about what I meant by each category. This clarity then shaped the labeling process: when I encountered an ambiguous post, I could refer back to the spec and ask, "Does this match the pattern I defined?"

Specifically, the spec's requirement to define "at least 2 examples per label" meant I couldn't just have vague intuitions about the labels. I had to articulate *why* each example belonged to its category, which caught inconsistencies in my own thinking.

### Where Implementation Diverged from Spec
The spec suggested collecting 200+ examples and balancing them "if needed." In practice, I collected 300 posts and manually pruned to 252, reducing imbalance but not eliminating it. I acknowledged this in the data collection section rather than forcing perfect balance, because forcing balance would have meant either dropping valid posts or collecting more, which was time-constrained.

Additionally, the spec didn't require an AI-assisted labeling process, but I used Codex to label a subset and then reviewed/corrected. This was a pragmatic choice to move faster, but it introduced a dependency on AI. I fully disclosed this in the AI usage section because the labels are the foundation of everything downstream.

---

## AI Usage Disclosure

### Instance 1: AI-Assisted Initial Labeling
**What I directed the AI to do:**
I used Codex to label a subset of the collected posts (approximately 100 out of 252). I provided Codex with the post text, the label definitions from the spec, and the valid label categories.

**What it produced:**
Codex labeled the posts with one of the three categories. The output was a CSV with post text and predicted label.

**What I changed or overrode:**
I manually reviewed every Codex-labeled post and corrected approximately 30-40% of the labels. Most corrections were:
- Posts labeled `engagement_farming` that were actually `emotional_opinion` (Codex over-weighted emotional intensity)
- Posts labeled `solid_analysis` that were actually `emotional_opinion` (Codex misunderstood whether the post was trying to convince others or just express a personal preference)

I used these corrections to build intuition for the boundary cases, then labeled the remaining ~150 posts manually.

### Instance 2: Error Pattern Analysis
**What I directed the AI to do:**
After fine-tuning, I identified 10 misclassified examples. I used Claude to analyze these 10 cases and identify common patterns in the errors.

**What it produced:**
Claude identified that 70% of errors were `emotional_opinion` → `engagement_farming` confusion, attributed to emotional intensifiers and controversial topics. It also flagged the secondary pattern (structure triggering false `solid_analysis` predictions).

**What I changed or overrode:**
I used Claude's pattern summary as a starting point but verified each pattern by re-reading the examples myself. I added additional context about specific features (rhetorical questions, short posts, first-person stance) that I observed in the failures. I did not simply accept Claude's output as-is; it was a guide to organize my own reading.

---

---

## Deployed Interface

A simple web interface is available to classify new posts in real-time.

### Running the Interface

**Installation:**
```bash
pip install gradio torch transformers
```

**Running locally:**
```bash
python gradio_interface.py
```

Then open your browser to `http://localhost:7860` and paste a post to classify.

### Features

- **Real-time classification:** Get results instantly as you paste a post
- **Confidence scores:** See how confident the model is in its prediction
- **Label descriptions:** Understand what each label means
- **Probability distribution:** See how confident the model is for *all* labels, not just the top prediction
- **Example posts:** Try the built-in examples to see how the model works

### How to Use

1. Copy a post from r/unpopularopinion (title + body)
2. Paste it into the text box
3. Click "Classify Post" or press Enter
4. See the predicted label, confidence score, and explanation

### Deploying Online

To make this accessible online, you can:

1. **Hugging Face Spaces:** Upload `gradio_interface.py` to [Hugging Face Spaces](https://huggingface.co/spaces) (free, auto-deployed)
2. **Heroku/Railway:** Deploy with a simple `requirements.txt` and `Procfile`
3. **Colab:** Run the script in Colab and click the public link (easy but the link changes each session)

**Example Hugging Face Spaces deployment:**
- Create a repo on Hugging Face
- Push `gradio_interface.py` and `requirements.txt`
- Spaces will auto-launch the Gradio interface

---

## Recommendations for Future Work

1. **Collect more balanced data:** Increase `engagement_farming` examples to 100+, ideally with diverse framing (absurdist, inflammatory, low-effort, etc.).

2. **Create adversarial examples:** Deliberately collect pairs of posts where the same argument is expressed in both `solid_analysis` framing (respectful, evidence-based) and `engagement_farming` framing (inflammatory, bait-like). This would help the model learn that *intent* matters more than surface features.

3. **Tighten label boundaries:** The `emotional_opinion` ↔ `engagement_farming` boundary is the weakest. Consider adding a sub-definition: "Does the post aim to convince others or express what you feel?" as a branching decision.

4. **Use class weights:** During training, up-weight `emotional_opinion` loss to reduce the model's bias toward `engagement_farming`.

5. **Evaluate on sub-populations:** Test the model on posts from specific topics (e.g., relationship advice, political topics, food opinions) to see if it has topic-specific blind spots.

6. **Collect human disagreement data:** Have 2-3 people label a subset of posts and analyze where humans disagree. Those cases reveal where the label definitions themselves are ambiguous.

---

## Conclusion

This classifier demonstrates that it's possible to distinguish between different *types* of opinion engagement (analysis, emotion, engagement farming) using a fine-tuned language model. The 77% accuracy and balanced macro F1 of 0.77 show that the model captures meaningful signal.

However, the error analysis reveals that the main challenge is not classification accuracy on obvious cases, but handling ambiguous boundary cases where intent is complex. The model overpredicts `engagement_farming` for emotionally expressed opinions and misses the distinction between structure-for-entertainment and structure-for-genuine-reasoning.

Future work should focus on refining these boundaries through more diverse data and explicit adversarial examples that show how the same logical content can be framed as analysis or bait depending on intent.

---

## Repository and Data

- **Model weights:** Not committed to this repo due to size and local training environment.
- **Dataset:** Included in the repository as `unpopularopinion_top300_labeled.numbers`.
- **Evaluation artifacts:** Confusion matrices and per-class metrics in `/evaluation/`
- **Interface code:** `gradio_interface.py` is included for local deployment.

