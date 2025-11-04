from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8" />
    <title>Mini test</title>
    <style>
      body { font-family: system-ui, sans-serif; max-width: 720px; margin: 40px auto; }
      label { display: block; margin: 12px 0 4px; }
      input, button { font-size: 16px; padding: 8px 10px; }
      button { margin-top: 12px; }
      .ok { color: #0a7; margin-top: 12px; }
    </style>
  </head>
  <body>
    <h1>Page de test Selenium</h1>
    <form method="POST">
      <label for="nom">Nom :</label>
      <input name="nom" id="nom" placeholder="Tape ton nom">
      <button type="submit" id="btn-submit">Envoyer</button>
    </form>
    {% if nom %}
      <p class="ok" id="salutation">Bonjour {{ nom }} !</p>
    {% endif %}
  </body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    nom = request.form.get("nom") if request.method == "POST" else None
    return render_template_string(HTML, nom=nom)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)