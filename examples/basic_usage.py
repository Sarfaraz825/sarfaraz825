"""
Basic Usage Examples for YouTube Automation AI Agent
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.ai_engine import ai_engine
from src.youtube_manager import youtube_manager
from src.thumbnail_generator import thumbnail_generator
from src.scheduler import automation_scheduler

def example_1_generate_ideas():
    """Example 1: Generate video ideas"""
    print("=" * 60)
    print("Example 1: Generating Video Ideas")
    print("=" * 60)
    
    ideas = ai_engine.generate_video_ideas(count=5, niche="technology")
    
    for i, idea in enumerate(ideas, 1):
        print(f"\nIdea #{i}")
        print(f"Title: {idea.get('title', 'N/A')}")
        print(f"Description: {idea.get('description', 'N/A')}")
        print(f"Length: {idea.get('length', 'N/A')}")

def example_2_generate_script():
    """Example 2: Generate a video script"""
    print("\n" + "=" * 60)
    print("Example 2: Generating Video Script")
    print("=" * 60)
    
    title = "How to Build an AI Agent in Python"
    script_data = ai_engine.generate_script(title)
    
    print(f"\nTitle: {title}")
    print(f"Word Count: {script_data['word_count']}")
    print(f"Estimated Duration: {script_data['estimated_duration']}")
    print(f"\nScript Preview (first 500 chars):")
    print(script_data['script'][:500] + "...")

def example_3_generate_metadata():
    """Example 3: Generate video metadata"""
    print("\n" + "=" * 60)
    print("Example 3: Generating Video Metadata")
    print("=" * 60)
    
    title = "10 Python Tips Every Developer Should Know"
    metadata = ai_engine.generate_video_metadata(title)
    
    print(f"\nTitle: {title}")
    print(f"\nDescription Preview:")
    print(metadata.get('description', 'N/A')[:200] + "...")
    print(f"\nTags: {', '.join(metadata.get('tags', [])[:10])}")
    print(f"\nHashtags: {' '.join(metadata.get('hashtags', []))}")

def example_4_create_thumbnail():
    """Example 4: Create a thumbnail"""
    print("\n" + "=" * 60)
    print("Example 4: Creating Thumbnail")
    print("=" * 60)
    
    text = "AI AGENT"
    styles = ['modern', 'minimalist', 'bold', 'professional']
    
    for style in styles:
        path = thumbnail_generator.create_thumbnail(
            text=text,
            style=style
        )
        print(f"Created {style} thumbnail: {path}")

def example_5_complete_workflow():
    """Example 5: Complete content generation workflow"""
    print("\n" + "=" * 60)
    print("Example 5: Complete Content Workflow")
    print("=" * 60)
    
    # Step 1: Generate ideas
    print("\n1. Generating video ideas...")
    ideas = ai_engine.generate_video_ideas(count=3)
    selected_idea = ideas[0]
    title = selected_idea.get('title', 'Untitled')
    print(f"   Selected: {title}")
    
    # Step 2: Generate script
    print("\n2. Generating script...")
    script_data = ai_engine.generate_script(title)
    print(f"   Script length: {script_data['word_count']} words")
    
    # Step 3: Generate metadata
    print("\n3. Generating metadata...")
    metadata = ai_engine.generate_video_metadata(title)
    print(f"   Generated {len(metadata.get('tags', []))} tags")
    
    # Step 4: Create thumbnail
    print("\n4. Creating thumbnail...")
    thumbnail_text = ai_engine.generate_thumbnail_text(title)
    thumbnail_path = thumbnail_generator.create_thumbnail(
        text=thumbnail_text,
        style='modern'
    )
    print(f"   Thumbnail saved: {thumbnail_path}")
    
    print("\n✓ Complete content package created!")
    return {
        'title': title,
        'script': script_data,
        'metadata': metadata,
        'thumbnail': thumbnail_path
    }

def example_6_channel_analytics():
    """Example 6: Get channel analytics"""
    print("\n" + "=" * 60)
    print("Example 6: Channel Analytics")
    print("=" * 60)
    
    analytics = youtube_manager.get_channel_analytics()
    
    if analytics:
        print(f"\nChannel: {analytics.get('title', 'N/A')}")
        print(f"Subscribers: {analytics.get('subscribers', 0):,}")
        print(f"Total Views: {analytics.get('total_views', 0):,}")
        print(f"Total Videos: {analytics.get('total_videos', 0)}")
    else:
        print("\nNote: YouTube authentication required for analytics")
        print("Run: python main.py config --validate")

def example_7_batch_content():
    """Example 7: Batch content generation"""
    print("\n" + "=" * 60)
    print("Example 7: Batch Content Generation")
    print("=" * 60)
    
    # Generate multiple ideas
    print("\nGenerating 10 video ideas...")
    ideas = ai_engine.generate_video_ideas(count=10)
    
    # Create content for top 3 ideas
    print(f"\nCreating content packages for top 3 ideas...")
    
    packages = []
    for i, idea in enumerate(ideas[:3], 1):
        print(f"\n--- Package {i} ---")
        title = idea.get('title', 'Untitled')
        print(f"Title: {title}")
        
        # Generate script
        script = ai_engine.generate_script(title)
        
        # Generate metadata
        metadata = ai_engine.generate_video_metadata(title)
        
        # Create thumbnail
        thumbnail_text = ai_engine.generate_thumbnail_text(title)
        thumbnail = thumbnail_generator.create_thumbnail(
            text=thumbnail_text,
            style='modern'
        )
        
        packages.append({
            'title': title,
            'script': script,
            'metadata': metadata,
            'thumbnail': thumbnail
        })
        
        print(f"✓ Package {i} completed")
    
    print(f"\n✓ Created {len(packages)} content packages!")
    return packages

def main():
    """Run all examples"""
    print("\n" + "=" * 60)
    print("YouTube Automation AI Agent - Usage Examples")
    print("=" * 60)
    
    try:
        # Run examples
        example_1_generate_ideas()
        example_2_generate_script()
        example_3_generate_metadata()
        example_4_create_thumbnail()
        example_5_complete_workflow()
        example_6_channel_analytics()
        example_7_batch_content()
        
        print("\n" + "=" * 60)
        print("All examples completed successfully!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nError running examples: {e}")
        print("\nMake sure you have:")
        print("1. Installed all dependencies (pip install -r requirements.txt)")
        print("2. Set up your .env file with API keys")
        print("3. Configured config.yaml")

if __name__ == '__main__':
    main()
