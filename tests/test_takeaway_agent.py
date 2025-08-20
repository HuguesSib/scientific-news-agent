#!/usr/bin/env python3
"""
Simple test script for the TakeAwayWriterAgent
"""

import sys
import os

# Add src to path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.agents.take_away_writer import TakeAwayWriterAgent

def test_agent():
    """Test the takeaway agent with sample content."""
    print("🧪 Testing TakeAwayWriterAgent...")
    
    # Create agent
    agent = TakeAwayWriterAgent()
    print("✅ Agent initialized successfully")
    
    # Sample paper data
    sample_paper = {
        "title": "Attention Is All You Need",
        "summary": "We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely.",
        "content": [
            type('MockDoc', (), {
                'page_content': """
                The dominant sequence transduction models are based on complex recurrent or 
                convolutional neural networks that include an encoder and a decoder. The best 
                performing models also connect the encoder and decoder through an attention 
                mechanism. We propose a new simple network architecture, the Transformer, 
                based solely on attention mechanisms, dispensing with recurrence and convolutions 
                entirely. Experiments on two machine translation tasks show these models to be 
                superior in quality while being more parallelizable and requiring significantly 
                less time to train.
                
                The Transformer uses multi-head self-attention to allow the model to jointly 
                attend to information from different representation subspaces at different positions.
                This approach has been shown to be very effective for various NLP tasks.
                """
            })()
        ]
    }
    
    print("📄 Testing with sample Transformer paper...")
    
    # Generate takeaway
    result = agent.generate_takeaway_from_paper_dict(sample_paper)
    
    if result["success"]:
        print("✅ Takeaway generation successful!")
        print(f"📝 Generated takeaway: {result['takeaway']}")
        return True
    else:
        print(f"❌ Failed to generate takeaway: {result['error']}")
        return False

if __name__ == "__main__":
    try:
        success = test_agent()
        if success:
            print("\n🎉 All tests passed!")
            sys.exit(0)
        else:
            print("\n💥 Tests failed!")
            sys.exit(1)
    except Exception as e:
        print(f"\n💥 Test failed with exception: {e}")
        sys.exit(1)