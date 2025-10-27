# 🚀 Getting Started with YouTube Automation AI Agent

Welcome! This guide will help you get up and running in 10 minutes.

## ⚡ Quick Setup (5 minutes)

### Step 1: Install Dependencies

```bash
# Option A: Use the quick start script
./quickstart.sh

# Option B: Manual installation
pip install -r requirements.txt
```

### Step 2: Setup API Keys

```bash
# Copy the example environment file
cp .env.example .env

# Edit and add your API keys
nano .env
```

You need:
- **YouTube API Key**: Get from [Google Cloud Console](https://console.cloud.google.com/)
- **OpenAI API Key**: Get from [OpenAI Platform](https://platform.openai.com/)
- **Channel ID**: Your YouTube channel ID

### Step 3: Configure Your Channel

Edit `config.yaml` to match your channel:

```yaml
content_generation:
  niche: "your_niche"              # e.g., "technology", "gaming", "education"
  target_audience: "your_audience"  # e.g., "developers", "gamers", "students"
  tone: "your_tone"                 # e.g., "professional", "casual", "energetic"
```

### Step 4: Validate Setup

```bash
python3 main.py config --validate
```

This will check your configuration and authenticate with YouTube.

## 🎯 Your First Content (5 minutes)

### Generate Video Ideas

```bash
python3 main.py ideas --count 10
```

This generates 10 video ideas based on your niche.

### Create a Script

```bash
python3 main.py script --title "How to Build an AI Agent"
```

This creates a complete video script with intro, main content, and outro.

### Generate a Thumbnail

```bash
python3 main.py thumbnail --text "AI AGENT" --style modern
```

This creates a professional thumbnail in the `thumbnails/` folder.

### Complete Workflow

```bash
python3 main.py workflow
```

This runs the complete workflow:
1. Generates video ideas
2. Creates a script
3. Generates metadata (description, tags, hashtags)
4. Creates a thumbnail
5. Saves everything as a content package

## 📚 What to Do Next

### Option 1: Explore Examples

```bash
# Run basic examples
python3 examples/basic_usage.py

# Run advanced workflows
python3 examples/custom_workflow.py
```

### Option 2: Start Automation

```bash
# Start the scheduler (runs based on config.yaml schedule)
python3 main.py schedule --start
```

### Option 3: Upload a Video

```bash
python3 main.py upload \
  --video path/to/your/video.mp4 \
  --title "Your Video Title" \
  --description "Your description" \
  --thumbnail path/to/thumbnail.png \
  --privacy private
```

### Option 4: Check Analytics

```bash
# Channel analytics
python3 main.py analytics

# Specific video analytics
python3 main.py analytics --video-id YOUR_VIDEO_ID
```

## 🎨 Customize Your Content

### Change Thumbnail Style

Available styles:
- `modern`: Gradient backgrounds (default)
- `minimalist`: Clean, simple design
- `bold`: High-contrast, attention-grabbing
- `professional`: Corporate-style

```bash
python3 main.py thumbnail --text "YOUR TEXT" --style bold
```

### Adjust Content Settings

Edit `config.yaml`:

```yaml
content_generation:
  niche: "technology"
  target_audience: "tech enthusiasts, developers"
  tone: "informative and engaging"
  video_length: "10-15 minutes"
  posting_frequency: "3 times per week"
```

### Configure SEO

```yaml
seo:
  keyword_density: 0.02
  tag_count: 15
  description_length: 300
  title_length: 60
  include_hashtags: true
  hashtag_count: 3
```

## 📊 Understanding Output

### Generated Files

After running workflows, you'll find:

```
output/
├── scripts/          # Video scripts (.txt files)
├── packages/         # Complete content packages (.json files)
└── analytics/        # Analytics data (.json files)

thumbnails/           # Generated thumbnails (.png files)
logs/                 # Application logs
```

### Content Package Structure

Each content package (`.json` file) contains:
- Video title
- Complete script
- SEO-optimized description
- Tags and hashtags
- Thumbnail path
- Generation timestamp

## 🔄 Typical Workflow

### For Daily Content Creators

1. **Morning**: Run scheduler to generate content
   ```bash
   python3 main.py schedule --run-once generate_content
   ```

2. **Afternoon**: Review generated content in `output/packages/`

3. **Evening**: Record video using the script

4. **Night**: Upload with generated metadata
   ```bash
   python3 main.py upload --video video.mp4 --title "Title" --thumbnail thumbnail.png
   ```

### For Batch Content Producers

1. **Week Start**: Generate 10-20 video ideas
   ```bash
   python3 main.py ideas --count 20
   ```

2. **Select Best**: Choose top 5-10 ideas

3. **Generate Content**: Create scripts and thumbnails for each
   ```bash
   python3 main.py workflow
   ```

4. **Record All**: Batch record all videos

5. **Schedule Uploads**: Upload and schedule throughout the week

### For Tutorial Series

1. **Plan Series**: Use custom workflow
   ```bash
   python3 examples/custom_workflow.py
   ```

2. **Review Episodes**: Check generated episode content

3. **Record Series**: Record all episodes

4. **Upload Schedule**: Upload on consistent schedule

## 💡 Pro Tips

### Tip 1: Review Before Publishing
Always review AI-generated content before publishing. The AI is a tool to speed up your workflow, not replace your creativity.

### Tip 2: Start with Private Videos
When testing uploads, use `--privacy private` to avoid publishing unfinished content.

### Tip 3: Customize for Your Brand
Adjust the `tone` and `style` settings in `config.yaml` to match your brand voice.

### Tip 4: Monitor Analytics
Regularly check analytics to see what content performs best:
```bash
python3 main.py analytics
```

### Tip 5: Batch Generate Ideas
Generate more ideas than you need, then select the best ones:
```bash
python3 main.py ideas --count 50
```

## 🐛 Common Issues

### "Authentication Failed"
```bash
# Delete the token and re-authenticate
rm token.pickle
python3 main.py config --validate
```

### "API Rate Limit Exceeded"
- YouTube API has daily quotas (10,000 units default)
- Monitor usage in Google Cloud Console
- Video uploads use 1,600 units each

### "OpenAI API Error"
- Check your API key in `.env`
- Verify billing is enabled on OpenAI account
- Check rate limits for your plan

### "Module Not Found"
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

## 📖 Learn More

- **[SETUP.md](SETUP.md)**: Detailed setup instructions
- **[README_YOUTUBE_AGENT.md](README_YOUTUBE_AGENT.md)**: Complete feature documentation
- **[PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)**: Project structure and architecture

## 🎯 Next Steps

1. ✅ Complete the quick setup
2. ✅ Generate your first video ideas
3. ✅ Create a complete content package
4. ✅ Customize settings for your channel
5. ✅ Set up automation schedule
6. ✅ Start creating content!

## 🆘 Need Help?

- Check the troubleshooting section above
- Review the documentation files
- Check logs in `logs/scheduler.log`
- Email: sarfarazansari0537@gmail.com

## 🎉 You're Ready!

You now have a powerful AI assistant for your YouTube channel. Start creating amazing content!

```bash
# Generate your first content package
python3 main.py workflow
```

Happy creating! 🚀

---

**Remember**: The AI is here to help you create better content faster, but your creativity and unique perspective are what make your channel special!
