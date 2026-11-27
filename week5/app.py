from flask import Flask, request, render_template, session
from ollama import chat
import pymysql
import uuid
import os

app = Flask(__name__)

app.secret_key = "week5-secret-key"


def get_db():
    return pymysql.connect(
        host="localhost",
        user="chatuser",
        password="Password123!",
        database="chatdb",
        autocommit=True
    )


@app.route("/", methods=["GET", "POST"])
def home():
    print("REQUEST RECEIVED")

    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())

    conn = get_db()
    cur = conn.cursor()

    if request.method == "POST":

        user_message = request.form["message"]

        # 保存用户消息
        cur.execute(
            """
            INSERT INTO messages
            (session_id, role, content)
            VALUES (%s,%s,%s)
            """,
            (
                session["session_id"],
                "user",
                user_message
            )
        )

        response = chat(
            model="qwen2.5:0.5b",
            messages=[
                {
                    "role": "user",
                    "content": user_message
                }
            ]
        )

        reply = response["message"]["content"]

        print("USER SAVED")

        # 保存AI回复
        cur.execute(
            """
            INSERT INTO messages
            (session_id, role, content)
            VALUES (%s,%s,%s)
            """,
            (
                session["session_id"],
                "assistant",
                reply
            )
        )

        print("ASSISTANT SAVED")

    # 读取当前session全部历史记录
    cur.execute(
        """
        SELECT role, content
        FROM messages
        WHERE session_id=%s
        ORDER BY id
        """,
        (
            session["session_id"],
        )
    )

    history = cur.fetchall()

    conn.close()

    return render_template(
        "index.html",
        history=history
    )


@app.route("/health")
def health():

    return os.getenv(
        "COMMIT_SHA",
        "local"
    )


def test_fail():
    assert False


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
