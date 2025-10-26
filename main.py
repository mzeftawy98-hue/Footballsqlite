import requests
import sqlite3
import json
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class FootballDataManager:
    def __init__(self, api_key, db_name="football_data.db"):
        self.api_key = api_key
        self.db_name = db_name
        self.base_url = "https://api-football-v1.p.rapidapi.com/v3"
        self.headers = {
            'X-RapidAPI-Key': api_key,
            'X-RapidAPI-Host': 'api-football-v1.p.rapidapi.com'
        }
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database with football table"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Create football_matches table with comprehensive columns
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
        
        conn.commit()
        conn.close()
        print(f"Database '{self.db_name}' initialized successfully!")
    
    def fetch_live_matches(self):
        """Fetch live football matches from API-Football"""
        try:
            url = f"{self.base_url}/fixtures"
            params = {
                'live': 'all'
            }
            
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            
            data = response.json()
            return data.get('response', [])
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching live matches: {e}")
            return []
    
    def fetch_recent_matches(self, league_id=39, season=2024, last=10):
        """Fetch recent matches for a specific league"""
        try:
            url = f"{self.base_url}/fixtures"
            params = {
                'league': league_id,
                'season': season,
                'last': last
            }
            
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            
            data = response.json()
            return data.get('response', [])
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching recent matches: {e}")
            return []
    
    def save_match_to_db(self, match_data):
        """Save a single match to the database"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        try:
            # Extract match information
            match_id = match_data['fixture']['id']
            home_team = match_data['teams']['home']['name']
            away_team = match_data['teams']['away']['name']
            home_score = match_data['goals']['home']
            away_score = match_data['goals']['away']
            match_date = match_data['fixture']['date']
            league_name = match_data['league']['name']
            season = match_data['league']['season']
            status = match_data['fixture']['status']['short']
            venue = match_data['fixture']['venue']['name'] if match_data['fixture']['venue'] else 'Unknown'
            referee = match_data['fixture']['referee'] if match_data['fixture']['referee'] else 'Unknown'
            
            # Insert or update match data
            cursor.execute('''
                INSERT OR REPLACE INTO football_matches 
                (match_id, home_team, away_team, home_score, away_score, 
                 match_date, league_name, season, status, venue, referee)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (match_id, home_team, away_team, home_score, away_score, 
                  match_date, league_name, season, status, venue, referee))
            
            conn.commit()
            return True
            
        except Exception as e:
            print(f"Error saving match to database: {e}")
            return False
        finally:
            conn.close()
    
    def fetch_and_save_data(self, league_id=39, season=2024):
        """Fetch matches and save them to database"""
        print("Fetching recent matches...")
        matches = self.fetch_recent_matches(league_id, season)
        
        if not matches:
            print("No matches found or API error occurred")
            return
        
        print(f"Found {len(matches)} matches. Saving to database...")
        
        saved_count = 0
        for match in matches:
            if self.save_match_to_db(match):
                saved_count += 1
        
        print(f"Successfully saved {saved_count} matches to database!")
    
    def get_all_matches(self):
        """Retrieve all matches from database"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM football_matches 
            ORDER BY match_date DESC
        ''')
        
        matches = cursor.fetchall()
        conn.close()
        return matches
    
    def display_matches(self):
        """Display all matches in a formatted way"""
        matches = self.get_all_matches()
        
        if not matches:
            print("No matches found in database.")
            return
        
        print(f"\n{'='*80}")
        print(f"FOOTBALL MATCHES DATABASE ({len(matches)} matches)")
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

def main():
    # You need to get your API key from RapidAPI
    # Visit: https://rapidapi.com/api-sports/api/api-football/
    api_key = os.getenv('RAPIDAPI_KEY')
    
    if not api_key:
        print("Please set your RAPIDAPI_KEY environment variable")
        print("You can get your API key from: https://rapidapi.com/api-sports/api/api-football/")
        return
    
    # Initialize the football data manager
    manager = FootballDataManager(api_key)
    
    # Fetch and save recent Premier League matches (League ID: 39)
    print("Fetching Premier League matches...")
    manager.fetch_and_save_data(league_id=39, season=2024)
    
    # Display all matches
    manager.display_matches()

if __name__ == "__main__":
    main()
