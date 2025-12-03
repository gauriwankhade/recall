#!/usr/bin/env python3
"""
Recall - Search your shell history in plain English.
Describe what you were doing, get the command back.
"""

import os
import sqlite3
import json
import sys
from pathlib import Path
from datetime import datetime
import subprocess
import argparse

try:
    from sentence_transformers import SentenceTransformer
    import numpy as np
except ImportError:
    print("Installing required packages...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "sentence-transformers", "numpy"])
    from sentence_transformers import SentenceTransformer
    import numpy as np


class RecallDB:
    def __init__(self, db_path=None):
        if db_path is None:
            db_path = Path.home() / ".recall" / "history.db"
        
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.init_db()
        
        # Load embedding model
        print("Loading AI model (first time takes ~1min)...", file=sys.stderr)
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
    
    def init_db(self):
        """Initialize database schema"""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS commands (
                id INTEGER PRIMARY KEY,
                command TEXT NOT NULL,
                embedding TEXT,
                timestamp INTEGER,
                indexed_at INTEGER
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS index_state (
                id INTEGER PRIMARY KEY,
                last_indexed_line INTEGER DEFAULT 0
            )
        ''')
        conn.commit()
        conn.close()
    
    def get_shell_history_path(self):
        """Get the path to shell history file"""
        bash_history = Path.home() / ".bash_history"
        zsh_history = Path.home() / ".zsh_history"
        
        if zsh_history.exists():
            return zsh_history
        return bash_history
    
    def parse_zsh_history(self, path):
        """Parse zsh history format"""
        commands = []
        try:
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    if line.startswith(':'):
                        parts = line.split(';', 1)
                        if len(parts) > 1:
                            cmd = parts[1].strip()
                            if cmd:
                                commands.append(cmd)
                    else:
                        if line.strip():
                            commands.append(line.strip())
        except Exception as e:
            print(f"Error parsing zsh history: {e}", file=sys.stderr)
        return commands
    
    def parse_bash_history(self, path):
        """Parse bash history format"""
        commands = []
        try:
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    cmd = line.strip()
                    if cmd:
                        commands.append(cmd)
        except Exception as e:
            print(f"Error parsing bash history: {e}", file=sys.stderr)
        return commands
    
    def index_history(self, force=False):
        """Index shell history into database"""
        history_path = self.get_shell_history_path()
        
        if not history_path.exists():
            print(f"No shell history found at {history_path}", file=sys.stderr)
            return
        
        print(f"Indexing shell history from {history_path}...", file=sys.stderr)
        
        # Parse history based on shell type
        if 'zsh' in str(history_path):
            commands = self.parse_zsh_history(history_path)
        else:
            commands = self.parse_bash_history(history_path)
        
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        # Get existing command count
        c.execute('SELECT COUNT(*) FROM commands')
        existing_count = c.fetchone()[0]
        
        if not force and existing_count > 0:
            print(f"Database already has {existing_count} commands. Skipping full reindex.", file=sys.stderr)
            conn.close()
            return
        
        # Clear old data if forcing
        if force:
            c.execute('DELETE FROM commands')
        
        # Filter out duplicates and empty commands
        unique_commands = []
        seen = set()
        for cmd in reversed(commands):  # Process from newest to oldest
            if cmd and cmd not in seen and len(cmd) > 2:
                seen.add(cmd)
                unique_commands.append(cmd)
        
        print(f"Found {len(unique_commands)} unique commands", file=sys.stderr)
        
        # Generate embeddings and store
        batch_size = 100
        for i in range(0, len(unique_commands), batch_size):
            batch = unique_commands[i:i+batch_size]
            embeddings = self.model.encode(batch)
            
            for cmd, embedding in zip(batch, embeddings):
                embedding_json = json.dumps(embedding.tolist())
                c.execute('''
                    INSERT INTO commands (command, embedding, timestamp, indexed_at)
                    VALUES (?, ?, ?, ?)
                ''', (cmd, embedding_json, int(datetime.now().timestamp()), int(datetime.now().timestamp())))
            
            conn.commit()
            print(f"Indexed {min(i + batch_size, len(unique_commands))}/{len(unique_commands)} commands", file=sys.stderr)
        
        conn.commit()
        conn.close()
        print("✓ History indexed successfully", file=sys.stderr)
    
    def search(self, query, limit=5):
        """Search for commands using semantic similarity"""
        # Generate embedding for query
        query_embedding = self.model.encode(query)
        query_embedding_np = np.array(query_embedding)
        
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        # Get all commands and their embeddings
        c.execute('SELECT id, command, embedding FROM commands')
        results = []
        
        for row_id, command, embedding_json in c.fetchall():
            try:
                embedding = np.array(json.loads(embedding_json))
                # Calculate cosine similarity
                similarity = np.dot(query_embedding_np, embedding) / (
                    np.linalg.norm(query_embedding_np) * np.linalg.norm(embedding)
                )
                results.append((similarity, command))
            except Exception as e:
                continue
        
        conn.close()
        
        # Sort by similarity and return top results
        results.sort(reverse=True)
        return results[:limit]
    
    def add_command(self, command):
        """Manually add a command"""
        embedding = self.model.encode([command])[0]
        embedding_json = json.dumps(embedding.tolist())
        
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''
            INSERT INTO commands (command, embedding, timestamp, indexed_at)
            VALUES (?, ?, ?, ?)
        ''', (command, embedding_json, int(datetime.now().timestamp()), int(datetime.now().timestamp())))
        conn.commit()
        conn.close()


def main():
    parser = argparse.ArgumentParser(
        description='Recall - Search your shell history in plain English',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  recall "docker command for postgres"
  recall "how to ssh into staging"
  recall "curl with auth headers"
  recall --init  (force reindex)
        '''
    )
    
    parser.add_argument('query', nargs='?', help='What were you doing?')
    parser.add_argument('--init', action='store_true', help='Force reindex shell history')
    parser.add_argument('--limit', type=int, default=5, help='Number of results to show')
    parser.add_argument('--db', help='Custom database path')
    
    args = parser.parse_args()
    
    db = RecallDB(args.db)
    
    if args.init:
        db.index_history(force=True)
        return
    
    if not args.query:
        # Check if db is empty
        conn = sqlite3.connect(db.db_path)
        c = conn.cursor()
        c.execute('SELECT COUNT(*) FROM commands')
        count = c.fetchone()[0]
        conn.close()
        
        if count == 0:
            print("📚 Indexing your shell history for the first time...")
            db.index_history()
        
        parser.print_help()
        return
    
    # Check if we need to index first
    conn = sqlite3.connect(db.db_path)
    c = conn.cursor()
    c.execute('SELECT COUNT(*) FROM commands')
    count = c.fetchone()[0]
    conn.close()
    
    if count == 0:
        print("📚 Indexing your shell history for the first time...", file=sys.stderr)
        db.index_history()
    
    # Search
    results = db.search(args.query, limit=args.limit)
    
    if not results:
        print("No commands found.", file=sys.stderr)
        return
    
    print("\n🔍 Top matches:\n")
    for i, (similarity, command) in enumerate(results, 1):
        confidence = int(similarity * 100)
        print(f"{i}. [{confidence}%] {command}")
    
    print()


if __name__ == '__main__':
    main()
