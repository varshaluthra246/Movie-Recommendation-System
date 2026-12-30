# 🎬 Movie Recommendation System

An intelligent Movie Recommendation System built using Python, Machine Learning (ML), Natural Language Processing (NLP), Pandas, NumPy, Scikit-learn, and Streamlit.

<a href = "https://aicode-reviewer-project.streamlit.app/"> <b> VIEW LIVE PROJECT </b> </a>

# ✨ Features
# 🎬 1. Movie Recommendation System

<ul>
    <li>Recommend Movies Based on User Selection</li>
    <li>Find Similar Movies Automatically</li>
    <li>Display Top 5 or Top 10 Recommended Movies</li>
    <li>Recommend Movies Based on Genres</li>
    <li>Movie Similarity Analysis</li>
    <li>Personalized Movie Suggestions</li>
    <li>Discover Movies with Similar Content</li>
</ul>

# 🧠 2. Machine Learning-Based Recommendation
<b> Movie features used for recommendations: </b>
<ul>
    <li>Movie Title</li>
    <li>Genre</li>
    <li>Overview / Description</li>
    <li>Cast</li>
    <li>Director</li>
    <li>Keywords</li>
    <li>Movie Tags</li>
    <li>User Ratings</li>
</ul>

# 🔍 Content-Based Filtering

The system recommends movies based on similarities between movie attributes.

For example:

If a user selects Avengers: Endgame, the system may recommend other superhero and action movies based on similar genres, keywords, descriptions, and cast information.

# 📁 9. Dataset Management

<ul>
    <li>Load Movie Dataset Using CSV Files</li>
    <li>Data Cleaning and Preprocessing</li>
    <li>Handle Missing Values</li>
    <li>Remove Duplicate Records</li>
    <li>Extract Important Movie Features</li>
    <li>Generate Processed Movie Dataset</li>
</ul>

# Application Preview:

<img width="822" height="780" alt="img1" src="https://github.com/user-attachments/assets/fe8ca1e8-3ad2-4595-b289-3689c17213d1" />


# 🛠️ Technologies Used

<table border="1" cellpadding="10" cellspacing="0">
    <thead>
        <tr>
            <th>Technology</th>
            <th>Purpose</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Python</td>
            <td>Main Programming Language</td>
        </tr>
        <tr>
            <td>Pandas</td>
            <td>Dataset Handling and Data Manipulation</td>
        </tr>
        <tr>
            <td>NumPy</td>
            <td>Numerical Operations</td>
        </tr>
        <tr>
            <td>Scikit-learn</td>
            <td>Machine Learning Algorithms</td>
        </tr>
        <tr>
            <td>NLTK</td>
            <td>NLP and Text Processing</td>
        </tr>
        <tr>
            <td>CountVectorizer</td>
            <td>Text Feature Extraction</td>
        </tr>
        <tr>
            <td>TF-IDF</td>
            <td>Text Vectorization</td>
        </tr>
        <tr>
            <td>Cosine Similarity</td>
            <td>Movie Similarity Calculation</td>
        </tr>
        <tr>
            <td>Streamlit</td>
            <td>Web Application Development</td>
        </tr>
        <tr>
            <td>Plotly</td>
            <td>Interactive Data Visualizations</td>
        </tr>
        <tr>
            <td>Pickle</td>
            <td>Save and Load ML Models and Processed Data</td>
        </tr>
    </tbody>
</table>

<b> Type of Machine Learning: </b> Unsupervised Learning / Similarity-Based Recommendation.

<b> Main Algorithm: </b> Content-Based Filtering using Cosine Similarity.

<b> Feature Extraction: </b> CountVectorizer or TF-IDF.

Project Explanation:

"I developed a Movie Recommendation System using Python and Machine Learning. The system uses Content-Based Filtering to recommend movies based on their genres, descriptions, cast, directors, and keywords. I used NLP techniques and CountVectorizer to convert movie information into numerical vectors. Then, I applied Cosine Similarity to calculate similarities between movies and recommend the top 5 most similar movies to users. I developed an interactive web interface using Streamlit."

Important: Content-based filtering with cosine similarity is a similarity-based recommendation approach, not necessarily a trained predictive ML model. It is commonly described as an unsupervised or non-supervised recommendation technique.
