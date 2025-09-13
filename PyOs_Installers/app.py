from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

PLUGINS_DIR = os.path.join(os.path.dirname(__file__), "plugins")

@app.route("/")
def index():
    # Lista todos los plugins en la carpeta
    plugins = os.listdir(PLUGINS_DIR)
    plugins = [p for p in plugins if p.endswith(".py")]
    return render_template("index.html", plugins=plugins)

@app.route("/RootPyOs/<plugin_name>")
def download_plugin(plugin_name):
    # Asegurarse de que el plugin exista
    if plugin_name in os.listdir(PLUGINS_DIR):
        return send_from_directory(PLUGINS_DIR, plugin_name, as_attachment=True)
    else:
        return "Plugin no encontrado", 404

if __name__ == "__main__":
    app.run(debug=True, port=5000)
