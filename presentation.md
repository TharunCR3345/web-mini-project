# News Aggregator: AI-Powered News Aggregation Web App

---

## Agenda

- Introduction
- Project Overview
- Key Features
- Technology Stack & Architecture
- Installation & Setup
- Usage & Demo
- Challenges & Future Enhancements
- Conclusion
- Q&A

---

## Introduction

- **Project Name**: News Aggregator
- **Type**: Flask-based web application
- **Purpose**: Aggregate, summarize, and categorize news articles from various sources using AI
- **Author**: [Your Name]
- **Date**: [Current Date]

---

## Project Overview

- A dynamic web application that collects news from RSS feeds
- Utilizes AI models for automatic summarization and categorization
- Provides a user-friendly web interface for browsing news
- Includes real-time updates and a chatbot for querying articles
- Stores data in SQLite database with scheduled fetching

---

## Key Features

- **News Scraping**: Collects news from RSS feeds using custom parsers
- **AI Summarization**: Automatically generates concise summaries of articles
- **AI Categorization**: Classifies articles into relevant topics (e.g., Politics, Technology, Sports)
- **Web Interface**: Responsive UI with filtering, search, and pagination
- **Database Storage**: Persistent storage using SQLite
- **Scheduling**: Automated news fetching every 30 seconds
- **Chatbot**: AI-powered assistant for querying articles
- **Real-time Updates**: Polling mechanism for live news updates

---

## Technology Stack

- **Backend**: Python Flask
- **Database**: SQLite
- **AI/ML**: Custom AI models for summarization and categorization
- **Scraping**: Scrapy framework, RSS parsing
- **Frontend**: HTML, CSS, JavaScript (Jinja2 templates)
- **Scheduling**: APScheduler
- **Deployment**: Render/Heroku (Python support)
- **Other**: SQLAlchemy for ORM, Logging

---

## Architecture

- **app.py**: Main Flask application with routes for web interface and API
- **models.py**: Database models using SQLAlchemy
- **pipeline.py**: Data processing pipeline for scraping, summarizing, categorizing
- **scrapers/**: Modules for RSS parsing and web scraping
- **ai/**: AI modules for summarization and categorization
- **scheduler.py**: Background scheduler for periodic news fetching
- **templates/**: HTML templates for web pages
- **static/**: CSS and JS files for styling and interactivity

---

## Installation & Setup

1. Clone the repository
2. Create virtual environment (optional)
3. Install dependencies: `pip install -r requirements.txt`
4. Set up environment variables (optional)
5. Run the application: `python app.py`
6. Access at `http://localhost:5000`

---

## Usage

- Browse news articles on the main page
- Filter by category, search terms, source, date range
- View full article details by clicking titles
- Use the chatbot to query articles
- Articles update automatically every 30 seconds

---

## Demo

- **Main Page**: List of articles with pagination and filters
- **Article Detail**: Full article view with summary and metadata
- **Chatbot**: Interactive AI assistant for news queries
- **Real-time Updates**: New articles appear without page refresh

---

## Challenges Faced

- Integrating AI models for summarization and categorization
- Handling real-time updates and polling efficiently
- Managing database performance with frequent inserts
- Ensuring responsive web interface across devices
- Scheduling background tasks in a web application

---

## Future Enhancements

- Add more news sources (APIs, additional RSS feeds)
- Improve AI models with larger datasets and fine-tuning
- Implement user accounts and personalized news feeds
- Add social sharing and commenting features
- Deploy to production with Postgres database
- Mobile app version

---

## Conclusion

- Successfully built a comprehensive news aggregation platform
- Demonstrates integration of web scraping, AI, and web development
- Provides valuable tool for staying updated with news
- Room for expansion and improvement in future iterations

---

## Q&A

Thank you for your attention!

Questions?
