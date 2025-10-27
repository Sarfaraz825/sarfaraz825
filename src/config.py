"""
Configuration management for YouTube Automation AI Agent
"""

import os
import yaml
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for managing all settings"""
    
    def __init__(self, config_path="config.yaml"):
        self.config_path = config_path
        self.config_data = self._load_yaml_config()
        
    def _load_yaml_config(self):
        """Load configuration from YAML file"""
        try:
            config_file = Path(self.config_path)
            if config_file.exists():
                with open(config_file, 'r') as f:
                    return yaml.safe_load(f)
            return {}
        except Exception as e:
            print(f"Error loading config: {e}")
            return {}
    
    # YouTube API Configuration
    @property
    def youtube_api_key(self):
        return os.getenv('YOUTUBE_API_KEY')
    
    @property
    def youtube_client_id(self):
        return os.getenv('YOUTUBE_CLIENT_ID')
    
    @property
    def youtube_client_secret(self):
        return os.getenv('YOUTUBE_CLIENT_SECRET')
    
    @property
    def channel_id(self):
        return os.getenv('CHANNEL_ID')
    
    @property
    def channel_name(self):
        return os.getenv('CHANNEL_NAME')
    
    # OpenAI Configuration
    @property
    def openai_api_key(self):
        return os.getenv('OPENAI_API_KEY')
    
    @property
    def anthropic_api_key(self):
        return os.getenv('ANTHROPIC_API_KEY')
    
    @property
    def ai_model(self):
        return os.getenv('AI_MODEL', 'gpt-4-turbo-preview')
    
    @property
    def ai_temperature(self):
        return float(os.getenv('AI_TEMPERATURE', '0.7'))
    
    @property
    def max_tokens(self):
        return int(os.getenv('MAX_TOKENS', '2000'))
    
    # Content Generation Settings
    def get_content_settings(self):
        return self.config_data.get('content_generation', {})
    
    def get_video_ideas_settings(self):
        return self.config_data.get('video_ideas', {})
    
    def get_script_settings(self):
        return self.config_data.get('script_generation', {})
    
    def get_thumbnail_settings(self):
        return self.config_data.get('thumbnail', {})
    
    def get_seo_settings(self):
        return self.config_data.get('seo', {})
    
    def get_upload_settings(self):
        return self.config_data.get('upload', {})
    
    def get_schedule_settings(self):
        return self.config_data.get('schedule', {})
    
    def get_analytics_settings(self):
        return self.config_data.get('analytics', {})
    
    def get_comments_settings(self):
        return self.config_data.get('comments', {})
    
    def validate(self):
        """Validate that all required configuration is present"""
        required_env_vars = [
            'YOUTUBE_API_KEY',
            'OPENAI_API_KEY',
            'CHANNEL_ID'
        ]
        
        missing = []
        for var in required_env_vars:
            if not os.getenv(var):
                missing.append(var)
        
        if missing:
            raise ValueError(f"Missing required environment variables: {', '.join(missing)}")
        
        return True

# Global config instance
config = Config()
