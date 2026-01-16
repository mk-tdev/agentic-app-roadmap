# Configuration Guide

## Using the New Pydantic Settings

The `shared_config.py` now uses Pydantic's `BaseSettings` for clean, type-safe configuration management.

### Quick Setup

1. **Copy the example env file:**
   ```bash
   cp .env.example .env
   ```

2. **Edit `.env` and add your Ollama API key:**
   ```bash
   OLLAMA_API_KEY=your-actual-api-key-here
   ```

3. **That's it!** All examples will automatically load from `.env`

### Usage in Code

```python
from shared_config import get_ollama_llm, get_settings

# Simple usage (recommended)
llm = get_ollama_llm()
response = llm.invoke("Hello!")

# Custom model
llm = get_ollama_llm(model="llama3.2:3b")

# Custom temperature
llm = get_ollama_llm(temperature=0.0)  # Deterministic

# Access settings directly
from shared_config import settings
print(f"Using model: {settings.default_model}")
print(f"API URL: {settings.ollama_base_url}")
```

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OLLAMA_API_KEY` | *(required)* | Your Ollama Cloud API key |
| `OLLAMA_BASE_URL` | `https://cloud.ollamahq.com/v1` | Ollama API endpoint |
| `DEFAULT_MODEL` | `llama3.1:8b` | Default model to use |
| `DEFAULT_TEMPERATURE` | `0.7` | Default temperature (0.0-2.0) |

### Benefits of This Approach

✅ **Type Safety** - Pydantic validates all config values  
✅ **Auto .env Loading** - No need for `os.getenv()` everywhere  
✅ **Cached Settings** - Loaded once, used everywhere  
✅ **Clear Defaults** - Fallback values if .env missing  
✅ **Validation** - Temperature range checked automatically  
✅ **IDE Support** - Auto-complete for settings fields  

### Advanced Usage

```python
from shared_config import get_settings

# Get settings instance
settings = get_settings()

# Access any config value
api_key = settings.ollama_api_key
model = settings.default_model

# Settings are cached - same instance everywhere
settings1 = get_settings()
settings2 = get_settings()
assert settings1 is settings2  # True!
```

### Migration from Old Config

**Old way:**
```python
OLLAMA_CLOUD_API_KEY = "hardcoded-key"
llm = ChatOpenAI(api_key=OLLAMA_CLOUD_API_KEY, ...)
```

**New way:**
```python
llm = get_ollama_llm()  # Reads from .env automatically!
```

### Troubleshooting

**Error: "OLLAMA_API_KEY not found"**
- Make sure `.env` file exists in the `langgraph-guide/` directory
- Check that `OLLAMA_API_KEY` is set in `.env`
- File must be named exactly `.env` (not `.env.txt`)

**Settings not updating:**
- Settings are cached. Restart your Python process after changing `.env`
- Or clear cache: `get_settings.cache_clear()`
