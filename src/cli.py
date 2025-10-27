"""
Command Line Interface for YouTube Automation AI Agent
"""

import sys
import argparse
from pathlib import Path
from colorama import init, Fore, Style

from .config import config
from .ai_engine import ai_engine
from .youtube_manager import youtube_manager
from .thumbnail_generator import thumbnail_generator
from .scheduler import automation_scheduler

# Initialize colorama
init(autoreset=True)

class CLI:
    """Command Line Interface handler"""
    
    def __init__(self):
        self.parser = self._create_parser()
    
    def _create_parser(self):
        """Create argument parser"""
        parser = argparse.ArgumentParser(
            description='YouTube Automation AI Agent - Automate your YouTube channel',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  # Generate video ideas
  python -m src.cli ideas --count 10
  
  # Generate a script
  python -m src.cli script --title "How to Build an AI Agent"
  
  # Generate thumbnail
  python -m src.cli thumbnail --text "AI AGENT" --style modern
  
  # Run full content workflow
  python -m src.cli workflow
  
  # Start scheduler
  python -m src.cli schedule --start
  
  # Check analytics
  python -m src.cli analytics
            """
        )
        
        subparsers = parser.add_subparsers(dest='command', help='Available commands')
        
        # Ideas command
        ideas_parser = subparsers.add_parser('ideas', help='Generate video ideas')
        ideas_parser.add_argument('--count', type=int, default=10, help='Number of ideas to generate')
        ideas_parser.add_argument('--niche', type=str, help='Channel niche')
        
        # Script command
        script_parser = subparsers.add_parser('script', help='Generate video script')
        script_parser.add_argument('--title', type=str, required=True, help='Video title')
        script_parser.add_argument('--output', type=str, help='Output file path')
        
        # Metadata command
        metadata_parser = subparsers.add_parser('metadata', help='Generate video metadata')
        metadata_parser.add_argument('--title', type=str, required=True, help='Video title')
        
        # Thumbnail command
        thumbnail_parser = subparsers.add_parser('thumbnail', help='Generate thumbnail')
        thumbnail_parser.add_argument('--text', type=str, required=True, help='Thumbnail text')
        thumbnail_parser.add_argument('--style', type=str, choices=['modern', 'minimalist', 'bold', 'professional'], 
                                     default='modern', help='Thumbnail style')
        thumbnail_parser.add_argument('--output', type=str, help='Output file path')
        
        # Workflow command
        workflow_parser = subparsers.add_parser('workflow', help='Run complete content generation workflow')
        
        # Upload command
        upload_parser = subparsers.add_parser('upload', help='Upload video to YouTube')
        upload_parser.add_argument('--video', type=str, required=True, help='Path to video file')
        upload_parser.add_argument('--title', type=str, required=True, help='Video title')
        upload_parser.add_argument('--description', type=str, help='Video description')
        upload_parser.add_argument('--thumbnail', type=str, help='Path to thumbnail')
        upload_parser.add_argument('--privacy', type=str, choices=['public', 'private', 'unlisted'],
                                  default='private', help='Privacy status')
        
        # Analytics command
        analytics_parser = subparsers.add_parser('analytics', help='Check channel analytics')
        analytics_parser.add_argument('--video-id', type=str, help='Specific video ID')
        
        # Schedule command
        schedule_parser = subparsers.add_parser('schedule', help='Manage scheduler')
        schedule_parser.add_argument('--start', action='store_true', help='Start scheduler')
        schedule_parser.add_argument('--run-once', type=str, help='Run specific task once')
        
        # Config command
        config_parser = subparsers.add_parser('config', help='Manage configuration')
        config_parser.add_argument('--validate', action='store_true', help='Validate configuration')
        config_parser.add_argument('--show', action='store_true', help='Show current configuration')
        
        return parser
    
    def run(self, args=None):
        """Run CLI with provided arguments"""
        args = self.parser.parse_args(args)
        
        if not args.command:
            self.parser.print_help()
            return
        
        # Route to appropriate handler
        handler = getattr(self, f'handle_{args.command}', None)
        if handler:
            try:
                handler(args)
            except Exception as e:
                self.print_error(f"Error: {e}")
                sys.exit(1)
        else:
            self.print_error(f"Unknown command: {args.command}")
            sys.exit(1)
    
    def handle_ideas(self, args):
        """Handle ideas command"""
        self.print_header("Generating Video Ideas")
        
        ideas = ai_engine.generate_video_ideas(count=args.count, niche=args.niche)
        
        if not ideas:
            self.print_error("Failed to generate ideas")
            return
        
        for i, idea in enumerate(ideas, 1):
            print(f"\n{Fore.CYAN}Idea #{i}{Style.RESET_ALL}")
            print(f"{Fore.GREEN}Title:{Style.RESET_ALL} {idea.get('title', 'N/A')}")
            print(f"{Fore.GREEN}Description:{Style.RESET_ALL} {idea.get('description', 'N/A')}")
            print(f"{Fore.GREEN}Length:{Style.RESET_ALL} {idea.get('length', 'N/A')}")
        
        self.print_success(f"\nGenerated {len(ideas)} video ideas!")
    
    def handle_script(self, args):
        """Handle script command"""
        self.print_header(f"Generating Script for: {args.title}")
        
        script_data = ai_engine.generate_script(args.title)
        
        if not script_data:
            self.print_error("Failed to generate script")
            return
        
        script = script_data['script']
        
        # Save to file
        if args.output:
            output_path = Path(args.output)
        else:
            output_dir = Path('output/scripts')
            output_dir.mkdir(parents=True, exist_ok=True)
            safe_title = "".join(c for c in args.title if c.isalnum() or c in (' ', '-', '_')).strip()
            output_path = output_dir / f"{safe_title.replace(' ', '_')}.txt"
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(script)
        
        print(f"\n{script}\n")
        print(f"{Fore.GREEN}Word Count:{Style.RESET_ALL} {script_data['word_count']}")
        print(f"{Fore.GREEN}Estimated Duration:{Style.RESET_ALL} {script_data['estimated_duration']}")
        self.print_success(f"\nScript saved to: {output_path}")
    
    def handle_metadata(self, args):
        """Handle metadata command"""
        self.print_header(f"Generating Metadata for: {args.title}")
        
        metadata = ai_engine.generate_video_metadata(args.title)
        
        if not metadata:
            self.print_error("Failed to generate metadata")
            return
        
        print(f"\n{Fore.CYAN}Description:{Style.RESET_ALL}")
        print(metadata.get('description', 'N/A'))
        
        print(f"\n{Fore.CYAN}Tags:{Style.RESET_ALL}")
        print(", ".join(metadata.get('tags', [])))
        
        print(f"\n{Fore.CYAN}Hashtags:{Style.RESET_ALL}")
        print(" ".join(metadata.get('hashtags', [])))
    
    def handle_thumbnail(self, args):
        """Handle thumbnail command"""
        self.print_header(f"Generating Thumbnail: {args.text}")
        
        output_path = thumbnail_generator.create_thumbnail(
            text=args.text,
            style=args.style,
            output_path=args.output
        )
        
        self.print_success(f"Thumbnail saved to: {output_path}")
    
    def handle_workflow(self, args):
        """Handle workflow command"""
        self.print_header("Running Complete Content Generation Workflow")
        
        result = automation_scheduler.run_once('generate_content')
        
        if result:
            self.print_success("\nWorkflow completed successfully!")
            print(f"\n{Fore.CYAN}Generated Content:{Style.RESET_ALL}")
            print(f"Title: {result['title']}")
            print(f"Script: {result['script_path']}")
            print(f"Thumbnail: {result['thumbnail_path']}")
        else:
            self.print_error("Workflow failed")
    
    def handle_upload(self, args):
        """Handle upload command"""
        self.print_header(f"Uploading Video: {args.title}")
        
        video_id = youtube_manager.upload_video(
            video_path=args.video,
            title=args.title,
            description=args.description or "",
            privacy_status=args.privacy,
            thumbnail_path=args.thumbnail
        )
        
        if video_id:
            self.print_success(f"Video uploaded successfully! Video ID: {video_id}")
        else:
            self.print_error("Upload failed")
    
    def handle_analytics(self, args):
        """Handle analytics command"""
        self.print_header("Channel Analytics")
        
        if args.video_id:
            analytics = youtube_manager.get_video_analytics(args.video_id)
            if analytics:
                print(f"\n{Fore.CYAN}Video: {analytics['title']}{Style.RESET_ALL}")
                print(f"Views: {analytics['views']:,}")
                print(f"Likes: {analytics['likes']:,}")
                print(f"Comments: {analytics['comments']:,}")
        else:
            analytics = youtube_manager.get_channel_analytics()
            if analytics:
                print(f"\n{Fore.CYAN}Channel: {analytics['title']}{Style.RESET_ALL}")
                print(f"Subscribers: {analytics['subscribers']:,}")
                print(f"Total Views: {analytics['total_views']:,}")
                print(f"Total Videos: {analytics['total_videos']:,}")
    
    def handle_schedule(self, args):
        """Handle schedule command"""
        if args.start:
            self.print_header("Starting Scheduler")
            automation_scheduler.run()
        elif args.run_once:
            self.print_header(f"Running Task: {args.run_once}")
            automation_scheduler.run_once(args.run_once)
        else:
            self.print_error("Please specify --start or --run-once")
    
    def handle_config(self, args):
        """Handle config command"""
        if args.validate:
            self.print_header("Validating Configuration")
            try:
                config.validate()
                self.print_success("Configuration is valid!")
            except ValueError as e:
                self.print_error(f"Configuration error: {e}")
        
        elif args.show:
            self.print_header("Current Configuration")
            print(f"\n{Fore.CYAN}Content Settings:{Style.RESET_ALL}")
            for key, value in config.get_content_settings().items():
                print(f"  {key}: {value}")
    
    def print_header(self, text):
        """Print formatted header"""
        print(f"\n{Fore.YELLOW}{'=' * 60}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{text.center(60)}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{'=' * 60}{Style.RESET_ALL}\n")
    
    def print_success(self, text):
        """Print success message"""
        print(f"{Fore.GREEN}✓ {text}{Style.RESET_ALL}")
    
    def print_error(self, text):
        """Print error message"""
        print(f"{Fore.RED}✗ {text}{Style.RESET_ALL}")

def main():
    """Main entry point"""
    cli = CLI()
    cli.run()

if __name__ == '__main__':
    main()
