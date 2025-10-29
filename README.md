# Web Mini Project: News Aggregator

A Flask-based web application for aggregating, summarizing, and categorizing news articles from various sources using AI-powered tools.

## Features

- **News Scraping**: Collects news from RSS feeds using RSS parser.
- **AI Summarization**: Automatically summarizes articles using AI models.
- **AI Categorization**: Categorizes news articles into relevant topics.
- **Web Interface**: Simple web UI to view aggregated news with real-time updates.
- **Database Storage**: Stores news in SQLite databases.
- **Scheduling**: Supports scheduled news fetching every 30 seconds.
- **Chatbot**: AI-powered chatbot for querying articles.

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/TharunCR3345/Web_Analytic_mini_projrct1.git
   cd Web_Analytic_mini_projrct1
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set up environment variables (optional, defaults in config.py):
   - Copy `.env.example` to `.env` and update as needed.

5. Run the application:
   ```
   python app.py
   ```

6. Open your browser to `http://localhost:5000`.

## Usage

- Access the web interface to view news articles.
- Articles are fetched and updated every 30 seconds automatically.
- Use filters for category, search, source, date range.
- Click on article titles for full details.
- Use the chatbot to query articles.

## Project Structure

- `app.py`: Main Flask application.
- `ai/`: AI modules for summarization and categorization.
- `scrapers/`: Scraping modules for RSS content.
- `templates/`: HTML templates for the web UI.
- `static/`: CSS and other static files.
- `config.py`: Configuration settings.
- `models.py`: Database models.
- `pipeline.py`: Data processing pipeline.
- `scheduler.py`: Background scheduler for fetching.
- `logger.py`: Logging setup.
- `.env`: Environment variables (create from .env.example).

## Deployment

This is a dynamic Flask app, so GitHub Pages (static hosting) is not suitable. Use a platform that supports Python/Flask:

### Render (Free Tier Recommended)

1. Sign up at [render.com](https://render.com).
2. Connect your GitHub repo.
3. Create a new Web Service, select Python.
4. Set build command: `pip install -r requirements.txt`
5. Set start command: `python app.py`
6. Add environment variables (e.g., DATABASE_URL for Postgres if needed).
7. Deploy.

For production, consider using Postgres instead of SQLite (update config.py and models.py).

### Heroku (Alternative)

1. Install Heroku CLI.
2. `heroku create your-app-name`
3. `git push heroku main`
4. Set config vars if needed.

## Contributing

Feel free to submit issues or pull requests.

## License

This project is licensed under the MIT License. See LICENSE for details.

## Author

Tharun C R - [GitHub](https://github.com/TharunCR3345)
