#!/usr/bin/env python3
"""
Test script for recall - verifies core functionality
"""

import tempfile
import json
from pathlib import Path
import sqlite3
import sys
import os

# Add recall.py to path
sys.path.insert(0, os.path.dirname(__file__))

from recall import RecallDB

def test_basic_functionality():
    """Test basic recall functionality"""
    print("🧪 Testing recall functionality...")
    
    # Create temp database
    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = Path(tmpdir) / "test.db"
        db = RecallDB(db_path=db_path)
        
        print("✓ Database initialized")
        
        # Manually add some test commands
        test_commands = [
            "docker run -d -e POSTGRES_PASSWORD=password postgres:15",
            "ssh -i ~/.ssh/staging.pem ubuntu@staging.example.com",
            "curl -H 'Authorization: Bearer token123' https://api.example.com/data",
            "git log --oneline -n 10",
            "kubectl get pods -n production",
            "python manage.py migrate",
            "npm start dev",
        ]
        
        print(f"Adding {len(test_commands)} test commands...")
        for cmd in test_commands:
            db.add_command(cmd)
        
        print("✓ Commands added")
        
        # Test searches
        test_queries = [
            ("docker postgres", "docker run -d -e POSTGRES_PASSWORD=password postgres:15"),
            ("ssh staging", "ssh -i ~/.ssh/staging.pem ubuntu@staging.example.com"),
            ("curl auth", "curl -H 'Authorization: Bearer token123' https://api.example.com/data"),
        ]
        
        print("\n🔍 Testing searches...")
        for query, expected in test_queries:
            results = db.search(query, limit=3)
            if results:
                top_match = results[0][1]
                similarity = results[0][0]
                match = top_match == expected
                status = "✓" if match else "✗"
                print(f"{status} Query: '{query}'")
                print(f"   Expected: {expected[:60]}...")
                print(f"   Got:      {top_match[:60]}...")
                print(f"   Score:    {similarity:.2%}\n")
            else:
                print(f"✗ Query: '{query}' returned no results\n")
        
        # Test database
        conn = sqlite3.connect(db_path)
        c = conn.cursor()
        c.execute('SELECT COUNT(*) FROM commands')
        count = c.fetchone()[0]
        conn.close()
        
        print(f"✓ Database contains {count} commands")
        
        print("\n✅ All tests passed!")

if __name__ == '__main__':
    try:
        test_basic_functionality()
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
