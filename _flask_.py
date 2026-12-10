from flask import Flask, render_template, request
import requests
import json

app = Flask(__name__)

def no_net():
    return """
    <h1 style="color: red">Nie masz połączenia internetowego!</h1>
    <h1>Naciśnij poniższy link aby powrócić na stronę główną.</h1>
    <a href="/">Powrót</a>
    """
    
def check_internet():
    try:
        response = requests.get("https://youtube.com", timeout=5)
        return response.ok
    except requests.RequestException:
        return False
        
def verify_film(video_id):
    if not check_internet():
        return None
    url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={video_id}&format=json"
    try:
        response = requests.get(url, timeout=10)
        return response.status_code == 200
    except requests.RequestException:
        return False

def add_meme(video_id, name):
    with open("static/data/videos.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    for video in data["videos"]:
        if video_id in video.values():
            return False

    data["videos"].append({
        name: video_id
    })

    with open("static/data/videos.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    return True

@app.route("/")
def index_html():
    return render_template("index.html")

@app.route("/opinie")
def opinie_html():
    return render_template("opinie.html")

@app.route("/Add_meme")
def Add_meme_html():
    return render_template("Add_meme.html")

@app.route("/send_id", methods=["POST"])
def send_id():
    video_id = request.form.get("id_film_inp", "").strip()
        
    if not video_id:
        return """
        <h1 style="color: red">Nie podano ID filmu!</h1>
        <h1>Naciśnij poniższy link aby powrócić na stronę główną.</h1>
        <a href="/">Powrót</a>
        <h1 style="color: red">Lub ten aby dodać kolejny film.</h1>
        <a href="/Add_meme">Powrót</a>
        """

    result = verify_film(video_id)

    if result is None:
        return no_net()
        
    elif result:
        if add_meme(video_id, name):
            return """
            <h1 style="color:red">Pomyślnie dodano film!</h1>
            <h1>Naciśnij poniższy link aby powrócić na stronę główną.</h1>
            <a href="/">Powrót</a>
            <h1 style="color: red">Lub ten aby dodać kolejny film.</h1>
            <a href="/Add_meme">Powrót</a>
            """
            
        else:
            return """
            <h1 style="color:red">Ten film już istnieje!</h1>
            <h1>Naciśnij poniższy link aby powrócić na stronę główną.</h1>
            <a href="/">Powrót</a>
            <h1 style="color: red">Lub ten aby dodać kolejny film.</h1>
            <a href="/Add_meme">Powrót</a>
            """

    else:
        return """
        <h1 style="color: red">Nie znaleziono filmu o podanym ID!</h1>
        <h1>Naciśnij poniższy link aby powrócić na stronę główną.</h1>
        <a href="/">Powrót</a>
        <h1>Lub ten aby dodać kolejny film.</h1>
        <a href="/Add_meme">Powrót</a>
        """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)