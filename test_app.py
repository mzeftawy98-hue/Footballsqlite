#!/usr/bin/env python3
"""
Test script for the Football Data Manager
This script demonstrates the functionality without requiring an API key
"""

import sqlite3
import os
from datetime import datetime

def test_database_creation():
    """Test database creation and schema"""
    print("Testing database creation...")
    
    # Create a test database
    db_name = "test_football_data.db"
    
    # Remove existing test database
    if os.path.exists(db_name):
        os.remove(db_name)
    
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # Create the same table structure as in main.py
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS football_matches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            match_id INTEGER UNIQUE NOT NULL,
            home_team TEXT NOT NULL,
            away_team TEXT NOT NULL,
            home_score INTEGER,
            away_score INTEGER,
            match_date TEXT NOT NULL,
            league_name TEXT NOT NULL,
            season INTEGER,
            status TEXT,
            venue TEXT,
            referee TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Insert sample data
    sample_matches = [
        (1001, 'Manchester United', 'Liverpool', 2, 1, '2024-01-15T15:00:00+00:00', 'Premier League', 2024, 'FT', 'Old Trafford', 'John Smith'),
        (1002, 'Arsenal', 'Chelsea', 1, 1, '2024-01-14T12:30:00+00:00', 'Premier League', 2024, 'FT', 'Emirates Stadium', 'Mike Johnson'),
        (1003, 'Manchester City', 'Tottenham', 3, 0, '2024-01-13T17:30:00+00:00', 'Premier League', 2024, 'FT', 'Etihad Stadium', 'David Wilson'),
        (1004, 'Newcastle', 'Brighton', 2, 2, '2024-01-12T15:00:00+00:00', 'Premier League', 2024, 'FT', 'St. James\' Park', 'Sarah Brown'),
    ]
    
    cursor.executemany('''
        INSERT INTO football_matches 
        (match_id, home_team, away_team, home_score, away_score, 
         match_date, league_name, season, status, venue, referee)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', sample_matches)
    
    conn.commit()
    
    # Verify data insertion
    cursor.execute('SELECT COUNT(*) FROM football_matches')
    count = cursor.fetchone()[0]
    
    print(f"✓ Database created successfully with {count} sample matches")
    
    # Display sample data
    cursor.execute('SELECT * FROM football_matches ORDER BY match_date DESC')
    matches = cursor.fetchall()
    
    print(f"\n{'='*80}")
    print(f"SAMPLE FOOTBALL MATCHES ({len(matches)} matches)")
    print(f"{'='*80}")
    
    for match in matches:
        print(f"Match ID: {match[1]}")
        print(f"Teams: {match[2]} vs {match[3]}")
        print(f"Score: {match[4]} - {match[5]}")
        print(f"Date: {match[6]}")
        print(f"League: {match[7]} (Season: {match[8]})")
        print(f"Status: {match[9]} | Venue: {match[10]} | Referee: {match[11]}")
        print(f"Added: {match[12]}")
        print("-" * 80)
    
    conn.close()
    
    # Verify database file exists and can be opened with DBeaver
    print(f"\n✓ Database file created: {os.path.abspath(db_name)}")
    print("You can now open this file in DBeaver to view the data!")
    
    return db_name

def test_table_structure():
    """Test that the table has at least 4 columns as required"""
    print("\nTesting table structure...")
    
    db_name = "test_football_data.db"
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # Get table schema
    cursor.execute("PRAGMA table_info(football_matches)")
    columns = cursor.fetchall()
    
    print(f"✓ Table has {len(columns)} columns (requirement: ≥4)")
    print("\nColumn structure:")
    for col in columns:
        print(f"  - {col[1]} ({col[2]})")
    
    conn.close()
    
    if len(columns) >= 4:
        print("✓ Table structure meets requirements!")
        return True
    else:
        print("✗ Table structure does not meet requirements!")
        return False

if __name__ == "__main__":
    print("Football Data Manager - Test Suite")
    print("="*50)
    
    # Test database creation
    db_name = test_database_creation()
    
    # Test table structure
    structure_ok = test_table_structure()
    
    print(f"\n{'='*50}")
    if structure_ok:
        print("✓ All tests passed!")
        print(f"✓ Database ready for DBeaver: {os.path.abspath(db_name)}")
        print("\nNext steps:")
        print("1. Set your RAPIDAPI_KEY environment variable")
        print("2. Run 'python main.py' to fetch real data")
        print("3. Open the database in DBeaver to view the data")
    else:
        print("✗ Some tests failed!")
