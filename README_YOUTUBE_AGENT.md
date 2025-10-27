# 🤖 YouTube Automation AI Agent

An intelligent AI-powered system for automating YouTube channel management, content creation, and optimization.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

## ✨ Features

### 🎬 Content Generation
- **AI-Powered Video Ideas**: Generate trending video ideas based on your niche
- **Script Writing**: Create engaging, SEO-optimized video scripts
- **Metadata Optimization**: Auto-generate titles, descriptions, tags, and hashtags
- **Thumbnail Creation**: Design eye-catching thumbnails with multiple styles

### 📊 YouTube Integration
- **Video Upload**: Automated video uploads with metadata
- **Analytics Tracking**: Monitor views, likes, comments, and subscribers
- **Comment Management**: Track and manage video comments
- **Channel Insights**: Get comprehensive channel statistics

### ⚡ Automation
- **Scheduled Content**: Automated content generation on schedule
- **Workflow Automation**: Complete end-to-end content pipeline
- **Task Scheduling**: Flexible scheduling for all operations
- **Batch Processing**: Generate multiple content pieces at once

### 🎨 Customization
- **Configurable Settings**: Extensive YAML configuration
- **Multiple Thumbnail Styles**: Modern, minimalist, bold, professional
- **Flexible Workflows**: Create custom automation workflows
- **Brand Consistency**: Maintain consistent channel branding

## 🚀 Quick Start

### Installation

```bash
# Clone or download the project
cd youtube-automation-agent

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env with your API keys
```

### Basic Usage

```bash
# Generate video ideas
python main.py ideas --count 10

# Create a script
python main.py script --title "Your Video Title"

# Generate thumbnail
python main.py thumbnail --text "AMAZING" --style modern

# Run complete workflow
python main.py workflow

# Start automation
python main.py schedule --start
```

## 📖 Documentation

- **[Setup Guide](SETUP.md)**: Detailed installation and configuration
- **[API Documentation](#api-reference)**: Module and function reference
- **[Examples](#examples)**: Common use cases and workflows

## 🎯 Use Cases

### Content Creators
- Generate consistent content ideas
- Maintain regular upload schedule
- Optimize videos for SEO
- Track performance metrics

### Marketing Teams
- Scale video content production
- A/B test different thumbnails
- Analyze engagement patterns
- Automate routine tasks

### Educational Channels
- Create structured course content
- Generate lesson scripts
- Design educational thumbnails
- Track student engagement

### Tech Reviewers
- Generate review templates
- Create comparison videos
- Optimize for search
- Monitor trending topics

## 🛠️ Technology Stack

- **Python 3.8+**: Core language
- **OpenAI GPT-4**: Content generation
- **YouTube Data API v3**: YouTube integration
- **Pillow**: Image processing
- **Schedule**: Task automation
- **Google Auth**: OAuth authentication

## 📋 Requirements

### API Keys Required
- YouTube Data API v3 (Google Cloud)
- OpenAI API Key

### System Requirements
- Python 3.8 or higher
- 2GB RAM minimum
- Internet connection
- YouTube channel

## 🎨 Thumbnail Examples

The agent can generate thumbnails in multiple styles:

- **Modern**: Gradient backgrounds with clean typography
- **Minimalist**: Simple, elegant designs
- **Bold**: High-contrast, attention-grabbing
- **Professional**: Corporate-style layouts

## 📊 Features Breakdown

### AI Engine (`ai_engine.py`)
```python
# Generate video ideas
ideas = ai_engine.generate_video_ideas(count=10, niche="technology")

# Create script
script = ai_engine.generate_script(title="How to Build AI Agents")

# Generate metadata
metadata = ai_engine.generate_video_metadata(title="My Video")

# Thumbnail text
text = ai_engine.generate_thumbnail_text(title="Amazing Tutorial")
```

### YouTube Manager (`youtube_manager.py`)
```python
# Upload video
video_id = youtube_manager.upload_video(
    video_path="video.mp4",
    title="My Video",
    description="Description",
    tags=["tag1", "tag2"]
)

# Get analytics
analytics = youtube_manager.get_channel_analytics()

# Manage comments
comments = youtube_manager.get_comments(video_id)
```

### Thumbnail Generator (`thumbnail_generator.py`)
```python
# Create thumbnail
path = thumbnail_generator.create_thumbnail(
    text="AI AGENT",
    style="modern",
    background_color=(59, 130, 246)
)
```

### Scheduler (`scheduler.py`)
```python
# Setup automation
scheduler.setup_schedules()

# Run workflow once
result = scheduler.run_once('generate_content')

# Start continuous scheduling
scheduler.run()
```

## 🔧 Configuration

### Content Settings (`config.yaml`)

```yaml
content_generation:
  niche: "technology"
  target_audience: "developers"
  tone: "informative and engaging"
  video_length: "10-15 minutes"
```

### Schedule Settings

```yaml
schedule:
  enabled: true
  days: ["Monday", "Wednesday", "Friday"]
  time: "09:00"
  timezone: "UTC"
```

### SEO Settings

```yaml
seo:
  keyword_density: 0.02
  tag_count: 15
  description_length: 300
  include_hashtags: true
```

## 📈 Workflow Example

Complete automated workflow:

1. **Generate Ideas**: AI creates 10 video ideas based on your niche
2. **Select Best**: System selects highest-potential idea
3. **Write Script**: AI generates complete video script
4. **Create Metadata**: Optimized title, description, tags
5. **Design Thumbnail**: Eye-catching thumbnail created
6. **Save Package**: All content saved as JSON package
7. **Schedule Upload**: (Optional) Schedule for upload

## 🎓 Examples

### Example 1: Daily Content Generation

```bash
# Generate content every day at 9 AM
python main.py schedule --start
```

### Example 2: Batch Video Ideas

```bash
# Generate 50 ideas for content planning
python main.py ideas --count 50 --niche "programming"
```

### Example 3: Custom Workflow

```python
from src.ai_engine import ai_engine
from src.thumbnail_generator import thumbnail_generator

# Generate ideas
ideas = ai_engine.generate_video_ideas(count=5)

# Process each idea
for idea in ideas:
    # Generate script
    script = ai_engine.generate_script(idea['title'])
    
    # Create thumbnail
    thumbnail = thumbnail_generator.create_thumbnail(
        text=idea['title'][:30],
        style='modern'
    )
    
    print(f"Created content for: {idea['title']}")
```

### Example 4: Analytics Dashboard

```python
from src.youtube_manager import youtube_manager

# Get channel stats
stats = youtube_manager.get_channel_analytics()

print(f"Subscribers: {stats['subscribers']:,}")
print(f"Total Views: {stats['total_views']:,}")
print(f"Videos: {stats['total_videos']}")
```

## 🔐 Security

- API keys stored in `.env` (not committed)
- OAuth tokens stored locally
- Secure credential management
- No sensitive data in logs

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional thumbnail styles
- More AI models support
- Advanced analytics
- Video editing integration
- Multi-language support

## 📝 Best Practices

1. **Start Small**: Test with private videos first
2. **Review Content**: Always review AI-generated content
3. **Monitor Performance**: Track what works for your audience
4. **Customize Config**: Tailor settings to your niche
5. **Regular Backups**: Save your content packages

## 🐛 Troubleshooting

### Common Issues

**Authentication Failed**
```bash
# Delete token and re-authenticate
rm token.pickle
python main.py config --validate
```

**API Rate Limit**
- YouTube API: 10,000 units/day default
- Monitor usage in Google Cloud Console

**OpenAI Errors**
- Check API key validity
- Verify billing is enabled
- Check rate limits

## 📊 Performance

- **Idea Generation**: ~10 seconds for 10 ideas
- **Script Generation**: ~20-30 seconds per script
- **Thumbnail Creation**: ~2-3 seconds per thumbnail
- **Video Upload**: Depends on file size and connection

## 🗺️ Roadmap

- [ ] Video editing automation
- [ ] Multi-channel support
- [ ] Advanced analytics dashboard
- [ ] A/B testing for thumbnails
- [ ] Voice-over generation
- [ ] Subtitle generation
- [ ] Social media cross-posting
- [ ] Competitor analysis

## 📄 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

- OpenAI for GPT-4 API
- Google for YouTube Data API
- Python community for excellent libraries

## 📧 Contact

For questions or support:
- Email: sarfarazansari0537@gmail.com
- LinkedIn: [Sarfaraz Ansari](https://www.linkedin.com/in/sarfaraz-ansari-77416a251/)

## ⭐ Show Your Support

If this project helps you, please give it a star! ⭐

---

**Built with ❤️ by Sarfaraz Ansari**

*Automate your YouTube success with AI!*
