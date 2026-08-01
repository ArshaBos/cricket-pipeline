import mysql.connector

def load_matches(matches):
    # ── Connect to MySQL ───────────────────────────────────────
    connection = mysql.connector.connect(
        host="172.17.80.1",
        user="root",
        password="8055",
        database="cricket_project"
    )

    cursor = connection.cursor()

    # ── Insert each match ──────────────────────────────────────
    query = """
    INSERT IGNORE INTO matches (
        match_id, match_name, match_type, status, venue,
        match_date, team1, team2, team1_score, team2_score,
        match_started, match_ended, fetched_at
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    for match in matches:
        values = (
            match["match_id"],
            match["match_name"],
            match["match_type"],
            match["status"],
            match["venue"],
            match["match_date"],
            match["team1"],
            match["team2"],
            match["team1_score"],
            match["team2_score"],
            match["match_started"],
            match["match_ended"],
            match["fetched_at"]
        )
        cursor.execute(query, values)

    connection.commit()
    print(f"Loaded {cursor.rowcount} new matches into MySQL")

    cursor.close()
    connection.close()