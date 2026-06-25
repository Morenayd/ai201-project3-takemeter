"""
Gradio Interface for r/unpopularopinion Post Classifier
Deploy your fine-tuned model with a simple web interface.

Installation:
    pip install gradio torch transformers

Run:
    python gradio_interface.py
    
Then open the URL in your browser (usually http://localhost:7860)
"""

import gradio as gr
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import os

# ============================================================================
# Model Setup
# ============================================================================

# Path to your fine-tuned model
MODEL_PATH = "./takemeter-model"

# Load model and tokenizer
print("Loading model...")
if os.path.isdir(MODEL_PATH):
    print(f"Using local fine-tuned model at {MODEL_PATH}")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)
else:
    print(f"Warning: Local model directory not found at {MODEL_PATH}. Falling back to distilbert-base-uncased.")
    tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")
    model = AutoModelForSequenceClassification.from_pretrained(
        "distilbert-base-uncased",
        num_labels=3
    )

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = model.to(device)
model.eval()

# Label mapping
ID_TO_LABEL = {
    0: "solid_analysis",
    1: "emotional_opinion",
    2: "engagement_farming"
}

LABEL_DESCRIPTIONS = {
    "solid_analysis": "✅ This post includes reasoning, examples, or evidence. The author attempts to explain why they believe their opinion.",
    "emotional_opinion": "💭 This post expresses a personal feeling, preference, or individual experience. It's rooted in how the author feels, not external evidence.",
    "engagement_farming": "⚡ This post appears designed to provoke reactions or generate disagreement, often using strong language with little analysis."
}

# ============================================================================
# Classification Function
# ============================================================================

def classify_post(post_text):
    """
    Classify a single post and return label + confidence + explanation.
    """
    if not post_text or len(post_text.strip()) == 0:
        return "Error", "Please enter a post", 0.0, ""
    
    # Tokenize
    inputs = tokenizer(
        post_text,
        return_tensors="pt",
        truncation=True,
        max_length=512,
        padding=True
    ).to(device)
    
    # Predict
    with torch.no_grad():
        outputs = model(**inputs)
    
    logits = outputs.logits
    probabilities = torch.nn.functional.softmax(logits, dim=-1)
    
    # Get top prediction
    predicted_id = torch.argmax(probabilities, dim=-1).item()
    confidence = probabilities[0][predicted_id].item()
    label = ID_TO_LABEL[predicted_id]
    
    # Get description
    description = LABEL_DESCRIPTIONS[label]
    
    # Get probability distribution for all classes
    all_probs = probabilities[0].detach().cpu().numpy()
    prob_text = "\n".join([
        f"{ID_TO_LABEL[i]}: {all_probs[i]:.1%}"
        for i in range(len(ID_TO_LABEL))
    ])
    
    return label, confidence, description, prob_text

# ============================================================================
# Gradio Interface
# ============================================================================

def create_interface():
    """
    Create and launch the Gradio interface.
    """
    
    with gr.Blocks(title="r/unpopularopinion Post Classifier", theme=gr.themes.Soft()) as demo:
        
        gr.Markdown("# r/unpopularopinion Post Classifier")
        gr.Markdown("""
        **Classify posts from r/unpopularopinion by analyzing their intent and tone.**
        
        This classifier distinguishes between:
        - **solid_analysis**: Posts with reasoning and evidence
        - **emotional_opinion**: Posts based on personal feeling or experience
        - **engagement_farming**: Posts designed to provoke engagement
        
        Paste a Reddit post below and the model will classify it instantly.
        """)
        
        with gr.Row():
            with gr.Column():
                # Input
                post_input = gr.Textbox(
                    label="Enter a post from r/unpopularopinion",
                    placeholder="Paste the post text here (title + body works best)...",
                    lines=6,
                    info="The model works best with posts that have at least 2-3 sentences."
                )
                
                # Submit button
                submit_btn = gr.Button("Classify Post", variant="primary", size="lg")
        
        with gr.Row():
            with gr.Column():
                # Output: Predicted label
                predicted_label = gr.Textbox(
                    label="Predicted Label",
                    interactive=False,
                    text_align="center"
                )
                
                # Output: Confidence
                confidence_display = gr.Textbox(
                    label="Confidence Score",
                    interactive=False,
                    text_align="center"
                )
            
            with gr.Column():
                # Output: Description
                description = gr.Textbox(
                    label="What this label means",
                    interactive=False,
                    lines=3
                )
        
        with gr.Row():
            # Output: Probability distribution
            prob_dist = gr.Textbox(
                label="Full Probability Distribution",
                interactive=False,
                lines=3,
                info="Confidence for each label"
            )
        
        # Examples
        gr.Examples(
            examples=[
                ["YouTube was better when people created content as a hobby instead of a job. The internet feels more corporate and less personal now."],
                ["Babies with severe disabilities should be aborted."],
                ["Kissing your kids on the mouth is not normal. Kindly stop it."],
                ["Officers should be held twice as accountable for committing crimes as ordinary people because they are violating the public trust."]
            ],
            inputs=post_input,
            label="Try these examples"
        )
        
        # Function to call classification
        def classify_with_display(text):
            label, confidence, desc, probs = classify_post(text)
            
            if label == "Error":
                return label, confidence, desc, ""
            
            return f"🎯 {label.upper()}", f"{confidence:.1%}", desc, probs
        
        # Connect submit button
        submit_btn.click(
            fn=classify_with_display,
            inputs=post_input,
            outputs=[predicted_label, confidence_display, description, prob_dist]
        )
        
        # Also allow pressing Enter to classify
        post_input.submit(
            fn=classify_with_display,
            inputs=post_input,
            outputs=[predicted_label, confidence_display, description, prob_dist]
        )
        
        # Footer
        gr.Markdown("""
        ---
        
        **About this model:**
        - **Base model:** DistilBERT
        - **Training data:** 252 posts from r/unpopularopinion
        - **Accuracy:** 77% on test set
        - **Last updated:** 2026-06-24
        
        **Note:** This classifier captures patterns in the training data. 
        It may make mistakes on ambiguous posts or posts with unusual writing styles.
        """)
    
    return demo

# ============================================================================
# Main
# ============================================================================

if __name__ == "__main__":
    # Create and launch interface
    demo = create_interface()
    
    # Launch with these settings:
    # - share=False: doesn't create a public link
    # - server_name="0.0.0.0": allows access from other machines on the network
    # - server_port=7860: default Gradio port
    
    launch_kwargs = {
        "share": False,
        "server_name": "127.0.0.1",
        "server_port": 7860,
        "show_error": True,
    }

    try:
        demo.launch(**launch_kwargs)
    except OSError as e:
        if "Cannot find empty port" in str(e):
            print("Port 7860 is in use. Trying port 7861...")
            launch_kwargs["server_port"] = 7861
            demo.launch(**launch_kwargs)
        else:
            raise
