from flask import Flask, redirect, url_for, session, request
from authlib.integrations.flask_client import OAuth
from dotenv import load_dotenv
import os
from europeana import search_artwork
from mistral import analyze_artworks
from flask import render_template
import markdown
from database import SessionLocal, engine, Base
from crud import save_favorites, get_favorites
import re

load_dotenv()

app = Flask(__name__)
app.secret_key = "любой_случайный_текст"
Base.metadata.create_all(bind=engine)


oauth = OAuth(app)
google = oauth.register(
    name='google',
    client_id=os.getenv("CLIENT_ID"),
    client_secret = os.getenv("CLIENT_SECRET"),
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={'scope': 'openid email profile'}
)

@app.route('/')
def index():
    user = session.get('user')
    return render_template('index.html', user=user)

@app.route('/login')
def login():
    redirect_uri = url_for('callback', _external=True)
    return google.authorize_redirect(redirect_uri)

@app.route('/callback')
def callback():
    token = google.authorize_access_token()
    user = token['userinfo']
    session['user'] = user
    return redirect('/')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

@app.route('/search')
def search():
    user = session.get('user')
    if not user:
        return redirect('/login')
    return render_template('search.html')


@app.route('/result', methods=['POST'])
def result():
    user = session.get('user')
    if not user:
        return redirect('/login')
    query = request.form.get('query')
    items = search_artwork(query).get('items', [])
    analysis = analyze_artworks(items)
    analysis_html = markdown.markdown(analysis)
    clean_preview = re.sub(r'<[^>]+>', '', analysis_html).replace('\r\n', ' ').replace('\n', ' ')[:200]
    return render_template('result.html', query=query, analysis=analysis_html, preview=clean_preview)


@app.route('/save', methods=['POST'])
def save():
    user = session.get('user')
    if not user:
        return redirect('/login')

    query = request.form.get('query')
    preview = request.form.get('preview')

    db = SessionLocal()
    save_favorites(db, user['email'], query, preview)
    db.close()

    return redirect('/favorites')


@app.route('/favorites')
def favorites():
    user = session.get('user')
    if not user:
        return redirect('/login')

    db = SessionLocal()
    favs = get_favorites(db, user['email'])
    db.close()

    return render_template('favorites.html', favorites=favs, user=user)



if __name__ == '__main__':
    app.run(debug=True)


