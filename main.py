
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import ipl_analysis as analysis


class IPLMatchAnalyzer:

    def __init__(self, filename):

        self.filename = filename
        self.df = None

    # Load dataset
    def load_data(self):

        try:
            self.df = pd.read_csv(self.filename)

            print("\nDataset loaded successfully!")

            self.df = analysis.clean_data(self.df)

            return True

        except FileNotFoundError:
            print("Error: matches.csv file not found!")
            return False

        except Exception as e:
            print("Error:", e)
            return False

    # Dataset overview
    def overview(self):

        analysis.dataset_overview(self.df)

    # Team performance
    def team_report(self):

        result = analysis.team_performance(self.df)

        print("\n----- TEAM PERFORMANCE -----")
        print(result.to_string(index=False))

    # Toss analysis
    def toss_report(self):

        total, won, lost, percentage = analysis.toss_analysis(
            self.df
        )

        print("\n----- TOSS ANALYSIS -----")
        print("Matches with a winner:", total)
        print("Toss winner won:", won)
        print("Toss winner lost:", lost)
        print("Toss winner win percentage: {:.2f}%".format(
            percentage
        ))

    # Venue analysis
    def venue_report(self):

        venue = input("\nEnter venue name: ").strip()

        if not venue:
            print("Invalid venue name!")
            return

        total, bat, field = analysis.venue_analysis(
            self.df, venue
        )

        if total == 0:
            print("Venue not found or no matches with a winner.")
            return

        print("\n----- VENUE ANALYSIS -----")
        print("Matches with a winner:", total)

        print("Won batting first: {} ({:.2f}%)".format(
            bat, (bat / total) * 100
        ))

        print("Won fielding first: {} ({:.2f}%)".format(
            field, (field / total) * 100
        ))

    # Top player awards
    def player_report(self):

        players = analysis.top_players(self.df)

        print("\n----- TOP 10 PLAYERS -----")
        print(players.to_string())

    # Head-to-head analysis
    def head_to_head_report(self):

        teams = sorted(
            set(self.df['team1'].dropna()) |
            set(self.df['team2'].dropna())
        )

        print("\nAvailable teams:")
        for team in teams:
            print(team)

        team1 = input("\nEnter first team: ").strip()
        team2 = input("Enter second team: ").strip()

        # Match names without considering capital letters
        team_lookup = {team.lower(): team for team in teams}

        if team1.lower() not in team_lookup or team2.lower() not in team_lookup:
            print("Team not found. Please try again.")
            return

        team1 = team_lookup[team1.lower()]
        team2 = team_lookup[team2.lower()]

        if team1 == team2:
            print("Please enter two different teams.")
            return

        total, win1, win2, no_result = analysis.head_to_head(
            self.df, team1, team2
        )

        print("\n----- HEAD-TO-HEAD RECORD -----")
        print("Matches played:", total)
        print(team1, "won:", win1)
        print(team2, "won:", win2)
        print("No result:", no_result)

    # Display charts
    def show_charts(self):

        # Chart 1: Wins by each team
        teams = analysis.team_performance(self.df)

        plt.figure(figsize=(12, 6))
        plt.bar(teams['Team'], teams['Won'])

        plt.title("IPL Wins by Each Team")
        plt.xlabel("Teams")
        plt.ylabel("Number of Wins")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()

        # Chart 2: Toss winner result
        total, won, lost, percentage = analysis.toss_analysis(
            self.df
        )

        if total > 0:
            plt.figure(figsize=(6, 6))

            plt.pie(
                [won, lost],
                labels=['Toss Winner Won', 'Toss Winner Lost'],
                autopct='%1.1f%%',
                startangle=90
            )

            plt.title("Toss Winner Match Result")
            plt.show()

        # Chart 3: Matches in each season
        seasons = analysis.season_matches(self.df)

        plt.figure(figsize=(10, 6))
        plt.plot(
            seasons.index.astype(str),
            seasons.values,
            marker='o'
        )

        plt.title("IPL Matches Played Each Season")
        plt.xlabel("Season")
        plt.ylabel("Number of Matches")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    # Save report
    def save_report(self):

        filename = input("\nEnter file name (example: summary.txt): ").strip()

        if not filename:
            print("Please enter a valid file name.")
            return

        try:

            with open(filename, 'w', encoding='utf-8') as file:

                file.write("===== IPL MATCH ANALYZER REPORT =====\n\n")

                file.write("DATASET OVERVIEW\n")
                file.write("Total rows: {}\n".format(len(self.df)))
                file.write("Total columns: {}\n\n".format(
                    len(self.df.columns)
                ))

                file.write("TEAM PERFORMANCE\n")
                file.write(
                    analysis.team_performance(self.df).to_string(
                        index=False
                    )
                )

                file.write("\n\nTOSS ANALYSIS\n")

                total, won, lost, percentage = analysis.toss_analysis(
                    self.df
                )

                file.write("Matches with a winner: {}\n".format(total))
                file.write("Toss winner won: {}\n".format(won))
                file.write("Toss winner lost: {}\n".format(lost))
                file.write("Win percentage: {:.2f}%\n".format(
                    percentage
                ))

                file.write("\n\nTOP 10 PLAYERS\n")
                file.write(
                    analysis.top_players(self.df).to_string()
                )

                file.write("\n\nSEASON-WISE MATCHES\n")
                file.write(
                    analysis.season_matches(self.df).to_string()
                )

            print("\nReport saved successfully to", filename)

        except OSError as e:
            print("Unable to save report:", e)


# Main program
def main():

    analyzer = IPLMatchAnalyzer("matches.csv")

    if not analyzer.load_data():
        return

    while True:

        print("\n========== IPL MATCH ANALYZER ==========")
        print("1. Dataset overview")
        print("2. Team performance")
        print("3. Toss analysis")
        print("4. Venue analysis")
        print("5. Top Player of the Match winners")
        print("6. Head-to-head record")
        print("7. Show charts")
        print("8. Save report")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                analyzer.overview()

            elif choice == 2:
                analyzer.team_report()

            elif choice == 3:
                analyzer.toss_report()

            elif choice == 4:
                analyzer.venue_report()

            elif choice == 5:
                analyzer.player_report()

            elif choice == 6:
                analyzer.head_to_head_report()

            elif choice == 7:
                analyzer.show_charts()

            elif choice == 8:
                analyzer.save_report()

            elif choice == 0:
                print("\nThank you for using IPL Match Analyzer.")
                break

            else:
                print("Invalid choice! Enter a number from 0 to 8.")

        except ValueError:
            print("Invalid input! Please enter a number.")


if __name__ == "__main__":
    main()
