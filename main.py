import os
from dotenv import load_dotenv
from huggingface_hub import login
from datasets import load_dataset

# Load variables from .env into the system environment
load_dotenv()

finetune_dataset = load_dataset("mosaicml/instruct-v3")

