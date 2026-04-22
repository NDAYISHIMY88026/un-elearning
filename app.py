import os
from flask import Flask, render_template_string
import psycopg2

app = Flask(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL")

def get_db():
    try:
        conn = psycopg2.connect(DATABASE_URL)
        return conn
    except Exception as e:
        return None

def init_db():
    conn = get_db()
    if conn:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS courses (
                id SERIAL PRIMARY KEY,
                title VARCHAR(200) NOT NULL,
                description TEXT,
                instructor VARCHAR(100)
            )
        """)
        cur.execute("SELECT COUNT(*) FROM courses")
        count = cur.fetchone()[0]
        if count == 0:
            cur.execute("""
                INSERT INTO courses (title, description, instructor) VALUES
                ('Introduction to Computer Networks', 'Learn the basics of networking, IP addressing, and subnets.', 'Dr. Mugisha'),
                ('Cloud Computing with AWS', 'Deploy and manage applications on Amazon Web Services.', 'Prof. Uwimana'),
                ('Web Development Fundamentals', 'Build websites using HTML, CSS, JavaScript and Python Flask.', 'Dr. Habimana'),
                ('Database Systems', 'Design and manage relational databases using PostgreSQL.', 'Prof. Niyonsaba'),
                ('Cybersecurity Essentials', 'Understand threats, firewalls, encryption and network security.', 'Dr. Karemera')
            """)
        conn.commit()
        cur.close()
        conn.close()

HOME_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>University E-Learning Portal</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: Arial, sans-serif; background: #f0f4f8; color: #333; }
        header {
            background: #1a56db;
            color: white;
            padding: 20px 40px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        header h1 { font-size: 22px; }
        nav a {
            color: white;
            text-decoration: none;
            margin-left: 24px;
            font-size: 15px;
        }
        nav a:hover { text-decoration: underline; }
        .hero {
            background: linear-gradient(135deg, #1a56db, #0e9f6e);
            color: white;
            padding: 80px 40px;
            text-align: center;
        }
        .hero h2 { font-size: 36px; margin-bottom: 16px; }
        .hero p { font-size: 18px; margin-bottom: 30px; opacity: 0.9; }
        .hero a {
            background: white;
            color: #1a56db;
            padding: 14px 32px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: bold;
            font-size: 16px;
        }
        .stats {
            display: flex;
            justify-content: center;
            gap: 40px;
            padding: 40px;
            background: white;
        }
        .stat {
            text-align: center;
            padding: 20px 40px;
            border-radius: 10px;
            background: #f0f4f8;
        }
        .stat h3 { font-size: 32px; color: #1a56db; }
        .stat p { color: #666; margin-top: 6px; }
        .features {
            display: flex;
            justify-content: center;
            gap: 24px;
            padding: 40px;
            flex-wrap: wrap;
        }
        .feature {
            background: white;
            border-radius: 10px;
            padding: 30px;
            width: 280px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
            text-align: center;
        }
        .feature h3 { color: #1a56db; margin-bottom: 10px; font-size: 18px; }
        .feature p { color: #666; line-height: 1.6; }
        footer {
            background: #1e2a3a;
            color: #aaa;
            text-align: center;
            padding: 20px;
            font-size: 13px;
        }
        .status {
            background: #{{ 'e8f5e9' if db_ok else 'ffebee' }};
            color: #{{ '2e7d32' if db_ok else 'c62828' }};
            text-align: center;
            padding: 8px;
            font-size: 13px;
        }
    </style>
</head>
<body>
    <div class="status">
        {{ 'Database connected — private network active' if db_ok else 'Database not connected — check DATABASE_URL environment variable' }}
    </div>
    <header>
        <h1>University E-Learning Portal</h1>
        <nav>
            <a href="/">Home</a>
            <a href="/courses">Courses</a>
            <a href="/about">About</a>
        </nav>
    </header>
    <div class="hero">
        <h2>Learn Anywhere, Anytime</h2>
        <p>Access world-class university courses from your browser.</p>
        <a href="/courses">Browse Courses</a>
    </div>
    <div class="stats">
        <div class="stat"><h3>5</h3><p>Courses Available</p></div>
        <div class="stat"><h3>3</h3><p>Departments</p></div>
        <div class="stat"><h3>Free</h3><p>Access for Students</p></div>
    </div>
    <div class="features">
        <div class="feature">
            <h3>Online Lectures</h3>
            <p>Watch recorded lectures and access course materials anytime from any device.</p>
        </div>
        <div class="feature">
            <h3>Assignments</h3>
            <p>Submit assignments online and receive feedback directly from instructors.</p>
        </div>
        <div class="feature">
            <h3>Secure Network</h3>
            <p>Built on a virtual private network with public and private subnets for security.</p>
        </div>
    </div>
    <footer>
        &copy; 2026 University E-Learning Portal &mdash; Hosted on Render
    </footer>
</body>
</html>
"""

COURSES_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Courses — University E-Learning</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: Arial, sans-serif; background: #f0f4f8; color: #333; }
        header {
            background: #1a56db;
            color: white;
            padding: 20px 40px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        header h1 { font-size: 22px; }
        nav a {
            color: white;
            text-decoration: none;
            margin-left: 24px;
            font-size: 15px;
        }
        nav a:hover { text-decoration: underline; }
        .page-title {
            background: #1a56db;
            color: white;
            padding: 30px 40px;
            font-size: 24px;
        }
        .courses {
            max-width: 900px;
            margin: 40px auto;
            padding: 0 20px;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }
        .course-card {
            background: white;
            border-radius: 10px;
            padding: 24px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .course-info h3 { font-size: 18px; color: #1a56db; margin-bottom: 8px; }
        .course-info p { color: #666; line-height: 1.5; max-width: 600px; }
        .instructor {
            font-size: 13px;
            color: #0e9f6e;
            margin-top: 8px;
            font-weight: bold;
        }
        .enroll {
            background: #1a56db;
            color: white;
            border: none;
            padding: 10px 22px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 14px;
            white-space: nowrap;
        }
        .no-courses {
            text-align: center;
            padding: 60px;
            color: #888;
            font-size: 16px;
        }
        footer {
            background: #1e2a3a;
            color: #aaa;
            text-align: center;
            padding: 20px;
            font-size: 13px;
            margin-top: 40px;
        }
    </style>
</head>
<body>
    <header>
        <h1>University E-Learning Portal</h1>
        <nav>
            <a href="/">Home</a>
            <a href="/courses">Courses</a>
            <a href="/about">About</a>
        </nav>
    </header>
    <div class="page-title">Available Courses</div>
    <div class="courses">
        {% if courses %}
            {% for course in courses %}
            <div class="course-card">
                <div class="course-info">
                    <h3>{{ course[1] }}</h3>
                    <p>{{ course[2] }}</p>
                    <p class="instructor">Instructor: {{ course[3] }}</p>
                </div>
                <button class="enroll">Enroll</button>
            </div>
            {% endfor %}
        {% else %}
            <div class="no-courses">
                No courses found. Check your database connection.
            </div>
        {% endif %}
    </div>
    <footer>
        &copy; 2026 University E-Learning Portal &mdash; Hosted on Render
    </footer>
</body>
</html>
"""

ABOUT_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>About — University E-Learning</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: Arial, sans-serif; background: #f0f4f8; color: #333; }
        header {
            background: #1a56db;
            color: white;
            padding: 20px 40px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        header h1 { font-size: 22px; }
        nav a {
            color: white;
            text-decoration: none;
            margin-left: 24px;
            font-size: 15px;
        }
        .content {
            max-width: 800px;
            margin: 60px auto;
            padding: 0 20px;
            background: white;
            border-radius: 10px;
            padding: 40px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        }
        .content h2 { color: #1a56db; margin-bottom: 16px; font-size: 24px; }
        .content p { color: #555; line-height: 1.8; margin-bottom: 16px; }
        .network-info {
            background: #f0f4f8;
            border-left: 4px solid #1a56db;
            padding: 16px 20px;
            border-radius: 4px;
            margin-top: 20px;
        }
        .network-info h3 { color: #1a56db; margin-bottom: 10px; }
        .network-info p { color: #555; font-size: 14px; margin-bottom: 6px; }
        footer {
            background: #1e2a3a;
            color: #aaa;
            text-align: center;
            padding: 20px;
            font-size: 13px;
            margin-top: 40px;
        }
    </style>
</head>
<body>
    <header>
        <h1>University E-Learning Portal</h1>
        <nav>
            <a href="/">Home</a>
            <a href="/courses">Courses</a>
            <a href="/about">About</a>
        </nav>
    </header>
    <div class="content">
        <h2>About This Platform</h2>
        <p>This university e-learning portal is built as part of a computer networks group project (Chapter 8). It demonstrates a real-world virtual network architecture deployed on the Render cloud platform.</p>
        <p>The system uses a two-tier network design: a public subnet for web servers that students access, and a private subnet for the database that stores course information securely.</p>
        <div class="network-info">
            <h3>Network Architecture</h3>
            <p>Virtual network: Render private network (equivalent to 10.0.0.0/16)</p>
            <p>Public subnet: Web services — accessible via HTTPS from the internet</p>
            <p>Private subnet: PostgreSQL database — internal access only</p>
            <p>Load balancer: Render automatic load balancing across web instances</p>
            <p>Security: Database has no public URL — reachable only from web services</p>
        </div>
    </div>
    <footer>
        &copy; 2026 University E-Learning Portal &mdash; Hosted on Render
    </footer>
</body>
</html>
"""

@app.route("/")
def home():
    conn = get_db()
    db_ok = conn is not None
    if conn:
        conn.close()
    return render_template_string(HOME_PAGE, db_ok=db_ok)

@app.route("/courses")
def courses():
    conn = get_db()
    course_list = []
    if conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM courses ORDER BY id")
        course_list = cur.fetchall()
        cur.close()
        conn.close()
    return render_template_string(COURSES_PAGE, courses=course_list)

@app.route("/about")
def about():
    return render_template_string(ABOUT_PAGE)

@app.route("/health")
def health():
    return {"status": "ok", "service": "elearning-web"}, 200

if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
