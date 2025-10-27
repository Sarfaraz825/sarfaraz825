"""
AI Engine for content generation using OpenAI GPT
"""

import os
from openai import OpenAI
from typing import List, Dict, Optional
from .config import config

class AIEngine:
    """AI Engine for generating video content, scripts, and ideas"""
    
    def __init__(self):
        self.client = OpenAI(api_key=config.openai_api_key)
        self.model = config.ai_model
        self.temperature = config.ai_temperature
        self.max_tokens = config.max_tokens
        
    def generate_video_ideas(self, count: int = 10, niche: str = None) -> List[Dict]:
        """
        Generate video ideas based on niche and trends
        
        Args:
            count: Number of ideas to generate
            niche: Channel niche/topic
            
        Returns:
            List of video ideas with titles and descriptions
        """
        content_settings = config.get_content_settings()
        niche = niche or content_settings.get('niche', 'general')
        target_audience = content_settings.get('target_audience', 'general audience')
        
        prompt = f"""Generate {count} engaging YouTube video ideas for a {niche} channel.
Target audience: {target_audience}

For each idea, provide:
1. A catchy, SEO-friendly title (under 60 characters)
2. A brief description (2-3 sentences)
3. Key talking points (3-5 bullet points)
4. Estimated video length

Format each idea as:
TITLE: [title]
DESCRIPTION: [description]
TALKING POINTS:
- [point 1]
- [point 2]
- [point 3]
LENGTH: [length]
---"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a YouTube content strategist expert at creating viral video ideas."},
                    {"role": "user", "content": prompt}
                ],
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            
            content = response.choices[0].message.content
            ideas = self._parse_video_ideas(content)
            return ideas
            
        except Exception as e:
            print(f"Error generating video ideas: {e}")
            return []
    
    def generate_script(self, title: str, talking_points: List[str] = None) -> Dict:
        """
        Generate a complete video script
        
        Args:
            title: Video title
            talking_points: Key points to cover
            
        Returns:
            Dictionary containing script sections
        """
        script_settings = config.get_script_settings()
        content_settings = config.get_content_settings()
        
        tone = content_settings.get('tone', 'informative and engaging')
        video_length = content_settings.get('video_length', '10-15 minutes')
        
        talking_points_str = "\n".join([f"- {point}" for point in (talking_points or [])])
        
        prompt = f"""Create a detailed YouTube video script for: "{title}"

Video length: {video_length}
Tone: {tone}
Talking points:
{talking_points_str}

Include these sections:
1. HOOK (first 10 seconds - grab attention)
2. INTRODUCTION (introduce topic and what viewers will learn)
3. MAIN CONTENT (detailed explanation with examples)
4. CONCLUSION (summarize key takeaways)
5. CALL TO ACTION (encourage likes, comments, subscribe)

Format the script with timestamps and clear section markers.
Make it engaging, conversational, and optimized for viewer retention."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert YouTube scriptwriter who creates engaging, high-retention video scripts."},
                    {"role": "user", "content": prompt}
                ],
                temperature=self.temperature,
                max_tokens=3000
            )
            
            script_content = response.choices[0].message.content
            return {
                "title": title,
                "script": script_content,
                "word_count": len(script_content.split()),
                "estimated_duration": self._estimate_duration(script_content)
            }
            
        except Exception as e:
            print(f"Error generating script: {e}")
            return {}
    
    def generate_video_metadata(self, title: str, script: str = None) -> Dict:
        """
        Generate optimized metadata (description, tags, hashtags)
        
        Args:
            title: Video title
            script: Video script content
            
        Returns:
            Dictionary with description, tags, and hashtags
        """
        seo_settings = config.get_seo_settings()
        
        prompt = f"""Create SEO-optimized YouTube metadata for this video:
Title: {title}

Generate:
1. A compelling description (300-400 words) that includes:
   - What the video is about
   - Key takeaways
   - Timestamps (if applicable)
   - Call to action
   - Links section placeholder

2. 15 relevant tags (mix of broad and specific)

3. 3-5 trending hashtags

Format:
DESCRIPTION:
[description]

TAGS:
[tag1], [tag2], [tag3]...

HASHTAGS:
#hashtag1 #hashtag2 #hashtag3"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a YouTube SEO expert who creates optimized metadata for maximum reach."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1500
            )
            
            content = response.choices[0].message.content
            metadata = self._parse_metadata(content)
            return metadata
            
        except Exception as e:
            print(f"Error generating metadata: {e}")
            return {}
    
    def generate_thumbnail_text(self, title: str) -> str:
        """
        Generate catchy text for thumbnail
        
        Args:
            title: Video title
            
        Returns:
            Short, impactful text for thumbnail
        """
        prompt = f"""Create a short, catchy text for a YouTube thumbnail based on this title:
"{title}"

Requirements:
- Maximum 3-5 words
- High impact and attention-grabbing
- Easy to read at small sizes
- Creates curiosity

Return only the thumbnail text, nothing else."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a thumbnail design expert who creates viral thumbnail text."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=50
            )
            
            return response.choices[0].message.content.strip().strip('"')
            
        except Exception as e:
            print(f"Error generating thumbnail text: {e}")
            return title[:30]
    
    def _parse_video_ideas(self, content: str) -> List[Dict]:
        """Parse AI response into structured video ideas"""
        ideas = []
        sections = content.split('---')
        
        for section in sections:
            if not section.strip():
                continue
                
            idea = {}
            lines = section.strip().split('\n')
            
            for line in lines:
                if line.startswith('TITLE:'):
                    idea['title'] = line.replace('TITLE:', '').strip()
                elif line.startswith('DESCRIPTION:'):
                    idea['description'] = line.replace('DESCRIPTION:', '').strip()
                elif line.startswith('LENGTH:'):
                    idea['length'] = line.replace('LENGTH:', '').strip()
            
            if idea:
                ideas.append(idea)
        
        return ideas
    
    def _parse_metadata(self, content: str) -> Dict:
        """Parse metadata from AI response"""
        metadata = {
            'description': '',
            'tags': [],
            'hashtags': []
        }
        
        sections = content.split('\n\n')
        current_section = None
        
        for section in sections:
            if 'DESCRIPTION:' in section:
                current_section = 'description'
                metadata['description'] = section.replace('DESCRIPTION:', '').strip()
            elif 'TAGS:' in section:
                tags_text = section.replace('TAGS:', '').strip()
                metadata['tags'] = [tag.strip() for tag in tags_text.split(',')]
            elif 'HASHTAGS:' in section:
                hashtags_text = section.replace('HASHTAGS:', '').strip()
                metadata['hashtags'] = hashtags_text.split()
        
        return metadata
    
    def _estimate_duration(self, script: str) -> str:
        """Estimate video duration based on script word count"""
        word_count = len(script.split())
        # Average speaking rate: 150 words per minute
        minutes = word_count / 150
        return f"{int(minutes)} minutes"

# Global AI engine instance
ai_engine = AIEngine()
