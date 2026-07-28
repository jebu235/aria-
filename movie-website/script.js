const API_KEY = 'YOUR_TMDB_API_KEY_HERE'; // Replace with your actual TMDB API key
const API_URL = `https://api.themoviedb.org/3/discover/movie?sort_by=popularity.desc&api_key=${API_KEY}&page=1`;
const IMG_PATH = 'https://image.tmdb.org/t/p/w1280';
const SEARCH_API = `https://api.themoviedb.org/3/search/multi?api_key=${API_KEY}&query=`;

const main = document.getElementById('main');
const form = document.getElementById('form');
const search = document.getElementById('search');

// Get initial movies
getMovies(API_URL);

async function getMovies(url) {
    try {
        const res = await fetch(url);
        const data = await res.json();

        if (data.results && data.results.length > 0) {
            showMovies(data.results);
        } else {
            main.innerHTML = `<h2>No results found. (Did you add your TMDB API Key?)</h2>`;
        }
    } catch (error) {
        console.error("Error fetching data: ", error);
        main.innerHTML = `<h2>Error fetching data. Check console.</h2>`;
    }
}

function showMovies(movies) {
    main.innerHTML = '';

    movies.forEach((movie) => {
        // Handle both movie (title) and tv show (name) properties
        const title = movie.title || movie.name;
        const { poster_path, vote_average, overview } = movie;

        const movieEl = document.createElement('div');
        movieEl.classList.add('movie');

        // Handle missing images
        const imageSource = poster_path
            ? IMG_PATH + poster_path
            : 'https://via.placeholder.com/1280x1920?text=No+Image+Available';

        movieEl.innerHTML = `
            <img src="${imageSource}" alt="${title}">
            <div class="movie-info">
                <h3>${title}</h3>
                <span class="${getClassByRate(vote_average)}">${vote_average.toFixed(1)}</span>
            </div>
            <div class="overview">
                <h3>Overview</h3>
                ${overview}
            </div>
        `;
        main.appendChild(movieEl);
    });
}

function getClassByRate(vote) {
    if (vote >= 8) {
        return 'green';
    } else if (vote >= 5) {
        return 'orange';
    } else {
        return 'red';
    }
}

form.addEventListener('submit', (e) => {
    e.preventDefault();

    const searchTerm = search.value;

    if (searchTerm && searchTerm !== '') {
        getMovies(SEARCH_API + searchTerm);
        search.value = '';
    } else {
        window.location.reload();
    }
});