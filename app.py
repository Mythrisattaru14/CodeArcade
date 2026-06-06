from flask import Flask, render_template, request, redirect, url_for

from python_questions import python_questions
from javascript_questions import javascript_questions
from java_questions import java_questions
from cpp_questions import cpp_questions
from sql_questions import sql_questions

app = Flask(__name__)

# =====================================
# PLAYER DATA
# =====================================

player = {
    "level": 1,
    "xp": 0,
    "coins": 0,
    "gems": 0,
    "lives": 5,
    "weapon": "Wooden Sword",

    "basic_score": 0,
    "intermediate_score": 0,
    "advanced_score": 0,

    "basic_unlocked": True,
    "intermediate_unlocked": False,
    "advanced_unlocked": False
}

# =====================================
# LANGUAGES
# =====================================

languages = {
    "python": python_questions,
    "javascript": javascript_questions,
    "java": java_questions,
    "cpp": cpp_questions,
    "sql": sql_questions
}

# =====================================
# HOME PAGE
# =====================================

@app.route("/")
def home():

    return render_template(
        "index.html",
        player=player
    )

# =====================================
# WORLD PAGE
# =====================================

@app.route("/world/<language>/<int:question_id>")
def world(language, question_id):

    questions = languages[language]

    total_questions = len(questions)

    if question_id >= total_questions:

        return render_template(
            "realm_complete.html",
            language=language,
            player=player
        )

    question = questions[question_id]

    # Realm Type

    if question_id < 10:

        realm = "Basic Realm"
        bg = "basic-bg"

    elif question_id < 20:

        realm = "Intermediate Realm"
        bg = "intermediate-bg"

    else:

        realm = "Advanced Realm"
        bg = "advanced-bg"

    return render_template(
        "world.html",
        question=question,
        language=language,
        player=player,
        question_id=question_id,
        total_questions=total_questions,
        realm=realm,
        bg=bg
    )

# =====================================
# CHECK ANSWER
# =====================================

@app.route(
    "/check-answer/<language>/<int:question_id>",
    methods=["POST"]
)
def check_answer(language, question_id):

    questions = languages[language]

    user_answer = request.form["answer"]

    correct_answer = questions[question_id]["answer"]

    # CORRECT ANSWER

    if user_answer == correct_answer:

        player["xp"] += 10
        player["coins"] += 5
        player["gems"] += 2

        # SCORE TRACKING

        if question_id < 10:

            player["basic_score"] += 1

        elif question_id < 20:

            player["intermediate_score"] += 1

        else:

            player["advanced_score"] += 1

        # LEVEL SYSTEM

        player["level"] = (
            player["xp"] // 100
        ) + 1

        # WEAPON UPGRADES

        if player["xp"] >= 2000:

            player["weapon"] = (
                "Legendary Phoenix Blade"
            )

        elif player["xp"] >= 1200:

            player["weapon"] = (
                "Dragon Blade"
            )

        elif player["xp"] >= 600:

            player["weapon"] = (
                "Fire Sword"
            )

        elif player["xp"] >= 300:

            player["weapon"] = (
                "Iron Sword"
            )

        next_question = question_id + 1

        return redirect(
            url_for(
                "world",
                language=language,
                question_id=next_question
            )
        )

    # WRONG ANSWER

    else:

        player["lives"] -= 1

        if player["lives"] <= 0:

            return redirect(
                url_for("game_over")
            )

        return redirect(
            url_for(
                "world",
                language=language,
                question_id=question_id
            )
        )

# =====================================
# GAME OVER
# =====================================

@app.route("/game-over")
def game_over():

    return render_template(
        "game_over.html",
        player=player
    )

# =====================================
# REFILL LIVES
# =====================================

@app.route("/refill")
def refill():

    if player["gems"] >= 20:

        player["gems"] -= 20
        player["lives"] = 5

    return redirect(url_for("home"))

# =====================================
# RESET PLAYER
# =====================================

@app.route("/reset")
def reset():

    player["level"] = 1
    player["xp"] = 0
    player["coins"] = 0
    player["gems"] = 0
    player["lives"] = 5
    player["weapon"] = "Wooden Sword"

    player["basic_score"] = 0
    player["intermediate_score"] = 0
    player["advanced_score"] = 0

    player["basic_unlocked"] = True
    player["intermediate_unlocked"] = False
    player["advanced_unlocked"] = False

    return redirect(url_for("home"))

# =====================================
# RUN APP
# =====================================

if __name__ == "__main__":
    app.run(debug=True)