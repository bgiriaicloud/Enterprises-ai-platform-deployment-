#!/usr/bin/env python3
"""
Embedding Generation utility.
Tests our central EmbeddingAdapter, producing vector representation maps
for strings or list text payloads.
"""

import os
import sys
import argparse
import logging

# Ensure app package is in search path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.rag.embeddings import EmbeddingGenerator

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s]: %(message)s")
logger = logging.getLogger("create_embeddings")

def main():
    parser = argparse.ArgumentParser(description="Create and inspect text embeddings vector profiles.")
    parser.add_argument("--text", type=str, required=True, help="Input raw text string to embed.")
    args = parser.parse_args()

    logger.info(f"Input text string: '{args.text}'")
    
    # Initialize embedding model generator
    generator = EmbeddingGenerator()
    
    logger.info("Generating embedding dimensions...")
    embedding = generator.generate_embedding(args.text)
    
    # Render metadata summary properties
    logger.info("--- Embedding Vector Characteristics ---")
    logger.info(f"Vector Dimensions: {len(embedding)}")
    logger.info(f"First 5 elements: {embedding[:5]}")
    logger.info(f"Last 5 elements: {embedding[-5:]}")
    logger.info("-----------------------------------------")

if __name__ == "__main__":
    main()
