import json
import os
import subprocess

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/scrape", methods=["POST"])
def scrape():
    data = request.json or {}
    search_query = data.get("query")

    if not search_query:
        return jsonify({"error": "No query provided"}), 400

    output_filename = f"{search_query.replace(' ', '_')}_results.json"
    output_filepath = os.path.join("static", output_filename)

    if os.path.exists(output_filepath):
        os.remove(output_filepath)

    try:
        subprocess.run(
            [
                "scrapy",
                "crawl",
                "walmart",
                "-a",
                f"query={search_query}",
                "-o",
                f"../{output_filepath}",
            ],
            cwd="walmart_scraper",
            check=True,
        )

        with open(output_filepath, "r", encoding="utf-8") as f:
            results = json.load(f)

        return jsonify(results)
    except subprocess.CalledProcessError as exc:
        return jsonify({"error": f"Scraping failed: {str(exc)}"}), 500
    except FileNotFoundError:
        return jsonify({"error": "Failed to read output file."}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5000)
