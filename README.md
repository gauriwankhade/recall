# Recall

Search your shell history in plain English. No more scrolling through 200 similar commands.

```bash
recall "docker command for running postgres locally"
recall "how I SSH'd into the staging server"
recall "the curl with auth headers for payments API"
```

It finds the command. You run it.

## Why?

`Ctrl+R` substring search is clunky. You remember what you *did*, not the exact syntax. `recall` understands natural language descriptions and finds what you need.

## Installation

### Method 1: Install from GitHub (Recommended)

```bash
# Clone and install
git clone https://github.com/gauriwankhade/recall.git
cd recall
pip install -e .
```

Or install directly without cloning:

```bash
pip install git+https://github.com/gauriwankhade/recall.git
```

### Method 2: Use the Install Script

```bash
# Download and run the install script
curl -sSL https://raw.githubusercontent.com/gauriwankhade/recall/main/install.sh | bash
```

### Method 3: Direct Python Usage

If you just want to try it without installing:

```bash
git clone https://github.com/gauriwankhade/recall.git
cd recall
pip install -r requirements.txt
python recall.py "your query here"
```

### Method 4: Install from PyPI (if published)

```bash
pip install recall-cli
```

That's it! Now you can use `recall` from anywhere.

## Usage

### First Run

On first run, `recall` indexes your shell history (~1 minute depending on size):

```bash
recall "any query"
```

It parses `~/.bash_history` or `~/.zsh_history`, generates AI embeddings for semantic search, stores everything locally in SQLite, and returns results.

### Basic Usage

```bash
# Search for a docker command
recall "docker postgres"

# Get the SSH command you used last week
recall "ssh staging server"

# Find that curl with auth headers
recall "curl with Bearer token"
```

### Options

```bash
# Show more results
recall --limit 10 "your query"

# Force reindex your history
recall --init

# Use custom database location
recall --db /path/to/custom.db "query"
```

## How It Works

1. **Parse**: Reads your shell history file (`~/.bash_history` or `~/.zsh_history`)
2. **Embed**: Uses `sentence-transformers` (all-MiniLM-L6-v2 model) to convert commands into semantic embeddings
3. **Store**: Saves everything locally in SQLite at `~/.recall/history.db`
4. **Search**: Converts your natural language query to embeddings and finds similar commands using cosine similarity
5. **Return**: Shows top matches with confidence scores

Everything runs locally. No cloud, no privacy concerns, no API calls, no costs.

## Requirements

- Python 3.8+
- ~500MB for the embedding model (downloads on first run)
- Your shell history file

## Performance

- First indexing: ~1 minute (depends on history size)
- Subsequent searches: <1 second
- Database size: ~50MB per 10,000 commands

## Privacy

All processing is local. Your commands never leave your machine. Database stored at `~/.recall/history.db`.

## Limitations

- Works with bash and zsh history
- First run downloads the embedding model (~500MB)
- Search quality depends on how descriptive your query is

## Development

Want to contribute? Ideas for improvements:

- Fish shell support
- fzf integration for interactive selection
- Command execution directly from recall
- Analytics/stats on your most used commands
- Filtering by date ranges
- Tags/categories for commands

## Troubleshooting

### "recall: command not found"

Make sure the installation directory is in your PATH. After installing, you may need to restart your terminal or run:

```bash
hash -r  # Refresh command cache
```

### "No shell history found"

Make sure you have a `.bash_history` or `.zsh_history` file in your home directory. If using zsh, ensure history is enabled in your `.zshrc`:

```bash
# Add to ~/.zshrc
HISTFILE=~/.zsh_history
HISTSIZE=10000
SAVEHIST=10000
setopt SHARE_HISTORY
```

### Slow first run

The first run downloads the AI model (~500MB) and indexes your history. This is normal and only happens once.

## Contributing

Found a bug? Have an idea? Contributions welcome!

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

See [SHARING.md](SHARING.md) for details on how to share your own version.

## License

MIT

## Feedback

Built because developers deserve better shell history search. Try it and let me know what you think!

**Want to share this tool?** Check out [SHARING.md](SHARING.md) for multiple free ways to distribute it.

---

**Pro tip**: Add this to your shell config for faster access:
```bash
# In ~/.bashrc or ~/.zshrc
alias r="recall"
```

Then just: `r "your query"`
