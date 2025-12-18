import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

from transformers import pipeline

# Use the simpler pipeline approach without kenlm dependency
pipe = pipeline("audio-classification", model="Hatman/audio-emotion-detection")

print("Model loaded successfully!")
print("Pipeline:", pipe)