SELECT COUNT(*) AS Total_Matches
FROM matches;

SELECT COUNT(DISTINCT season) AS Total_Seasons
FROM matches;

SELECT COUNT(DISTINCT team1) AS Total_Teams
FROM matches;

SELECT winner,
       COUNT(*) AS Total_Wins
FROM matches
WHERE winner IS NOT NULL
GROUP BY winner
ORDER BY Total_Wins DESC;

SELECT batsman,
       SUM(batsman_runs) AS Total_Runs
FROM deliveries
GROUP BY batsman
ORDER BY Total_Runs DESC
    LIMIT 10;

SELECT bowler,
       COUNT(player_dismissed) AS Wickets
FROM deliveries
WHERE player_dismissed IS NOT NULL
GROUP BY bowler
ORDER BY Wickets DESC
    LIMIT 10;

SELECT venue,
       COUNT(*) AS Matches
FROM matches
GROUP BY venue
ORDER BY Matches DESC;

SELECT toss_winner,
       COUNT(*) AS Toss_Wins
FROM matches
GROUP BY toss_winner
ORDER BY Toss_Wins DESC;

SELECT player_of_match,
       COUNT(*) AS Awards
FROM matches
GROUP BY player_of_match
ORDER BY Awards DESC
    LIMIT 10;

SELECT season,
       COUNT(*) AS Matches
FROM matches
GROUP BY season
ORDER BY season;

