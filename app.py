from flask import Flask, render_template, redirect

app = Flask(__name__)

videos = [
    {"id": 1, "url": "https://www.w3schools.com/html/mov_bbb.mp4", "likes": 0},
    {"id": 2, "url": "https://www.w3schools.com/html/movie.mp4", "likes": 0}
]

@app.route("/")
def home():
    return render_template("index.html", videos=videos)

@app.route("/like/<int:video_id>")
def like(video_id):
    for video in videos:
        if video["id"] == video_id:
            video["likes"] += 1
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
