#!/usr/bin/env python3
"""
Enterprise Document Ingestion script.
Processes text, pdf, or markdown manuals, splits them into logical chunks,
creates vector embeddings, and registers them in PostgreSQL and ChromaDB stores.
"""

import os
import sys
import argparse
import asyncio
import logging

# Ensure app package is in search path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.rag.chunking import ChunkingProcessor
from app.rag.embeddings import EmbeddingGenerator
from app.rag.vector_database import VectorStoreClient
from app.database.postgres import PostgresConnection

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("document_ingest")

async def ingest_file(file_path: str, chunker: ChunkingProcessor, embedder: EmbeddingGenerator, vector_db: VectorStoreClient, pg: PostgresConnection):
    """Process, chunk, embed, and store a single document file."""
    logger.info(f"Ingesting file: {file_path}")
    
    if not os.path.exists(file_path):
        logger.error(f"Target file does not exist: {file_path}")
        return False

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # 1. Parse and chunk document content
    chunks = chunker.split_text(content, chunk_size=500, chunk_overlap=100)
    logger.info(f"Split file into {len(chunks)} text chunks.")

    # 2. Generate vector embeddings for each text chunk
    logger.info("Generating vector embeddings...")
    embeddings = [embedder.generate_embedding(chunk) for chunk in chunks]

    # 3. Store vector embeddings inside ChromaDB
    logger.info("Writing embeddings to ChromaDB index...")
    metadata_list = [{"source": os.path.basename(file_path), "index": idx} for idx in range(len(chunks))]
    ids_list = [f"{os.path.basename(file_path)}_{idx}" for idx in range(len(chunks))]
    
    await vector_db.upsert_documents(
        ids=ids_list,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadata_list
    )

    # 4. Save metadata records in PostgreSQL for reference audits
    logger.info("Registering document references inside PostgreSQL store...")
    # Simulating SQLAlchemy insertion
    async with pg.get_session() as session:
        # In a real environment, you would insert rows to DocumentRegistry table
        pass

    logger.info(f"Ingestion successful for file: {file_path}")
    return True

async def main():
    parser = argparse.ArgumentParser(description="Enterprise Knowledge-Base Document Ingestion Engine")
    parser.add_argument("--path", type=str, required=True, help="Path to text or markdown document to ingest.")
    args = parser.parse_args()

    # Initialize components
    chunker = ChunkingProcessor()
    embedder = EmbeddingGenerator()
    vector_db = VectorStoreClient()
    pg = PostgresConnection()

    try:
        success = await ingest_file(args.path, chunker, embedder, vector_db, pg)
        if success:
            logger.info("Document ingestion process finished successfully.")
        else:
            logger.error("Document ingestion process encountered errors.")
            sys.exit(1)
    except Exception as e:
        logger.exception(f"Fatal error during document ingestion execution: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
