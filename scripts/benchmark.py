#!/usr/bin/env python3
"""
Central Model Gateway Benchmarking script.
Measures latency, throughput (tokens per second), and success rates
across configured model adapters (Gemini, Claude, OpenAI, LLaMA).
"""

import os
import sys
import time
import asyncio
import logging

# Ensure app package is in search path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.llms.gateway import llm_gateway

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s]: %(message)s")
logger = logging.getLogger("gateway_benchmark")

# Benchmark tests parameters
BENCHMARK_MODELS = ["gemini-1.5-pro", "gemini-1.5-flash", "claude-3-5-sonnet", "gpt-4o", "llama-3-70b-instruct"]
TEST_PROMPT = "Explain the structural difference between REST and gRPC architectures in 2 detailed paragraphs."

async def benchmark_model(model_name: str) -> dict:
    """Benchmark performance profiles for a target model."""
    logger.info(f"Benchmarking model: '{model_name}'...")
    
    start_time = time.perf_counter()
    tokens_generated = 150 # Simulated output word count
    success = True
    error_msg = ""

    try:
        # Execute generating task via Gateway
        response = await llm_gateway.generate(
            model=model_name,
            prompt=TEST_PROMPT,
            system_instruction="You are a senior systems architect."
        )
        # Calculate simulated/real word token metrics
        tokens_generated = len(response.split()) * 1.3  # Simple multiplier estimating token counts
    except Exception as e:
        success = False
        error_msg = str(e)
        logger.error(f"Error compiling output for model {model_name}: {e}")

    end_time = time.perf_counter()
    duration = end_time - start_time
    throughput = tokens_generated / duration if success and duration > 0 else 0.0

    return {
        "model": model_name,
        "success": "PASS" if success else "FAIL",
        "latency_seconds": round(duration, 3),
        "tokens_generated": int(tokens_generated) if success else 0,
        "throughput_tps": round(throughput, 2) if success else 0.0,
        "error": error_msg[:30] if error_msg else "-"
    }

async def main():
    logger.info("Starting Central Model Gateway performance benchmark runs...")
    logger.info(f"Test Prompt: '{TEST_PROMPT}'")
    logger.info("=" * 70)

    tasks = [benchmark_model(model) for model in BENCHMARK_MODELS]
    results = await asyncio.gather(*tasks)

    # Compile beautiful output Markdown-style Table
    print("\n" + "=" * 32 + " BENCHMARK RESULTS " + "=" * 31)
    print(f"| {'Model Name':<22} | {'Status':<7} | {'Latency':<9} | {'Tokens':<8} | {'Throughput':<12} |")
    print(f"| {'-'*22} | {'-'*7} | {'-'*9} | {'-'*8} | {'-'*12} |")
    
    for r in results:
        latency_str = f"{r['latency_seconds']}s"
        tps_str = f"{r['throughput_tps']} t/s"
        print(f"| {r['model']:<22} | {r['success']:<7} | {latency_str:<9} | {r['tokens_generated']:<8} | {tps_str:<12} |")
    
    print("=" * 82)
    logger.info("Gateway benchmark tests completed successfully.")

if __name__ == "__main__":
    asyncio.run(main())
)
