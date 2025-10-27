# YouTube Automation AI Agent - Setup Guide

## 📋 Prerequisites

- Python 3.8 or higher
- YouTube Channel
- Google Cloud Project with YouTube Data API v3 enabled
- OpenAI API account

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Setup API Keys

#### YouTube API Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable **YouTube Data API v3**
4. Create credentials:
   - Go to "Credentials" → "Create Credentials" → "OAuth 2.0 Client ID"
   - Application type: Desktop app
   - Download the JSON file and save as `credentials.json` in the project root

#### OpenAI API Setup

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Create an API key
3. Copy the key for the next step

### 3. Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your API keys
nano .env
```

Required variables:
```env
YOUTUBE_API_KEY=your_youtube_api_key
OPENAI_API_KEY=your_openai_api_key
CHANNEL_ID=your_youtube_channel_id
```

### 4. Configure Channel Settings

Edit `config.yaml` to customize:
- Content niche and target audience
- Video style and tone
- Thumbnail preferences
- Upload schedule
- SEO settings

### 5. First Run - Authentication

```bash
# This will open a browser for YouTube authentication
python main.py config --validate
```

Follow the OAuth flow to grant permissions to your YouTube channel.

## 📖 Usage

### Generate Video Ideas

```bash
python main.py ideas --count 10
```

### Generate Video Script

```bash
python main.py script --title "How to Build an AI Agent"
```

### Generate Thumbnail

```bash
python main.py thumbnail --text "AI AGENT" --style modern
```

### Generate Complete Content Package

```bash
python main.py workflow
```

This will:
1. Generate video ideas
2. Create a script
3. Generate metadata (description, tags, hashtags)
4. Create a thumbnail
5. Save everything to `output/packages/`

### Upload Video

```bash
python main.py upload \
  --video path/to/video.mp4 \
  --title "My Awesome Video" \
  --description "Video description" \
  --thumbnail path/to/thumbnail.png \
  --privacy private
```

### Check Analytics

```bash
# Channel analytics
python main.py analytics

# Specific video analytics
python main.py analytics --video-id VIDEO_ID
```

### Start Automation Scheduler

```bash
python main.py schedule --start
```

This will run automated tasks based on your `config.yaml` schedule settings.

## 📁 Project Structure

```
youtube-automation-agent/
├── src/
│   ├── __init__.py
│   ├── __main__.py
│   ├── config.py              # Configuration management
│   ├── ai_engine.py           # AI content generation
│   ├── youtube_manager.py     # YouTube API integration
│   ├── thumbnail_generator.py # Thumbnail creation
│   ├── scheduler.py           # Automation scheduler
│   └── cli.py                 # Command-line interface
├── output/
│   ├── scripts/               # Generated scripts
│   ├── packages/              # Complete content packages
│   └── analytics/             # Analytics data
├── thumbnails/                # Generated thumbnails
├── logs/                      # Application logs
├── config.yaml                # Main configuration
├── .env                       # Environment variables (create this)
├── .env.example               # Environment template
├── requirements.txt           # Python dependencies
├── main.py                    # Main entry point
└── README.md                  # Documentation
```

## 🎨 Thumbnail Styles

Available styles:
- **modern**: Gradient backgrounds with clean design
- **minimalist**: Simple, clean backgrounds
- **bold**: High-contrast with dynamic elements
- **professional**: Corporate-style with grid patterns

## ⚙️ Configuration Options

### Content Generation (`config.yaml`)

```yaml
content_generation:
  niche: "technology"
  target_audience: "tech enthusiasts, developers"
  tone: "informative and engaging"
  video_length: "10-15 minutes"
  posting_frequency: "3 times per week"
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
  title_length: 60
  include_hashtags: true
```

## 🔧 Advanced Usage

### Custom Workflow

Create your own automation workflow:

```python
from src.ai_engine import ai_engine
from src.youtube_manager import youtube_manager
from src.thumbnail_generator import thumbnail_generator

# Generate ideas
ideas = ai_engine.generate_video_ideas(count=5)

# Generate script
script = ai_engine.generate_script(ideas[0]['title'])

# Generate metadata
metadata = ai_engine.generate_video_metadata(ideas[0]['title'])

# Create thumbnail
thumbnail = thumbnail_generator.create_thumbnail(
    text=ideas[0]['title'][:30],
    style='modern'
)
```

### Scheduled Tasks

The scheduler runs these tasks automatically:
- **Content Generation**: Based on your schedule (e.g., Mon/Wed/Fri at 9 AM)
- **Analytics Check**: Daily at 6 PM
- **Comment Management**: Every 4 hours

## 🐛 Troubleshooting

### Authentication Issues

If you get authentication errors:
1. Delete `token.pickle`
2. Run `python main.py config --validate` again
3. Complete the OAuth flow

### API Rate Limits

YouTube API has quotas:
- Default: 10,000 units per day
- Video upload: 1,600 units
- Monitor usage in Google Cloud Console

### OpenAI API Errors

- Check your API key is valid
- Ensure you have credits/billing enabled
- Check rate limits for your plan

## 📊 Output Files

### Scripts
Location: `output/scripts/`
Format: Plain text with metadata header

### Content Packages
Location: `output/packages/`
Format: JSON with all content data

### Thumbnails
Location: `thumbnails/`
Format: PNG (1280x720)

### Analytics
Location: `output/analytics/`
Format: JSON with timestamped data

## 🔐 Security Notes

- Never commit `.env` file
- Keep `credentials.json` and `token.pickle` private
- Use environment variables for sensitive data
- Review OAuth permissions carefully

## 📝 Best Practices

1. **Test First**: Start with `privacy: private` for uploads
2. **Review Content**: Always review AI-generated content before publishing
3. **Customize Config**: Tailor `config.yaml` to your channel's niche
4. **Monitor Analytics**: Regularly check what content performs best
5. **Backup Data**: Keep backups of your content packages

## 🆘 Support

For issues or questions:
1. Check the troubleshooting section
2. Review API documentation
3. Check logs in `logs/scheduler.log`

## 📄 License

This project is for educational purposes. Ensure compliance with:
- YouTube Terms of Service
- OpenAI Usage Policies
- Google API Terms of Service
