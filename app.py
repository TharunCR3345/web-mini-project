from flask import Flask, render_template, request, jsonify, redirect
from models import Session, Article, init_db
from logger import logger
from scheduler import start_scheduler
from pipeline import run_pipeline
# Status functions removed as status.py was deleted
from datetime import datetime, timedelta
import math
import threading
import atexit
import os

def get_pages_list(page, total_pages, max_display=7):
    if total_pages <= max_display:
        return list(range(1, total_pages + 1))
    pages = []
    half = max_display // 2
    start = max(1, page - half)
    end = min(total_pages, page + half)
    if end - start + 1 < max_display:
        if start == 1:
            end = min(total_pages, start + max_display - 1)
        elif end == total_pages:
            start = max(1, end - max_display + 1)
    for p in range(start, end + 1):
        pages.append(p)
    if start > 1:
        pages.insert(0, 1)
        if start > 2:
            pages.insert(1, '...')
    if end < total_pages:
        if end < total_pages - 1:
            pages.append('...')
        pages.append(total_pages)
    return pages

app = Flask(__name__)
init_db()
scheduler = start_scheduler()
atexit.register(lambda: scheduler.shutdown())

@app.route('/')
def index():
    page = int(request.args.get('page', 1))
    per_page = 10
    category = request.args.get('category', '')
    search = request.args.get('search', '')
    source = request.args.get('source', '')
    from_date = request.args.get('from_date', '')
    to_date = request.args.get('to_date', '')

    session = Session()
    query = session.query(Article)

    if category:
        query = query.filter(Article.category == category)
    if search:
        query = query.filter(Article.title.contains(search) | Article.summary.contains(search))
    if source:
        query = query.filter(Article.source == source)
    if from_date:
        from_dt = datetime.strptime(from_date, '%Y-%m-%d')
        query = query.filter(Article.date >= from_dt)
    if to_date:
        to_dt = datetime.strptime(to_date, '%Y-%m-%d') + timedelta(days=1)
        query = query.filter(Article.date < to_dt)

    query = query.order_by(Article.date.desc().nullslast())

    total_articles = query.count()
    total_pages = math.ceil(total_articles / per_page)

    articles = query.offset((page-1)*per_page).limit(per_page).all()
    session.close()

    latest_date = articles[0].date.isoformat() if articles else datetime.now().isoformat()

    pages_list = get_pages_list(page, total_pages)

    return render_template('index.html', articles=articles, category=category, search=search, source=source, from_date=from_date, to_date=to_date, latest_date=latest_date, page=page, total_pages=total_pages, pages_list=pages_list)

@app.route('/api/articles')
def api_articles():
    page = int(request.args.get('page', 1))
    per_page = 10
    category = request.args.get('category', '')
    search = request.args.get('search', '')
    source = request.args.get('source', '')
    from_date = request.args.get('from_date', '')
    to_date = request.args.get('to_date', '')
    since = request.args.get('since', '')

    session = Session()
    query = session.query(Article)

    if category:
        query = query.filter(Article.category == category)
    if search:
        query = query.filter(Article.title.contains(search) | Article.summary.contains(search))
    if source:
        query = query.filter(Article.source == source)
    if from_date:
        from_dt = datetime.strptime(from_date, '%Y-%m-%d')
        query = query.filter(Article.date >= from_dt)
    if to_date:
        to_dt = datetime.strptime(to_date, '%Y-%m-%d') + timedelta(days=1)
        query = query.filter(Article.date < to_dt)
    if since:
        since_dt = datetime.fromisoformat(since)
        query = query.filter(Article.date > since_dt)

    query = query.order_by(Article.date.desc().nullslast())

    if since:
        # For polling, return all new articles without pagination
        articles = query.all()
    else:
        articles = query.offset((page-1)*per_page).limit(per_page).all()

    session.close()

    result = [{
        'id': a.id,
        'title': a.title,
        'summary': a.summary,
        'source': a.source,
        'category': a.category,
        'date': a.date.isoformat() if a.date else '',
        'url': a.url,
        'image_url': a.image_url
    } for a in articles]

    return jsonify(result)

@app.route('/article/<article_id>')
def article_detail(article_id):
    session = Session()
    article = session.query(Article).filter_by(id=article_id).first()
    session.close()
    if not article:
        return "Article not found", 404
    return render_template('article.html', article=article)

@app.route('/refresh')
def refresh():
    run_pipeline()
    return redirect('/')

@app.route('/manage')
def manage():
    page = int(request.args.get('page', 1))
    per_page = 10
    category = request.args.get('category', '')
    search = request.args.get('search', '')
    source = request.args.get('source', '')
    from_date = request.args.get('from_date', '')
    to_date = request.args.get('to_date', '')

    session = Session()
    query = session.query(Article)

    if category:
        query = query.filter(Article.category == category)
    if search:
        query = query.filter(Article.title.contains(search) | Article.summary.contains(search))
    if source:
        query = query.filter(Article.source == source)
    if from_date:
        from_dt = datetime.strptime(from_date, '%Y-%m-%d')
        query = query.filter(Article.date >= from_dt)
    if to_date:
        to_dt = datetime.strptime(to_date, '%Y-%m-%d') + timedelta(days=1)
        query = query.filter(Article.date < to_dt)

    query = query.order_by(Article.date.desc().nullslast())

    total_articles = query.count()
    total_pages = math.ceil(total_articles / per_page)

    articles = query.offset((page-1)*per_page).limit(per_page).all()
    session.close()

    latest_date = articles[0].date.isoformat() if articles else datetime.now().isoformat()

    pages_list = get_pages_list(page, total_pages)

    return render_template('manage.html', articles=articles, category=category, search=search, source=source, from_date=from_date, to_date=to_date, latest_date=latest_date, page=page, total_pages=total_pages, pages_list=pages_list)

@app.route('/edit/<article_id>', methods=['GET', 'POST'])
def edit_article(article_id):
    session = Session()
    article = session.query(Article).filter_by(id=article_id).first()
    if not article:
        session.close()
        return "Article not found", 404

    if request.method == 'POST':
        article.title = request.form.get('title', article.title)
        article.summary = request.form.get('summary', article.summary)
        article.category = request.form.get('category', article.category)
        article.source = request.form.get('source', article.source)
        article.url = request.form.get('url', article.url)
        article.image_url = request.form.get('image_url', article.image_url)
        date_str = request.form.get('date', '')
        if date_str:
            try:
                article.date = datetime.strptime(date_str, '%Y-%m-%d')
            except ValueError:
                pass  # Keep original date if invalid
        session.commit()
        session.close()
        return redirect('/manage')

    session.close()
    return render_template('edit.html', article=article)

@app.route('/delete/<article_id>', methods=['POST'])
def delete_article(article_id):
    session = Session()
    article = session.query(Article).filter_by(id=article_id).first()
    if article:
        session.delete(article)
        session.commit()
    session.close()
    return redirect('/manage')



@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    message = data.get('message', '').lower()
    
    session = Session()
    # Simple keyword search in articles
    query = session.query(Article).filter(
        Article.title.ilike(f'%{message}%') | 
        Article.summary.ilike(f'%{message}%') |
        Article.category.ilike(f'%{message}%')
    ).order_by(Article.date.desc()).limit(3).all()
    
    if query:
        response = "Here are some relevant recent articles:\n\n"
        for art in query:
            date_str = art.date.strftime('%Y-%m-%d') if art.date else 'N/A'
            response += f"• {art.title}\n  Source: {art.source} | Category: {art.category} | Date: {date_str}\n  Summary: {art.summary[:150]}...\n\n"
        response += "Ask more questions for details!"
    else:
        # Fallback responses based on keywords
        if any(word in message for word in ['news', 'articles', 'today']):
            response = "Latest news is being aggregated. Check the main page for updates or ask about a specific topic!"
        elif any(word in message for word in ['hello', 'hi', 'hey']):
            response = "Hello! I'm your AI news assistant. I can help you find articles on various topics. What news are you interested in?"
        elif any(word in message for word in ['politics', 'election', 'government']):
            response = "For politics news, try filtering by 'Politics' category on the main page. Recent topics include elections and policy updates."
        elif any(word in message for word in ['tech', 'technology', 'ai']):
            response = "Tech news covers AI advancements, gadgets, and more. Check the 'Technology' category for the latest."
        else:
            response = "I couldn't find specific articles matching your query. Try asking about news categories like politics, tech, or sports!"
    
    session.close()
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
