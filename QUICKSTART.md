# Quick Start Guide

Get `recall` up and running in 2 minutes!

## Step 1: Install

Choose one method:

### Option A: From GitHub (if you've published it)
```bash
pip install git+https://github.com/YOUR_USERNAME/recall.git
```

### Option B: From local directory
```bash
cd /path/to/recall-cmd
pip install -e .
```

### Option C: Use install script
```bash
cd /path/to/recall-cmd
./install.sh
```

## Step 2: First Run

Run any query to trigger initial indexing:

```bash
recall "test"
```

This will:
- Download the AI model (~500MB, one-time)
- Index your shell history (~1 minute)
- Create database at `~/.recall/history.db`

## Step 3: Start Searching!

```bash
# Find docker commands
recall "docker postgres"

# Find SSH commands
recall "ssh staging"

# Find API calls
recall "curl with auth headers"
```

## Step 4: (Optional) Add Alias

Add to `~/.zshrc` or `~/.bashrc`:

```bash
alias r="recall"
```

Then use: `r "your query"`

## That's It! 🎉

You're ready to search your shell history in plain English.

## Troubleshooting

**Command not found?**
- Restart your terminal
- Or run: `hash -r`

**No results?**
- Make sure you have shell history: `ls ~/.zsh_history` or `ls ~/.bash_history`
- Try: `recall --init` to force reindex

**Slow?**
- First run is slow (downloading model + indexing)
- Subsequent searches are instant!

## Next Steps

- Read the full [README.md](README.md) for all features
- Check [SHARING.md](SHARING.md) to share with others
- Run `recall --help` for all options

