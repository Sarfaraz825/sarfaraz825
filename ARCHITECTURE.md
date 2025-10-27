# System Architecture

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    YouTube Automation AI Agent                   │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                         User Interface                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │  CLI (cli.py)│  │   Examples   │  │  Scheduler   │          │
│  │   Commands   │  │   Scripts    │  │  Automation  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                        Core Modules                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │  AI Engine   │  │   YouTube    │  │  Thumbnail   │          │
│  │ (ai_engine)  │  │  (youtube_   │  │ (thumbnail_  │          │
│  │              │  │   manager)   │  │  generator)  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐                            │
│  │  Scheduler   │  │    Config    │                            │
│  │ (scheduler)  │  │   (config)   │                            │
│  └──────────────┘  └──────────────┘                            │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      External Services                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │  OpenAI API  │  │ YouTube API  │  │  File System │          │
│  │   (GPT-4)    │  │   (v3)       │  │   (Output)   │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
```

## Module Dependencies

```
main.py
  └── cli.py
       ├── ai_engine.py
       │    └── config.py
       ├── youtube_manager.py
       │    └── config.py
       ├── thumbnail_generator.py
       │    └── config.py
       └── scheduler.py
            ├── ai_engine.py
            ├── youtube_manager.py
            └── thumbnail_generator.py
```

## Data Flow

### Content Generation Workflow

```
User Input
    │
    ▼
┌─────────────────┐
│  Generate Ideas │ ──► AI Engine ──► OpenAI API
└─────────────────┘                      │
    │                                    │
    ▼                                    ▼
┌─────────────────┐              ┌──────────────┐
│ Select Best Idea│              │ Video Ideas  │
└─────────────────┘              └──────────────┘
    │
    ▼
┌─────────────────┐
│ Generate Script │ ──► AI Engine ──► OpenAI API
└─────────────────┘                      │
    │                                    │
    ▼                                    ▼
┌─────────────────┐              ┌──────────────┐
│Generate Metadata│              │    Script    │
└─────────────────┘              └──────────────┘
    │
    ▼
┌─────────────────┐
│Create Thumbnail │ ──► Thumbnail Generator
└─────────────────┘              │
    │                            │
    ▼                            ▼
┌─────────────────┐      ┌──────────────┐
│  Save Package   │      │  Thumbnail   │
└─────────────────┘      └──────────────┘
    │
    ▼
┌─────────────────┐
│ Content Package │
│   (JSON File)   │
└─────────────────┘
```

## Component Details

### AI Engine (ai_engine.py)
```
┌──────────────────────────────────────┐
│           AI Engine                   │
├──────────────────────────────────────┤
│ Methods:                              │
│  • generate_video_ideas()            │
│  • generate_script()                 │
│  • generate_video_metadata()         │
│  • generate_thumbnail_text()         │
├──────────────────────────────────────┤
│ Dependencies:                         │
│  • OpenAI API                        │
│  • Config                            │
└──────────────────────────────────────┘
```

### YouTube Manager (youtube_manager.py)
```
┌──────────────────────────────────────┐
│        YouTube Manager                │
├──────────────────────────────────────┤
│ Methods:                              │
│  • upload_video()                    │
│  • set_thumbnail()                   │
│  • update_video_metadata()           │
│  • get_video_analytics()             │
│  • get_channel_analytics()           │
│  • get_comments()                    │
│  • reply_to_comment()                │
├──────────────────────────────────────┤
│ Dependencies:                         │
│  • YouTube Data API v3               │
│  • OAuth Authentication              │
│  • Config                            │
└──────────────────────────────────────┘
```

### Thumbnail Generator (thumbnail_generator.py)
```
┌──────────────────────────────────────┐
│      Thumbnail Generator              │
├──────────────────────────────────────┤
│ Methods:                              │
│  • create_thumbnail()                │
│  • create_thumbnail_from_template()  │
├──────────────────────────────────────┤
│ Styles:                               │
│  • Modern (gradient)                 │
│  • Minimalist (clean)                │
│  • Bold (high-contrast)              │
│  • Professional (corporate)          │
├──────────────────────────────────────┤
│ Dependencies:                         │
│  • Pillow (PIL)                      │
│  • Config                            │
└──────────────────────────────────────┘
```

### Scheduler (scheduler.py)
```
┌──────────────────────────────────────┐
│          Scheduler                    │
├──────────────────────────────────────┤
│ Tasks:                                │
│  • generate_content_workflow()       │
│  • check_analytics()                 │
│  • manage_comments()                 │
├──────────────────────────────────────┤
│ Features:                             │
│  • Scheduled execution               │
│  • Task logging                      │
│  • Error handling                    │
├──────────────────────────────────────┤
│ Dependencies:                         │
│  • schedule library                  │
│  • All core modules                  │
└──────────────────────────────────────┘
```

## Configuration System

```
┌─────────────────────────────────────────┐
│         Configuration Layer              │
├─────────────────────────────────────────┤
│                                          │
│  .env (Environment Variables)            │
│  ├── API Keys                           │
│  ├── Credentials                        │
│  └── System Settings                    │
│                                          │
│  config.yaml (Application Config)        │
│  ├── Content Settings                   │
│  ├── SEO Settings                       │
│  ├── Schedule Settings                  │
│  ├── Thumbnail Settings                 │
│  └── Upload Settings                    │
│                                          │
└─────────────────────────────────────────┘
```

## File System Structure

```
Project Root
│
├── src/                    (Source Code)
│   ├── Core Modules
│   └── CLI Interface
│
├── output/                 (Generated Content)
│   ├── scripts/           (Video Scripts)
│   ├── packages/          (Content Packages)
│   ├── analytics/         (Analytics Data)
│   └── custom/            (Custom Workflows)
│
├── thumbnails/            (Generated Thumbnails)
│
├── logs/                  (Application Logs)
│
└── examples/              (Usage Examples)
```

## Security Architecture

```
┌─────────────────────────────────────────┐
│          Security Layers                 │
├─────────────────────────────────────────┤
│                                          │
│  Environment Variables (.env)            │
│  ├── Not committed to git               │
│  ├── Loaded at runtime                  │
│  └── Contains sensitive data            │
│                                          │
│  OAuth Authentication                    │
│  ├── credentials.json (user-provided)   │
│  ├── token.pickle (auto-generated)      │
│  └── Secure token refresh               │
│                                          │
│  API Key Management                      │
│  ├── Stored in environment              │
│  ├── Never logged                       │
│  └── Validated on startup               │
│                                          │
└─────────────────────────────────────────┘
```

## Execution Flow

### CLI Command Execution

```
User Command
    │
    ▼
┌─────────────┐
│  CLI Parser │
└─────────────┘
    │
    ▼
┌─────────────┐
│   Handler   │
└─────────────┘
    │
    ▼
┌─────────────┐
│ Core Module │
└─────────────┘
    │
    ▼
┌─────────────┐
│External API │
└─────────────┘
    │
    ▼
┌─────────────┐
│   Output    │
└─────────────┘
```

### Scheduled Task Execution

```
Scheduler Start
    │
    ▼
┌──────────────┐
│ Setup Tasks  │
└──────────────┘
    │
    ▼
┌──────────────┐
│  Wait Loop   │
└──────────────┘
    │
    ▼
┌──────────────┐
│ Time Match?  │
└──────────────┘
    │ Yes
    ▼
┌──────────────┐
│ Execute Task │
└──────────────┘
    │
    ▼
┌──────────────┐
│  Log Result  │
└──────────────┘
    │
    ▼
┌──────────────┐
│ Continue Loop│
└──────────────┘
```

## Error Handling

```
┌─────────────────────────────────────────┐
│         Error Handling Strategy          │
├─────────────────────────────────────────┤
│                                          │
│  Try-Catch Blocks                        │
│  ├── API Errors                         │
│  ├── File System Errors                 │
│  └── Configuration Errors               │
│                                          │
│  Logging                                 │
│  ├── Error messages                     │
│  ├── Stack traces                       │
│  └── Timestamps                         │
│                                          │
│  User Feedback                           │
│  ├── Colored output                     │
│  ├── Clear error messages               │
│  └── Suggested solutions                │
│                                          │
└─────────────────────────────────────────┘
```

## Scalability Considerations

### Current Architecture
- Single-threaded execution
- Sequential processing
- Local file storage
- Single channel support

### Future Enhancements
- Multi-threaded processing
- Parallel content generation
- Database storage
- Multi-channel support
- Distributed scheduling
- Cloud storage integration

## Performance Characteristics

### Typical Execution Times
- Video Ideas (10): ~10 seconds
- Script Generation: ~20-30 seconds
- Metadata Generation: ~10-15 seconds
- Thumbnail Creation: ~2-3 seconds
- Complete Workflow: ~60-90 seconds

### Resource Usage
- Memory: ~100-200 MB
- CPU: Low (mostly I/O bound)
- Network: API calls only
- Storage: Minimal (text and images)

## Integration Points

### External APIs
```
OpenAI API
├── Endpoint: api.openai.com
├── Model: GPT-4
├── Rate Limits: Per account
└── Authentication: API Key

YouTube Data API v3
├── Endpoint: googleapis.com
├── Version: v3
├── Rate Limits: 10,000 units/day
└── Authentication: OAuth 2.0
```

### File System
```
Input:
├── config.yaml
├── .env
└── credentials.json

Output:
├── output/scripts/*.txt
├── output/packages/*.json
├── output/analytics/*.json
├── thumbnails/*.png
└── logs/*.log
```

## Extension Points

### Adding New Features
1. Create new module in src/
2. Import in cli.py
3. Add CLI command
4. Update documentation

### Custom Workflows
1. Create script in examples/
2. Import core modules
3. Implement custom logic
4. Save outputs

### New AI Models
1. Add API client in ai_engine.py
2. Update config for model selection
3. Implement model-specific logic
4. Test and validate

---

**Architecture Version**: 1.0.0
**Last Updated**: October 27, 2025
**Status**: Production Ready
