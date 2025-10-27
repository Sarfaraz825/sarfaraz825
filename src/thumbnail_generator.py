"""
Thumbnail Generator for creating eye-catching YouTube thumbnails
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from pathlib import Path
from typing import Tuple, Optional
import random

from .config import config

class ThumbnailGenerator:
    """Generate custom thumbnails for YouTube videos"""
    
    def __init__(self):
        self.settings = config.get_thumbnail_settings()
        self.width = int(os.getenv('THUMBNAIL_WIDTH', 1280))
        self.height = int(os.getenv('THUMBNAIL_HEIGHT', 720))
        self.output_dir = Path('thumbnails')
        self.output_dir.mkdir(exist_ok=True)
    
    def create_thumbnail(
        self,
        text: str,
        style: str = None,
        background_color: Tuple[int, int, int] = None,
        text_color: Tuple[int, int, int] = (255, 255, 255),
        output_path: str = None
    ) -> str:
        """
        Create a thumbnail with text overlay
        
        Args:
            text: Main text for thumbnail
            style: Thumbnail style (modern, minimalist, bold, professional)
            background_color: RGB tuple for background
            text_color: RGB tuple for text
            output_path: Custom output path
            
        Returns:
            Path to generated thumbnail
        """
        style = style or self.settings.get('style', 'modern')
        
        # Create base image
        if style == 'modern':
            image = self._create_modern_background(background_color)
        elif style == 'minimalist':
            image = self._create_minimalist_background(background_color)
        elif style == 'bold':
            image = self._create_bold_background(background_color)
        else:
            image = self._create_professional_background(background_color)
        
        # Add text overlay
        image = self._add_text_overlay(image, text, text_color, style)
        
        # Add decorative elements
        image = self._add_decorative_elements(image, style)
        
        # Save thumbnail
        if not output_path:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_path = self.output_dir / f'thumbnail_{timestamp}.png'
        
        image.save(output_path, 'PNG', quality=95)
        print(f"Thumbnail saved to: {output_path}")
        
        return str(output_path)
    
    def _create_modern_background(self, color: Tuple[int, int, int] = None) -> Image.Image:
        """Create a modern gradient background"""
        image = Image.new('RGB', (self.width, self.height))
        draw = ImageDraw.Draw(image)
        
        # Default gradient colors
        if not color:
            color1 = (59, 130, 246)  # Blue
            color2 = (147, 51, 234)  # Purple
        else:
            color1 = color
            color2 = tuple(max(0, c - 50) for c in color)
        
        # Create gradient
        for y in range(self.height):
            ratio = y / self.height
            r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
            draw.line([(0, y), (self.width, y)], fill=(r, g, b))
        
        return image
    
    def _create_minimalist_background(self, color: Tuple[int, int, int] = None) -> Image.Image:
        """Create a clean minimalist background"""
        color = color or (255, 255, 255)
        image = Image.new('RGB', (self.width, self.height), color)
        
        # Add subtle geometric shapes
        draw = ImageDraw.Draw(image, 'RGBA')
        accent_color = (200, 200, 200, 50)
        
        # Draw circles
        draw.ellipse([self.width - 300, -100, self.width + 100, 300], fill=accent_color)
        draw.ellipse([-100, self.height - 300, 300, self.height + 100], fill=accent_color)
        
        return image
    
    def _create_bold_background(self, color: Tuple[int, int, int] = None) -> Image.Image:
        """Create a bold, high-contrast background"""
        color = color or (255, 0, 0)
        image = Image.new('RGB', (self.width, self.height), color)
        draw = ImageDraw.Draw(image, 'RGBA')
        
        # Add diagonal stripes
        stripe_color = tuple(min(255, c + 30) for c in color) + (100,)
        stripe_width = 100
        
        for x in range(-self.height, self.width, stripe_width * 2):
            points = [
                (x, 0),
                (x + stripe_width, 0),
                (x + stripe_width + self.height, self.height),
                (x + self.height, self.height)
            ]
            draw.polygon(points, fill=stripe_color)
        
        return image
    
    def _create_professional_background(self, color: Tuple[int, int, int] = None) -> Image.Image:
        """Create a professional, corporate-style background"""
        color = color or (30, 41, 59)  # Dark slate
        image = Image.new('RGB', (self.width, self.height), color)
        draw = ImageDraw.Draw(image, 'RGBA')
        
        # Add subtle grid pattern
        grid_color = tuple(min(255, c + 20) for c in color) + (50,)
        grid_spacing = 50
        
        for x in range(0, self.width, grid_spacing):
            draw.line([(x, 0), (x, self.height)], fill=grid_color, width=1)
        
        for y in range(0, self.height, grid_spacing):
            draw.line([(0, y), (self.width, y)], fill=grid_color, width=1)
        
        return image
    
    def _add_text_overlay(
        self,
        image: Image.Image,
        text: str,
        color: Tuple[int, int, int],
        style: str
    ) -> Image.Image:
        """Add text overlay to thumbnail"""
        draw = ImageDraw.Draw(image)
        
        # Try to load custom font, fallback to default
        try:
            font_size = 120 if style == 'bold' else 100
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
        except:
            font = ImageFont.load_default()
        
        # Word wrap text
        words = text.split()
        lines = []
        current_line = []
        
        for word in words:
            test_line = ' '.join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=font)
            if bbox[2] - bbox[0] < self.width - 100:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
        
        if current_line:
            lines.append(' '.join(current_line))
        
        # Calculate total text height
        total_height = 0
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            total_height += (bbox[3] - bbox[1]) + 20
        
        # Draw text with shadow
        y = (self.height - total_height) // 2
        
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            text_width = bbox[2] - bbox[0]
            x = (self.width - text_width) // 2
            
            # Shadow
            shadow_offset = 4
            draw.text((x + shadow_offset, y + shadow_offset), line, font=font, fill=(0, 0, 0))
            
            # Main text
            draw.text((x, y), line, font=font, fill=color)
            
            y += (bbox[3] - bbox[1]) + 20
        
        return image
    
    def _add_decorative_elements(self, image: Image.Image, style: str) -> Image.Image:
        """Add decorative elements based on style"""
        draw = ImageDraw.Draw(image, 'RGBA')
        
        if style == 'modern':
            # Add corner accents
            accent_color = (255, 255, 255, 100)
            draw.rectangle([0, 0, 100, 10], fill=accent_color)
            draw.rectangle([0, 0, 10, 100], fill=accent_color)
            draw.rectangle([self.width - 100, self.height - 10, self.width, self.height], fill=accent_color)
            draw.rectangle([self.width - 10, self.height - 100, self.width, self.height], fill=accent_color)
        
        elif style == 'bold':
            # Add border
            border_width = 15
            border_color = (255, 255, 255, 200)
            draw.rectangle([0, 0, self.width, border_width], fill=border_color)
            draw.rectangle([0, 0, border_width, self.height], fill=border_color)
            draw.rectangle([0, self.height - border_width, self.width, self.height], fill=border_color)
            draw.rectangle([self.width - border_width, 0, self.width, self.height], fill=border_color)
        
        return image
    
    def create_thumbnail_from_template(
        self,
        text: str,
        template_path: str,
        output_path: str = None
    ) -> str:
        """
        Create thumbnail using an existing template image
        
        Args:
            text: Text to overlay
            template_path: Path to template image
            output_path: Custom output path
            
        Returns:
            Path to generated thumbnail
        """
        try:
            # Load template
            template = Image.open(template_path)
            template = template.resize((self.width, self.height), Image.Resampling.LANCZOS)
            
            # Add text overlay
            image = self._add_text_overlay(template, text, (255, 255, 255), 'modern')
            
            # Save
            if not output_path:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                output_path = self.output_dir / f'thumbnail_{timestamp}.png'
            
            image.save(output_path, 'PNG', quality=95)
            return str(output_path)
            
        except Exception as e:
            print(f"Error creating thumbnail from template: {e}")
            return None

# Import datetime for timestamp
from datetime import datetime
import os

# Global thumbnail generator instance
thumbnail_generator = ThumbnailGenerator()
