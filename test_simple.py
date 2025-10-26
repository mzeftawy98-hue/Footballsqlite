#!/usr/bin/env python3
"""
Simple test version without external dependencies
"""

import sqlite3
import os
from datetime import datetime

def test_basic_functionality():
    print("🧪 Testing basic Python functionality...")
    print(f"✅ Python is working!")
    print(f"✅ Current directory: {os.getcwd()}")
    print(f"✅ Current time: {datetime.now()}")
    
    # Test SQLite (built into Python)
    print("\n🗄️  Testing SQLite database creation...")
    try:
        conn = sqlite3.connect("test_football.db")
        cursor = conn.cursor()
        
        # Create a simple table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS test_matches (
                id INTEGER PRIMARY KEY,
                home_team TEXT,
                away_team TEXT,
                match_date TEXT
            )
        ''')
        
        # Insert a test record
        cursor.execute('''
            INSERT INTO test_matches (home_team, away_team, match_date)
            VALUES (?, ?, ?)
        ''', ("Manchester United", "Liverpool", "2024-01-15"))
        
        conn.commit()
        
        # Read the record back
        cursor.execute("SELECT * FROM test_matches")
        results = cursor.fetchall()
        
        print(f"✅ Database created and test data inserted!")
        print(f"✅ Retrieved {len(results)} records from database")
        for record in results:
            print(f"   - {record[1]} vs {record[2]} on {record[3]}")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
    
    # Test environment variable loading
    print("\n🔐 Testing environment variable loading...")
    api_key = os.getenv('RAPIDAPI_KEY')
    if api_key:
        print(f"✅ API key found: {api_key[:10]}...")
    else:
        print("❌ No API key found in environment")
        print("   Make sure your .env file contains: RAPIDAPI_KEY=your_key_here")

if __name__ == "__main__":
    test_basic_functionality()
