from flask import Flask, jsonify, request
from flask_cors import CORS
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import os
import pickle
from datetime import date, timedelta

app = Flask(__name__)
CORS(app)

SCOPES = [
    "https://www.googleapis.com/auth/yt-analytics.readonly",
    "https://www.googleapis.com/auth/youtube.readonly"
]

# =========================
# 🔐 AUTH
# =========================
def get_credentials():
    creds = None

    if os.path.exists("secrets/token.pickle"):
        with open("secrets/token.pickle", "rb") as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "secrets/client_secret.json", SCOPES
            )
            creds = flow.run_local_server(port=8080)

        with open("secrets/token.pickle", "wb") as token:
            pickle.dump(creds, token)

    return creds


# =========================
# 📅 DATE HANDLER
# =========================
def get_dates():
    start = request.args.get("start")
    end = request.args.get("end")

    if start and end:
        return start, end

    end_date = date.today()
    start_date = end_date - timedelta(days=30)

    return str(start_date), str(end_date)


# =========================
# 🎯 CHANNEL HANDLER
# =========================
def get_channel_id():
    channel_id = request.args.get("channelId")

    if channel_id:
        return channel_id

    # fallback → pick first channel
    creds = get_credentials()
    youtube = build("youtube", "v3", credentials=creds)

    response = youtube.channels().list(
        part="id",
        mine=True
    ).execute()

    if response.get("items"):
        return response["items"][0]["id"]

    return None


# =========================
# 📺 GET ALL CHANNELS
# =========================
@app.route("/channels")
def get_channels():
    creds = get_credentials()
    youtube = build("youtube", "v3", credentials=creds)

    response = youtube.channels().list(
        part="snippet",
        mine=True
    ).execute()

    channels = []

    for item in response.get("items", []):
        channels.append({
            "id": item["id"],
            "title": item["snippet"]["title"]
        })

    return jsonify(channels)


# =========================
# 📈 ANALYTICS
# =========================
@app.route("/analytics")
def analytics():
    creds = get_credentials()
    start, end = get_dates()
    channel_id = get_channel_id()

    if not channel_id:
        return jsonify({"error": "channelId required"})

    yt = build("youtubeAnalytics", "v2", credentials=creds)

    response = yt.reports().query(
        ids=f"channel=={channel_id}",
        startDate=start,
        endDate=end,
        metrics="views,estimatedMinutesWatched,subscribersGained",
        dimensions="day"
    ).execute()

    if "rows" not in response:
        return jsonify({"error": "No data available"})

    dates = [row[0] for row in response["rows"]]
    views = [row[1] for row in response["rows"]]
    watch_time = [row[2] for row in response["rows"]]
    subs = [row[3] for row in response["rows"]]

    return jsonify({
        "dates": dates,
        "views": views,
        "watch_time": watch_time,
        "subs": subs
    })


# =========================
# 👥 SUMMARY
# =========================
@app.route("/summary")
def summary():
    creds = get_credentials()
    channel_id = get_channel_id()

    if not channel_id:
        return jsonify({"subs": 0, "views": 0, "videos": 0})

    youtube = build("youtube", "v3", credentials=creds)

    response = youtube.channels().list(
        part="statistics",
        id=channel_id
    ).execute()

    if not response.get("items"):
        return jsonify({"subs": 0, "views": 0, "videos": 0})

    stats = response["items"][0]["statistics"]

    return jsonify({
        "subs": stats.get("subscriberCount", 0),
        "views": stats.get("viewCount", 0),
        "videos": stats.get("videoCount", 0)
    })


# =========================
# 🌍 DEMOGRAPHICS
# =========================
@app.route("/demographics")
def demographics():
    creds = get_credentials()
    start, end = get_dates()
    channel_id = get_channel_id()

    if not channel_id:
        return jsonify({})

    yt = build("youtubeAnalytics", "v2", credentials=creds)

    response = yt.reports().query(
        ids=f"channel=={channel_id}",
        startDate=start,
        endDate=end,
        metrics="viewerPercentage",
        dimensions="ageGroup,gender"
    ).execute()

    return jsonify(response)


# =========================
# 🚦 TRAFFIC
# =========================
@app.route("/traffic")
def traffic():
    creds = get_credentials()
    start, end = get_dates()
    channel_id = get_channel_id()

    if not channel_id:
        return jsonify({})

    yt = build("youtubeAnalytics", "v2", credentials=creds)

    response = yt.reports().query(
        ids=f"channel=={channel_id}",
        startDate=start,
        endDate=end,
        metrics="views",
        dimensions="insightTrafficSourceType"
    ).execute()

    return jsonify(response)


# =========================
# 🔥 TOP VIDEOS
# =========================
@app.route("/top-videos")
def top_videos():
    creds = get_credentials()
    start, end = get_dates()
    channel_id = get_channel_id()

    if not channel_id:
        return jsonify([])

    yt_analytics = build("youtubeAnalytics", "v2", credentials=creds)
    yt_data = build("youtube", "v3", credentials=creds)

    response = yt_analytics.reports().query(
        ids=f"channel=={channel_id}",
        startDate=start,
        endDate=end,
        metrics="views",
        dimensions="video",
        sort="-views",
        maxResults=5
    ).execute()

    videos = []

    if "rows" in response:
        for row in response["rows"]:
            video_id = row[0]
            views = row[1]

            details = yt_data.videos().list(
                part="snippet",
                id=video_id
            ).execute()

            if details.get("items"):
                snippet = details["items"][0]["snippet"]

                videos.append({
                    "title": snippet["title"],
                    "thumbnail": snippet["thumbnails"]["medium"]["url"],
                    "views": views
                })

    return jsonify(videos)


# =========================
# 🚀 RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(debug=True)