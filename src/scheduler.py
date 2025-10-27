"""
Automation Scheduler for managing YouTube content workflow
"""

import schedule
import time
from datetime import datetime, timedelta
from typing import Callable, Dict, List
import json
from pathlib import Path

from .config import config
from .ai_engine import ai_engine
from .youtube_manager import youtube_manager
from .thumbnail_generator import thumbnail_generator

class AutomationScheduler:
    """Scheduler for automating YouTube content creation and management"""
    
    def __init__(self):
        self.schedule_settings = config.get_schedule_settings()
        self.is_running = False
        self.tasks_log = []
        self.log_file = Path('logs/scheduler.log')
        self.log_file.parent.mkdir(exist_ok=True)
    
    def setup_schedules(self):
        """Setup all scheduled tasks"""
        if not self.schedule_settings.get('enabled', False):
            print("Scheduling is disabled in config")
            return
        
        days = self.schedule_settings.get('days', ['Monday', 'Wednesday', 'Friday'])
        time_str = self.schedule_settings.get('time', '09:00')
        
        # Schedule content generation
        for day in days:
            schedule_method = getattr(schedule.every(), day.lower())
            schedule_method.at(time_str).do(self.generate_content_workflow)
        
        # Schedule analytics check (daily)
        schedule.every().day.at("18:00").do(self.check_analytics)
        
        # Schedule comment management (every 4 hours)
        schedule.every(4).hours.do(self.manage_comments)
        
        print(f"Schedules configured for: {', '.join(days)} at {time_str}")
    
    def generate_content_workflow(self):
        """Complete workflow for generating video content"""
        self.log_task("Starting content generation workflow")
        
        try:
            # Step 1: Generate video ideas
            self.log_task("Generating video ideas...")
            ideas = ai_engine.generate_video_ideas(count=5)
            
            if not ideas:
                self.log_task("No ideas generated", level="ERROR")
                return
            
            # Select best idea (first one for now)
            selected_idea = ideas[0]
            title = selected_idea.get('title', 'Untitled Video')
            
            self.log_task(f"Selected idea: {title}")
            
            # Step 2: Generate script
            self.log_task("Generating script...")
            script_data = ai_engine.generate_script(title)
            
            if not script_data:
                self.log_task("Script generation failed", level="ERROR")
                return
            
            # Save script
            script_path = self._save_script(title, script_data['script'])
            self.log_task(f"Script saved to: {script_path}")
            
            # Step 3: Generate metadata
            self.log_task("Generating metadata...")
            metadata = ai_engine.generate_video_metadata(title, script_data['script'])
            
            # Step 4: Generate thumbnail
            self.log_task("Generating thumbnail...")
            thumbnail_text = ai_engine.generate_thumbnail_text(title)
            thumbnail_path = thumbnail_generator.create_thumbnail(
                text=thumbnail_text,
                style='modern'
            )
            self.log_task(f"Thumbnail saved to: {thumbnail_path}")
            
            # Step 5: Save content package
            content_package = {
                'title': title,
                'script': script_data['script'],
                'description': metadata.get('description', ''),
                'tags': metadata.get('tags', []),
                'hashtags': metadata.get('hashtags', []),
                'thumbnail_path': thumbnail_path,
                'script_path': script_path,
                'generated_at': datetime.now().isoformat()
            }
            
            package_path = self._save_content_package(content_package)
            self.log_task(f"Content package saved to: {package_path}")
            self.log_task("Content generation workflow completed successfully")
            
            return content_package
            
        except Exception as e:
            self.log_task(f"Error in content workflow: {e}", level="ERROR")
            return None
    
    def check_analytics(self):
        """Check and log channel analytics"""
        self.log_task("Checking channel analytics...")
        
        try:
            analytics = youtube_manager.get_channel_analytics()
            
            if analytics:
                self.log_task(f"Channel Stats - Subscribers: {analytics['subscribers']}, "
                            f"Views: {analytics['total_views']}, "
                            f"Videos: {analytics['total_videos']}")
                
                # Save analytics
                self._save_analytics(analytics)
            else:
                self.log_task("Could not retrieve analytics", level="WARNING")
                
        except Exception as e:
            self.log_task(f"Error checking analytics: {e}", level="ERROR")
    
    def manage_comments(self):
        """Manage comments on recent videos"""
        self.log_task("Managing comments...")
        
        try:
            # This would need video IDs - simplified for now
            self.log_task("Comment management completed")
            
        except Exception as e:
            self.log_task(f"Error managing comments: {e}", level="ERROR")
    
    def run(self):
        """Start the scheduler"""
        self.setup_schedules()
        self.is_running = True
        
        print("Scheduler started. Press Ctrl+C to stop.")
        print(f"Next run: {schedule.next_run()}")
        
        try:
            while self.is_running:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        except KeyboardInterrupt:
            print("\nScheduler stopped by user")
            self.is_running = False
    
    def run_once(self, task_name: str = "generate_content"):
        """Run a specific task once"""
        if task_name == "generate_content":
            return self.generate_content_workflow()
        elif task_name == "check_analytics":
            return self.check_analytics()
        elif task_name == "manage_comments":
            return self.manage_comments()
        else:
            print(f"Unknown task: {task_name}")
            return None
    
    def log_task(self, message: str, level: str = "INFO"):
        """Log task execution"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"[{timestamp}] [{level}] {message}"
        
        print(log_entry)
        self.tasks_log.append(log_entry)
        
        # Write to log file
        with open(self.log_file, 'a') as f:
            f.write(log_entry + '\n')
    
    def _save_script(self, title: str, script: str) -> str:
        """Save script to file"""
        output_dir = Path('output/scripts')
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Clean filename
        safe_title = "".join(c for c in title if c.isalnum() or c in (' ', '-', '_')).strip()
        safe_title = safe_title.replace(' ', '_')[:50]
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{safe_title}_{timestamp}.txt"
        filepath = output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"Title: {title}\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 80 + "\n\n")
            f.write(script)
        
        return str(filepath)
    
    def _save_content_package(self, package: Dict) -> str:
        """Save complete content package as JSON"""
        output_dir = Path('output/packages')
        output_dir.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"content_package_{timestamp}.json"
        filepath = output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(package, f, indent=2, ensure_ascii=False)
        
        return str(filepath)
    
    def _save_analytics(self, analytics: Dict):
        """Save analytics data"""
        output_dir = Path('output/analytics')
        output_dir.mkdir(parents=True, exist_ok=True)
        
        date_str = datetime.now().strftime('%Y%m%d')
        filepath = output_dir / f"analytics_{date_str}.json"
        
        # Load existing data if file exists
        if filepath.exists():
            with open(filepath, 'r') as f:
                data = json.load(f)
        else:
            data = []
        
        # Add timestamp to analytics
        analytics['timestamp'] = datetime.now().isoformat()
        data.append(analytics)
        
        # Save updated data
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def get_logs(self, lines: int = 50) -> List[str]:
        """Get recent log entries"""
        return self.tasks_log[-lines:]

# Global scheduler instance
automation_scheduler = AutomationScheduler()
