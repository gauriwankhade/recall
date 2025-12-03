# How to Share Recall with Others

This guide covers multiple free ways to share your `recall` tool with others.

## Option 1: GitHub (Recommended - Easiest)

This is the simplest and most popular way to share open-source tools.

### Steps:

1. **Create a GitHub account** (if you don't have one): https://github.com
2. **Create a new repository**:
   - Go to https://github.com/new
   - Name it `recall` or `recall-cmd`
   - Make it **Public** (so others can use it)
   - Don't initialize with README (you already have one)
   - Click "Create repository"

3. **Push your code**:
   ```bash
   cd /Users/gaurianilwankhade/Desktop/workspace/fun-projects/recall-cmd
   git init
   git add .
   git commit -m "Initial commit: recall CLI tool"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/recall.git
   git push -u origin main
   ```

4. **Update README.md** with your GitHub URL:
   - Replace `https://github.com/yourusername/recall` with your actual URL

5. **Share the installation command**:
   ```bash
   pip install git+https://github.com/YOUR_USERNAME/recall.git
   ```
   Or for editable install:
   ```bash
   git clone https://github.com/YOUR_USERNAME/recall.git
   cd recall
   pip install -e .
   ```

### Benefits:
- ✅ Free forever
- ✅ Easy for users to install
- ✅ Version control
- ✅ Issue tracking
- ✅ Community contributions

---

## Option 2: PyPI (Python Package Index)

This makes your tool installable via `pip install recall-cli` - very professional!

### Steps:

1. **Create PyPI accounts** (free):
   - TestPyPI: https://test.pypi.org/account/register/
   - PyPI: https://pypi.org/account/register/

2. **Install build tools**:
   ```bash
   pip install build twine
   ```

3. **Build the package**:
   ```bash
   cd /Users/gaurianilwankhade/Desktop/workspace/fun-projects/recall-cmd
   python3 -m build
   ```
   This creates `dist/` folder with `.whl` and `.tar.gz` files.

4. **Test on TestPyPI first**:
   ```bash
   python3 -m twine upload --repository testpypi dist/*
   ```
   Test installation:
   ```bash
   pip install -i https://test.pypi.org/simple/ recall-cli
   ```

5. **Upload to real PyPI**:
   ```bash
   python3 -m twine upload dist/*
   ```

6. **Users can now install**:
   ```bash
   pip install recall-cli
   ```

### Benefits:
- ✅ Professional installation method
- ✅ Works with `pip install`
- ✅ Version management
- ✅ Free forever

### Note:
- Package name `recall-cli` is used because `recall` might be taken
- You'll need to update version in `setup.py` for each release

---

## Option 3: Direct Script Installation

For users who want the simplest possible install.

### Create a one-liner installer:

Add this to your README:

```bash
# One-line install
curl -sSL https://raw.githubusercontent.com/YOUR_USERNAME/recall/main/install.sh | bash
```

Or even simpler Python one-liner:

```bash
python3 -c "$(curl -fsSL https://raw.githubusercontent.com/YOUR_USERNAME/recall/main/install.sh)"
```

### Benefits:
- ✅ Super simple for users
- ✅ No git clone needed
- ✅ Works immediately

---

## Option 4: Homebrew (macOS)

For macOS users, Homebrew is very popular.

### Steps:

1. **Create a Homebrew formula** (create a file `recall.rb`):
   ```ruby
   class Recall < Formula
     desc "Search your shell history in plain English"
     homepage "https://github.com/YOUR_USERNAME/recall"
     url "https://github.com/YOUR_USERNAME/recall/archive/refs/tags/v0.1.0.tar.gz"
     sha256 "YOUR_SHA256_HASH"
     license "MIT"
   
     depends_on "python@3.11"
   
     def install
       system "python3", "-m", "pip", "install", *std_pip_args, "."
     end
   
     test do
       system "#{bin}/recall", "--help"
     end
   end
   ```

2. **Create a tap** (your own Homebrew repository):
   ```bash
   # Create a new repo: homebrew-recall
   # Add the formula there
   ```

3. **Users install via**:
   ```bash
   brew install YOUR_USERNAME/recall/recall
   ```

### Benefits:
- ✅ Popular on macOS
- ✅ Easy updates
- ✅ Professional

---

## Recommended Approach

**Start with GitHub (Option 1)** - it's the easiest and most common. Then add PyPI (Option 2) if you want professional distribution.

### Quick Start Checklist:

- [ ] Create GitHub repository
- [ ] Push code to GitHub
- [ ] Update README with correct URLs
- [ ] Test installation from GitHub
- [ ] (Optional) Publish to PyPI
- [ ] Share the GitHub link!

---

## Example Installation Instructions for Users

Once you have GitHub set up, users can install with:

```bash
# Method 1: Direct pip install from GitHub
pip install git+https://github.com/YOUR_USERNAME/recall.git

# Method 2: Clone and install
git clone https://github.com/YOUR_USERNAME/recall.git
cd recall
pip install -e .

# Method 3: Use install script
curl -sSL https://raw.githubusercontent.com/YOUR_USERNAME/recall/main/install.sh | bash
```

All methods are free and work great!

