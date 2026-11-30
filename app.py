import streamlit as st
import pandas as pd

# App title and description
st.title("Game Investment Analyzer")

st.write("Helping game developers identify promising investment opportunities using Steam game data.")

# Load the dataset
games = pd.read_csv("steam_games.csv")

# Separate games by genre
games_by_genre = games.copy()
games_by_genre["genres"] = games_by_genre["genres"].str.split(", ")
games_by_genre = games_by_genre.explode("genres")

# Question 1: Demand and competition
def best_genres(games, n):
    avg_owners = games.groupby("genres")["owners_low"].mean()
    num_games = games["genres"].value_counts()

    genres = pd.DataFrame({
        "avg_owners": avg_owners,
        "num_games": num_games
    })

    genres["score"] = genres["avg_owners"] / genres["num_games"]
    best = genres.sort_values("score", ascending=False)
    return best.head(n)

# Question 2: Customer satisfaction
def best_reviewed_genres(games, n):
    avg_reviews = games.groupby("genres")["pct_pos_total"].mean()
    best = avg_reviews.sort_values(ascending=False)
    return best.head(n)

# Question 3: Typical selling price
def highest_priced_genres(games, n):
    typical_price = games.groupby("genres")["price"].median()
    best = typical_price.sort_values(ascending=False)
    return best.head(n)

# Let the user select an analysis
question = st.selectbox(
    "Which question would you like to explore?",
    [
        "Demand vs. Competition",
        "Highest Positive Review Percentages",
        "Highest Typical Selling Prices"
    ]
)

# Let the user select the number of results
n = st.slider("Number of genres to display", 1, 10, 5)

# Display the selected results
if question == "Demand vs. Competition":
    st.subheader("Best Investment Opportunities")
    results = best_genres(games_by_genre, n)
    st.dataframe(results)
    st.bar_chart(results["score"])

elif question == "Highest Positive Review Percentages":
    st.subheader("Highest Customer Satisfaction")
    results = best_reviewed_genres(games_by_genre, n)
    st.dataframe(results)
    st.bar_chart(results)

else:
    st.subheader("Highest Typical Selling Prices")
    results = highest_priced_genres(games_by_genre, n)
    st.dataframe(results)
    st.bar_chart(results)

# Final recommendation
st.subheader("Investment Recommendation")

st.write("Sports is a promising investment opportunity based on its high demand-to-competition score and median selling price of $19.99. However, its lower positive review percentage should also be considered.")

st.subheader("Limitations")

st.write("Estimated ownership does not represent actual sales, and higher selling prices do not necessarily indicate high
