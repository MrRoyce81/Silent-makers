# Contributing to Perfume Ad AI Agent

Thank you for your interest in contributing to the Perfume Ad AI Agent! This document provides guidelines and information for contributors.

## Getting Started

1. **Fork the repository**
2. **Clone your fork**
   ```bash
   git clone https://github.com/yourusername/perfume-ad-ai-agent.git
   cd perfume-ad-ai-agent
   ```

3. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

4. **Set up development environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

5. **Create a `.env` file for testing**
   ```bash
   cp .env.example .env
   # Add your test credentials
   ```

## Development Guidelines

### Code Style

- Follow **PEP 8** style guidelines
- Use **type hints** where appropriate
- Write **docstrings** for all public functions and classes
- Keep functions focused and small
- Use meaningful variable names

Example:
```python
def generate_caption(self, custom_description: Optional[str] = None) -> str:
    """
    Generate an engaging caption using GPT
    
    Args:
        custom_description: Optional custom perfume description
        
    Returns:
        str: Generated caption with hashtags
    """
    # Implementation
```

### Project Structure

- **`src/`** - Core application code
  - `config.py` - Configuration management
  - `ad_generator.py` - AI generation logic
  - `instagram_poster.py` - Instagram API integration
- **`main.py`** - CLI entry point
- **`test_setup.py`** - Setup verification
- **`examples/`** - Usage examples

### Adding New Features

1. **Plan your feature**
   - Open an issue to discuss the feature
   - Get feedback before implementing

2. **Write the code**
   - Add to appropriate module
   - Follow existing patterns
   - Include error handling

3. **Update documentation**
   - Update README.md if needed
   - Update API_REFERENCE.md for API changes
   - Add examples to examples/

4. **Test your changes**
   ```bash
   # Verify syntax
   python3 -m py_compile src/*.py main.py
   
   # Test functionality
   python main.py --no-post
   ```

## Areas for Contribution

### Features

- **Token refresh automation** - Automatically refresh Instagram tokens
- **Scheduling system** - Integrate with cron or other schedulers
- **Multiple brand support** - Switch between brand profiles easily
- **Video support** - Generate video ads in addition to images
- **Analytics** - Track post performance
- **Web UI** - Add a web interface
- **Batch processing** - Generate multiple ads at once
- **Template system** - Predefined styles and templates

### Improvements

- **Error messages** - Make them more helpful
- **Performance** - Optimize API calls
- **Testing** - Add unit tests
- **Logging** - Better logging system
- **Configuration** - More customization options

### Documentation

- **Tutorials** - Step-by-step guides
- **Video guides** - Screen recordings
- **Use cases** - Real-world examples
- **Translations** - Documentation in other languages

## Pull Request Process

1. **Update documentation**
   - Update relevant .md files
   - Add code comments
   - Update examples if needed

2. **Test thoroughly**
   - Verify syntax with `python3 -m py_compile`
   - Test with `--no-post` flag
   - Test actual posting (if safe)

3. **Commit with clear messages**
   ```bash
   git add .
   git commit -m "Add feature: token refresh automation"
   ```

4. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Create Pull Request**
   - Describe what you changed
   - Explain why you changed it
   - Link to any related issues
   - Include screenshots if applicable

## Code Examples

### Adding a New Configuration Option

```python
# In src/config.py
class Config:
    def __init__(self):
        # Existing config...
        self.new_option = os.getenv("NEW_OPTION", "default_value")
```

### Adding a New CLI Argument

```python
# In main.py
parser.add_argument(
    "--new-option",
    type=str,
    help="Description of new option"
)
```

### Adding a New Method

```python
# In src/ad_generator.py or src/instagram_poster.py
def new_feature(self, param: str) -> Dict[str, Any]:
    """
    Brief description
    
    Args:
        param: Description
        
    Returns:
        Description of return value
    """
    try:
        # Implementation
        return result
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        raise
```

## Testing Guidelines

### Manual Testing Checklist

- [ ] Code compiles without syntax errors
- [ ] Configuration validation works
- [ ] Ad generation works (--no-post)
- [ ] Instagram posting works
- [ ] Error messages are clear
- [ ] Documentation is updated

### Test Commands

```bash
# Syntax check
python3 -m py_compile src/*.py main.py test_setup.py

# Setup verification
python test_setup.py

# Generate without posting
python main.py --no-post

# Verify credentials
python main.py --verify-only
```

## Documentation Standards

### Markdown Files

- Use clear headers (# ## ###)
- Include code examples with syntax highlighting
- Add emojis for visual appeal (✅ ❌ 💡 🔍)
- Include links to related resources
- Keep paragraphs short and readable

### Code Comments

- Comment complex logic
- Don't comment obvious code
- Use docstrings for all public APIs
- Include examples in docstrings when helpful

### API Documentation

When adding new public methods, update API_REFERENCE.md:

```markdown
##### `new_method(param)`
Brief description

\`\`\`python
result = obj.new_method("value")
\`\`\`

**Parameters**:
- `param` (str): Description

**Returns**: `type` - Description

**Raises**: `Exception` - When this happens
```

## Security Considerations

- **Never commit API keys** - Always use environment variables
- **Validate input** - Check user input before using
- **Handle errors gracefully** - Don't expose sensitive info in errors
- **Follow API rate limits** - Respect OpenAI and Instagram limits
- **Test with test accounts** - Don't use production accounts for testing

## Getting Help

- **Questions**: Open an issue with the "question" label
- **Bugs**: Open an issue with the "bug" label
- **Feature requests**: Open an issue with the "enhancement" label
- **Documentation**: Open an issue with the "documentation" label

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Help others learn and grow
- Keep discussions professional

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Recognition

Contributors will be recognized in the project README. Thank you for making this project better!

---

**Questions?** Feel free to open an issue or start a discussion.

**Ready to contribute?** Fork the repo and start coding! 🚀
