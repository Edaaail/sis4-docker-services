from flask import Flask, jsonify
import psycopg2
app = Flask(__name__)
@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Football Blog</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            h1 { color: #2c3e50; }
            .links { margin: 20px 0; }
            .links a { display: block; margin: 10px 0; color: #3498db; text-decoration: none; }
            .links a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <h1> Football Blog</h1>
        <p>Application is working successfully!</p>
        
        <div class="links">
            <strong>Available endpoints:</strong>
            <a href="/api/hello">/api/hello</a>
            <a href="/api/dbtest">/api/dbtest</a>
            <a href="/health">/health</a>
        </div>
        
        <p><em>Docker container: football-backend</em></p>
    </body>
    </html>
    """
@app.route('/api/hello')
def hello():
    return jsonify({"msg": "Hello, football fan!"})
@app.route('/api/dbtest')
def dbtest():
    try:
        conn = psycopg2.connect(
            dbname="football",
            user="bloguser",
            password="s3cret",
            host="localhost"
        )
        cur = conn.cursor()
        cur.execute("SELECT current_date;")
        row = cur.fetchone()
        conn.close()
        return jsonify({"db_date": row[0].isoformat()})
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "football-blog"})
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
