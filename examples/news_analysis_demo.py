#!/usr/bin/env python3
"""ADDM Loop Regulator: News Analysis Example"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from dotenv import load_dotenv
load_dotenv()  # Load .env file

from addm_loopregulator import LoopRegulator

def main():
    """Demonstrate news analysis workflow."""

    print("📰 ADDM Loop Regulator - News Analysis Demo")
    print("=" * 50)

    # Configuration
    API_KEY = os.getenv("OPENROUTER_API_KEY")
    if not API_KEY:
        print("❌ Please set OPENROUTER_API_KEY environment variable or create .env file")
        return 1

    # Initialize Loop Regulator
    try:
        regulator = LoopRegulator(
            api_key=API_KEY,
            workflow_mode="news_analysis",
            confidence_threshold=0.95,  # Very high to force multiple iterations
            max_iterations=4,           # Show loop behavior
            context_threshold=24576,    # 24K context for news
            chunk_size=24576           # 24K chunks
        )
        print("✓ Loop Regulator initialized successfully")
    except Exception as e:
        print(f"❌ Initialization failed: {e}")
        return 1

    # Define news analysis prompt
    news_prompt = """
    What happened with AI regulation recently? Give me the basics.
    """

    print(f"📋 Initial Prompt: {news_prompt.strip()}")
    print("\n🔄 Starting iterative news analysis...")

    # Execute workflow
    try:
        result = regulator.execute_workflow(
            initial_prompt=news_prompt.strip(),
            output_prefix="news_demo"
        )
    except Exception as e:
        print(f"❌ Workflow execution failed: {e}")
        return 1

    # Display results
    print("\n✅ Workflow Complete!")
    print("═" * 50)
    print(f"Workflow ID: {result['workflow_id']}")
    print(f"Iterations: {result['iterations']}")
    print(f"Final Decision: {result['final_decision']}")
    print(f"Total characters: {result['total_chars']}")

    # Show generated files
    if result['chunked_files']:
        print("\n📁 Generated Chunk Files:")
        for i, file_path in enumerate(result['chunked_files'], 1):
            print(f"  {i}. {os.path.basename(file_path)}")
    else:
        print("No files generated")

    # Summary
    print("\n📊 Workflow Summary:")
    print(f"Total characters: {result['total_chars']:,}")
    print(f"Response iterations: {len(result['all_responses'])}")
    print("✓ Demonstrated ADDM ternary decision making")
    print("✓ Showed progressive news enhancement")

    return 0

if __name__ == "__main__":
    sys.exit(main())
