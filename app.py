from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = "mykey"

def page1():
    session["correct"] = 0
    session["total"] = 5
    session["wrong"] = []
    return render_template("page1.html")

def page2():
    user_answer = request.args.get("q1")
    if user_answer == "2":
        session["correct"] += 1
    else:
        session["wrong"].append(1)
        session.modified = True
    print(f"Ответ на первый вопрос: {user_answer}")
    return render_template("page2.html")

def page3():
    user_answer = request.args.get("q2")
    if user_answer == "2":
        session["correct"] += 1
    else:
        session["wrong"].append(2)
        session.modified = True
    print(f"Ответ на второй вопрос: {user_answer}")
    return render_template("page3.html")

def page4():
    user_answer = request.args.get("q3")
    if user_answer == "2":
        session["correct"] += 1
    else:
        session["wrong"].append(3)
        session.modified = True
    print(f"Ответ на третий вопрос: {user_answer}")
    return render_template("page4.html")

def page5():
    user_answer = request.args.get("q4")
    if user_answer == "3":
        session["correct"] += 1
    else:
        session["wrong"].append(4)
        session.modified = True
    print(f"Ответ на четвёртый вопрос: {user_answer}")
    return render_template("page5.html")

def result():
    user_answer = request.args.get("q5")
    if user_answer == "2":
        session["correct"] += 1
    else:
        session["wrong"].append(5)
        session.modified =  True
    correct = session.get("correct", 0)
    total = session.get("total", 5)
    incorrect = total - correct
    wronglist = session.get("wrong", [])
    print(f"Ответ на пятый вопрос: {user_answer}")
    return render_template("result.html", correct=correct, incorrect=incorrect, total=total, wronglist=wronglist)

app.add_url_rule('/', 'index', page1)
app.add_url_rule('/page2', 'page2', page2)
app.add_url_rule('/page3', 'page3', page3)
app.add_url_rule('/page4', 'page4', page4)
app.add_url_rule('/page5', 'page5', page5)
app.add_url_rule('/result', 'result', result)

if __name__ == "__main__":
    # Запускаем веб-сервер:
    app.run()
