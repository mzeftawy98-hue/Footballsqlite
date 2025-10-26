# Football SQLite Database

This project fetches football data from the API-Football v3 API (via RapidAPI) and stores it in a SQLite database for analysis and viewing.

## Features

- Fetches live and recent football matches from API-Football v3
- Stores match data in SQLite database with comprehensive schema
- Displays match information in a formatted way
- Compatible with DBeaver for database viewing

## Setup

1. **Get API Key**: 
   - Visit [RapidAPI API-Football](https://rapidapi.com/api-sports/api/api-football/)
   - Subscribe to the API (free tier available)
   - Copy your API key

2. **Set Environment Variable**:
   ```bash
   # Windows PowerShell
   $env:RAPIDAPI_KEY="your_api_key_here"
   
   # Windows Command Prompt
   set RAPIDAPI_KEY=your_api_key_here
   
   # Linux/Mac
   export RAPIDAPI_KEY="your_api_key_here"
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**:
   ```bash
   python main.py
   ```

## Database Schema

The SQLite database contains a `football_matches` table with the following columns:

- `id`: Primary key (auto-increment)
- `match_id`: Unique match identifier from API
- `home_team`: Home team name
- `away_team`: Away team name
- `home_score`: Home team score
- `away_score`: Away team score
- `match_date`: Match date and time
- `league_name`: League name (e.g., Premier League)
- `season`: Season year
- `status`: Match status (e.g., FT, NS, LIVE)
- `venue`: Stadium/venue name
- `referee`: Match referee name
- `created_at`: Timestamp when record was added

## Viewing Data in DBeaver

1. Install [DBeaver](https://dbeaver.io/)
2. Open DBeaver and create a new SQLite connection
3. Browse to your `football_data.db` file
4. Navigate to the `football_matches` table to view the data

## API Information

- **API**: API-Football v3 via RapidAPI
- **Documentation**: https://rapidapi.com/api-sports/api/api-football/
- **Rate Limits**: Check your subscription plan for limits
- **Default League**: Premier League (ID: 39)

## Customization

You can modify the script to:
- Fetch different leagues by changing the `league_id`
- Fetch different seasons
- Add more match details
- Implement real-time data updates
