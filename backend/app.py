import os
import requests
from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

TMDB_API_KEY = os.getenv('TMDB_API_KEY')
BASE_URL = 'https://api.themoviedb.org/3'

def fetch_from_tmdb(endpoint, params=None):
    if params is None:
        params = {}
    params['api_key'] = TMDB_API_KEY
    url = f"{BASE_URL}{endpoint}"
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return {'error': str(e), 'status_code': e.response.status_code if e.response else 500}, e.response.status_code if e.response else 500


@app.route('/api/trending', methods=['GET'])
def get_trending():
    data = fetch_from_tmdb('/trending/movie/day')
    if isinstance(data, tuple):
        return jsonify(data[0]), data[1]
    return jsonify(data)


@app.route('/api/genres', methods=['GET'])
def get_genres():
    data = fetch_from_tmdb('/genre/movie/list')
    if isinstance(data, tuple):
        return jsonify(data[0]), data[1]
    return jsonify(data)


@app.route('/api/discover', methods=['GET'])
def discover_movies():
    genre_id = request.args.get('with_genres')
    params = {}
    if genre_id:
        params['with_genres'] = genre_id
    
    data = fetch_from_tmdb('/discover/movie', params=params)
    if isinstance(data, tuple):
         return jsonify(data[0]), data[1]
    return jsonify(data)


@app.route('/api/movie/<int:movie_id>', methods=['GET'])
def get_movie_details(movie_id):
    data = fetch_from_tmdb(f'/movie/{movie_id}')
    if isinstance(data, tuple):
        return jsonify(data[0]), data[1]
    return jsonify(data)


@app.route('/api/recommendations/<int:movie_id>', methods=['GET'])
def get_recommendations(movie_id):
    data = fetch_from_tmdb(f'/movie/{movie_id}/recommendations')
    if isinstance(data, tuple):
        return jsonify(data[0]), data[1]
    return jsonify(data)


@app.route('/api/search', methods=['GET'])
def search_movies():
    query = request.args.get('q')
    if not query:
        return jsonify({'error': 'Query parameter "q" is required'}), 400
    data = fetch_from_tmdb('/search/movie', params={'query': query})
    if isinstance(data, tuple):
        return jsonify(data[0]), data[1]
    return jsonify(data)


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
