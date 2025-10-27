"""
Custom Workflow Examples - Advanced Usage
"""

import sys
from pathlib import Path
import json
from datetime import datetime

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.ai_engine import ai_engine
from src.youtube_manager import youtube_manager
from src.thumbnail_generator import thumbnail_generator

class CustomWorkflow:
    """Custom workflow for specific use cases"""
    
    def __init__(self):
        self.output_dir = Path('output/custom')
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def tutorial_series_workflow(self, series_name: str, episode_count: int):
        """
        Create a complete tutorial series
        
        Args:
            series_name: Name of the tutorial series
            episode_count: Number of episodes to generate
        """
        print(f"\n{'='*60}")
        print(f"Creating Tutorial Series: {series_name}")
        print(f"Episodes: {episode_count}")
        print(f"{'='*60}\n")
        
        series_data = {
            'series_name': series_name,
            'episodes': [],
            'created_at': datetime.now().isoformat()
        }
        
        for i in range(1, episode_count + 1):
            print(f"\n--- Episode {i}/{episode_count} ---")
            
            # Generate episode-specific content
            episode_title = f"{series_name} - Part {i}"
            
            # Generate script
            print(f"Generating script for: {episode_title}")
            script = ai_engine.generate_script(episode_title)
            
            # Generate metadata
            print("Generating metadata...")
            metadata = ai_engine.generate_video_metadata(episode_title)
            
            # Create thumbnail
            print("Creating thumbnail...")
            thumbnail_text = f"PART {i}"
            thumbnail = thumbnail_generator.create_thumbnail(
                text=thumbnail_text,
                style='professional'
            )
            
            episode_data = {
                'episode_number': i,
                'title': episode_title,
                'script': script,
                'metadata': metadata,
                'thumbnail': thumbnail
            }
            
            series_data['episodes'].append(episode_data)
            print(f"✓ Episode {i} completed")
        
        # Save series data
        series_file = self.output_dir / f"{series_name.replace(' ', '_')}_series.json"
        with open(series_file, 'w', encoding='utf-8') as f:
            json.dump(series_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Tutorial series saved to: {series_file}")
        return series_data
    
    def trending_topics_workflow(self, niche: str, count: int = 5):
        """
        Generate content based on trending topics
        
        Args:
            niche: Content niche
            count: Number of trending topics to cover
        """
        print(f"\n{'='*60}")
        print(f"Trending Topics Workflow: {niche}")
        print(f"{'='*60}\n")
        
        # Generate ideas focused on trends
        print(f"Generating {count} trending topic ideas...")
        ideas = ai_engine.generate_video_ideas(count=count, niche=niche)
        
        trending_content = []
        
        for i, idea in enumerate(ideas, 1):
            print(f"\n--- Topic {i}/{count} ---")
            title = idea.get('title', 'Untitled')
            print(f"Title: {title}")
            
            # Generate optimized content
            script = ai_engine.generate_script(title)
            metadata = ai_engine.generate_video_metadata(title)
            
            # Create bold, attention-grabbing thumbnail
            thumbnail_text = ai_engine.generate_thumbnail_text(title)
            thumbnail = thumbnail_generator.create_thumbnail(
                text=thumbnail_text,
                style='bold'
            )
            
            trending_content.append({
                'rank': i,
                'title': title,
                'script': script,
                'metadata': metadata,
                'thumbnail': thumbnail
            })
            
            print(f"✓ Topic {i} completed")
        
        # Save trending content
        trending_file = self.output_dir / f"trending_{niche}_{datetime.now().strftime('%Y%m%d')}.json"
        with open(trending_file, 'w', encoding='utf-8') as f:
            json.dump(trending_content, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Trending content saved to: {trending_file}")
        return trending_content
    
    def ab_testing_workflow(self, title: str, variations: int = 3):
        """
        Create multiple variations for A/B testing
        
        Args:
            title: Base video title
            variations: Number of variations to create
        """
        print(f"\n{'='*60}")
        print(f"A/B Testing Workflow")
        print(f"Base Title: {title}")
        print(f"Variations: {variations}")
        print(f"{'='*60}\n")
        
        ab_test_data = {
            'base_title': title,
            'variations': [],
            'created_at': datetime.now().isoformat()
        }
        
        styles = ['modern', 'minimalist', 'bold', 'professional']
        
        for i in range(variations):
            print(f"\n--- Variation {i+1}/{variations} ---")
            
            # Generate slightly different metadata
            metadata = ai_engine.generate_video_metadata(title)
            
            # Create thumbnail with different style
            style = styles[i % len(styles)]
            thumbnail_text = ai_engine.generate_thumbnail_text(title)
            thumbnail = thumbnail_generator.create_thumbnail(
                text=thumbnail_text,
                style=style
            )
            
            variation_data = {
                'variation_id': i + 1,
                'style': style,
                'metadata': metadata,
                'thumbnail': thumbnail
            }
            
            ab_test_data['variations'].append(variation_data)
            print(f"✓ Variation {i+1} completed ({style} style)")
        
        # Save A/B test data
        ab_file = self.output_dir / f"ab_test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(ab_file, 'w', encoding='utf-8') as f:
            json.dump(ab_test_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ A/B test variations saved to: {ab_file}")
        return ab_test_data
    
    def content_calendar_workflow(self, weeks: int = 4):
        """
        Generate a content calendar
        
        Args:
            weeks: Number of weeks to plan
        """
        print(f"\n{'='*60}")
        print(f"Content Calendar Workflow")
        print(f"Planning: {weeks} weeks")
        print(f"{'='*60}\n")
        
        videos_per_week = 3
        total_videos = weeks * videos_per_week
        
        print(f"Generating {total_videos} video ideas...")
        ideas = ai_engine.generate_video_ideas(count=total_videos)
        
        calendar = {
            'weeks': weeks,
            'videos_per_week': videos_per_week,
            'schedule': [],
            'created_at': datetime.now().isoformat()
        }
        
        for week in range(1, weeks + 1):
            print(f"\n--- Week {week} ---")
            week_data = {
                'week_number': week,
                'videos': []
            }
            
            start_idx = (week - 1) * videos_per_week
            end_idx = start_idx + videos_per_week
            week_ideas = ideas[start_idx:end_idx]
            
            for day, idea in enumerate(week_ideas, 1):
                title = idea.get('title', 'Untitled')
                print(f"  Day {day}: {title}")
                
                week_data['videos'].append({
                    'day': day,
                    'title': title,
                    'description': idea.get('description', ''),
                    'length': idea.get('length', '')
                })
            
            calendar['schedule'].append(week_data)
        
        # Save calendar
        calendar_file = self.output_dir / f"content_calendar_{weeks}weeks.json"
        with open(calendar_file, 'w', encoding='utf-8') as f:
            json.dump(calendar, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Content calendar saved to: {calendar_file}")
        return calendar
    
    def repurpose_content_workflow(self, original_title: str):
        """
        Repurpose content for different formats
        
        Args:
            original_title: Original video title
        """
        print(f"\n{'='*60}")
        print(f"Content Repurposing Workflow")
        print(f"Original: {original_title}")
        print(f"{'='*60}\n")
        
        formats = [
            {'type': 'short', 'length': '60 seconds', 'style': 'bold'},
            {'type': 'tutorial', 'length': '15 minutes', 'style': 'professional'},
            {'type': 'quick_tip', 'length': '3 minutes', 'style': 'modern'}
        ]
        
        repurposed_content = {
            'original_title': original_title,
            'formats': [],
            'created_at': datetime.now().isoformat()
        }
        
        for fmt in formats:
            print(f"\n--- {fmt['type'].upper()} Format ---")
            
            # Adapt title for format
            adapted_title = f"{original_title} ({fmt['type'].replace('_', ' ').title()})"
            
            # Generate adapted script
            print(f"Generating {fmt['type']} script...")
            script = ai_engine.generate_script(adapted_title)
            
            # Generate metadata
            metadata = ai_engine.generate_video_metadata(adapted_title)
            
            # Create format-specific thumbnail
            thumbnail_text = ai_engine.generate_thumbnail_text(adapted_title)
            thumbnail = thumbnail_generator.create_thumbnail(
                text=thumbnail_text,
                style=fmt['style']
            )
            
            repurposed_content['formats'].append({
                'type': fmt['type'],
                'title': adapted_title,
                'length': fmt['length'],
                'script': script,
                'metadata': metadata,
                'thumbnail': thumbnail
            })
            
            print(f"✓ {fmt['type']} format completed")
        
        # Save repurposed content
        repurpose_file = self.output_dir / f"repurposed_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(repurpose_file, 'w', encoding='utf-8') as f:
            json.dump(repurposed_content, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Repurposed content saved to: {repurpose_file}")
        return repurposed_content

def main():
    """Run custom workflow examples"""
    workflow = CustomWorkflow()
    
    print("\n" + "="*60)
    print("Custom Workflow Examples")
    print("="*60)
    
    # Example 1: Tutorial Series
    workflow.tutorial_series_workflow(
        series_name="Python for Beginners",
        episode_count=3
    )
    
    # Example 2: Trending Topics
    workflow.trending_topics_workflow(
        niche="artificial intelligence",
        count=3
    )
    
    # Example 3: A/B Testing
    workflow.ab_testing_workflow(
        title="10 Python Tips Every Developer Should Know",
        variations=3
    )
    
    # Example 4: Content Calendar
    workflow.content_calendar_workflow(weeks=2)
    
    # Example 5: Content Repurposing
    workflow.repurpose_content_workflow(
        original_title="Complete Guide to Machine Learning"
    )
    
    print("\n" + "="*60)
    print("All custom workflows completed!")
    print("="*60)

if __name__ == '__main__':
    main()
