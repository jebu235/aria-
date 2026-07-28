# Movie & TV Show Discovery Platform

This is a legitimate movie and TV show discovery platform that allows users to search for movies, see popular titles, read overviews, and view ratings. It utilizes the TMDB (The Movie Database) API to fetch data dynamically.

It is designed to be hosted for free and monetized using Google AdSense.

## Setup Instructions

### 1. Get a Free TMDB API Key
To make the website work and fetch movie data, you need to get a free API key from TMDB:
1. Go to [https://www.themoviedb.org/](https://www.themoviedb.org/) and create a free account.
2. Go to your Account Settings -> API.
3. Request an API key (Register as a Developer).
4. Once you have your `API Key (v3 auth)`, open `script.js` in this folder.
5. Replace `'YOUR_TMDB_API_KEY_HERE'` on line 1 with your actual API key.

### 2. Setup Google AdSense for Monetization
The `index.html` file contains two placeholders for Google AdSense banners (Top and Bottom).
1. Go to [Google AdSense](https://adsense.google.com/start/) and create an account.
2. Add your website URL (once you host it) to your AdSense account to get it approved.
3. Create a new "Display ad" unit.
4. Google will give you a code snippet. Look for your `data-ad-client` (starts with `ca-pub-`) and your `data-ad-slot` numbers.
5. Open `index.html` and replace the placeholder numbers (`ca-pub-XXXXXXXXXXXXXXXX` and `XXXXXXXXXX`) with your actual AdSense credentials.

### 3. Host the Website for Free
Since this is a static website (HTML, CSS, JS), you can host it completely for free.

**Option A: GitHub Pages (Recommended)**
1. Create a free GitHub account and create a new repository.
2. Upload the contents of this `movie-website` folder to the repository.
3. Go to the repository Settings -> Pages.
4. Under "Source", select the `main` branch and click Save. Your site will be live at `https://[your-username].github.io/[repo-name]`.

**Option B: Netlify**
1. Go to [Netlify](https://www.netlify.com/) and create a free account.
2. Drag and drop this entire `movie-website` folder into the "Sites" tab in the Netlify dashboard.
3. It will deploy instantly and give you a live URL.

## Disclaimer
This project is built for educational purposes and legitimate movie discovery. It does not host, provide, or link to unauthorized streams of copyrighted material.