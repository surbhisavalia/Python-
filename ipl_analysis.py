
import pandas as pd
import numpy as np


# Function to clean the dataset
def clean_data(df):

    # Remove duplicate matches
    if 'id' in df.columns:
        df = df.drop_duplicates(subset='id')

    # Remove extra spaces from team names
    team_columns = ['team1', 'team2', 'toss_winner', 'winner']

    for col in team_columns:
        df[col] = df[col].astype('string').str.strip()

    # Clean venue names
    df['venue'] = df['venue'].astype('string').str.strip()

    # Clean season values
    df['season'] = df['season'].astype('string').str.strip()

    # Remove rows without team information
    df = df.dropna(subset=['team1', 'team2'])

    # Replace missing venue and season
    df['venue'] = df['venue'].fillna('Unknown')
    df['season'] = df['season'].fillna('Unknown')

    # Replace empty venue and season
    df.loc[df['venue'] == '', 'venue'] = 'Unknown'
    df.loc[df['season'] == '', 'season'] = 'Unknown'

    return df


# Function to show dataset information
def dataset_overview(df):

    print("\n----- DATASET OVERVIEW -----")

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nNumber of rows and columns:")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())


# Function to calculate team performance
def team_performance(df):

    records = []

    teams = sorted(set(df['team1'].dropna()) |
                   set(df['team2'].dropna()))

    for team in teams:

        played = len(df[
            ((df['team1'] == team) | (df['team2'] == team))
            & df['winner'].notna()
        ])

        won = len(df[df['winner'] == team])

        if played > 0:
            percentage = (won / played) * 100
        else:
            percentage = 0

        records.append((team, played, won, percentage))

    result = pd.DataFrame(
        records,
        columns=['Team', 'Played', 'Won', 'Win %']
    )

    return result.sort_values(by='Won', ascending=False)


# Function to calculate toss analysis
def toss_analysis(df):

    matches = df[df['winner'].notna()]

    total = len(matches)

    toss_won = len(
        matches[matches['toss_winner'] == matches['winner']]
    )

    toss_lost = total - toss_won

    if total > 0:
        percentage = (toss_won / total) * 100
    else:
        percentage = 0

    return total, toss_won, toss_lost, percentage


# Function to calculate venue analysis
def venue_analysis(df, venue):

    matches = df[
        (df['venue'].str.lower() == venue.lower())
        & df['winner'].notna()
        & df['toss_decision'].isin(['bat', 'field'])
    ]

    batting_first = 0
    fielding_first = 0

    for _, match in matches.iterrows():

        # Find the team batting first
        if match['toss_decision'] == 'bat':
            first_batting_team = match['toss_winner']
        else:
            if match['team1'] == match['toss_winner']:
                first_batting_team = match['team2']
            else:
                first_batting_team = match['team1']

        if match['winner'] == first_batting_team:
            batting_first += 1
        else:
            fielding_first += 1

    total = batting_first + fielding_first

    return total, batting_first, fielding_first


# Function to find top 10 player awards
def top_players(df):

    players = df['player_of_match'].dropna()

    return players.value_counts().head(10)


# Function for head-to-head analysis
def head_to_head(df, team1, team2):

    matches = df[
        (
            ((df['team1'] == team1) & (df['team2'] == team2))
            |
            ((df['team1'] == team2) & (df['team2'] == team1))
        )
    ]

    total = len(matches)

    team1_wins = len(matches[matches['winner'] == team1])
    team2_wins = len(matches[matches['winner'] == team2])

    no_result = len(matches[matches['winner'].isna()])

    return total, team1_wins, team2_wins, no_result


# Function to show season-wise matches
def season_matches(df):

    return df['season'].value_counts().sort_index()
