from flask import Flask, render_template, request, session, redirect, url_for, abort

app = Flask(__name__)
app.secret_key = "mykey"
QUESTION = [
    {
        "text": "Единицы измерения информации Сколько бит содержится в 2 байтах?", 
        "image": "unnamed.png",
        "options": [
            ("1) 8 бит", "1"),
            ("2) 16 бит", "2"),
            ("3) 20 бит", "3"),
            ("4) 1024 бита", "4")
        ],
        "correct": "2"
    },

    {
        "text": "Устройство компьютера Какое из перечисленных устройств предназначено для вывода информации на бумагу?", 
        "image": "images.png",
        "options": [
            ("1) Сканер", "1"),
            ("2) Принтер", "2"),
            ("3) Микрофон", "3"),
            ("4) Веб-камера", "4")
        ],
        "correct": "2"
    },

    {
        "text": "Информационные процессы Как называется процесс перевода информации из одной формы представления в другую (например, с помощью азбуки Морзе)?", 
        "image": "529317.png",
        "options": [
            ("1) Хранение", "1"),
            ("2) Кодирование", "2"),
            ("3) Поиск", "3"),
            ("4) Удаление", "4")
        ],
        "correct": "2"
    },

    {
        "text": "Файловая система Какое расширение обычно имеют текстовые документы?", 
        "image": "rashirenia.jpg",
        "options": [
            ("1) .mp3", "1"),
            ("2) .jpg", "2"),
            ("3) .docx", "3"),
            ("4) .exe", "4")
        ],
        "correct": "3"
    },

    {
        "text": "Логические выражения Для какого из приведённых имён истинно высказывание: Первая буква гласная И Последняя буква согласная?", 
        "image": "1657614877_1.jpg",
        "options": [
            ("1) Анна", "1"),
            ("2) Иван", "2"),
            ("3) Пётр", "3"),
            ("4) Мария", "4")
        ],
        "correct": "2"
    }
]

@app.route("/")
def start():
    session["answers"] = {}
    return redirect(url_for("question", step = 1))

@app.route("/question/<int:step>", methods = ["GET", "POST"])
def question(step):
    if step < 1 or step > len(QUESTION):
        abort(404)
    q = QUESTION[step - 1]
    answers = session.get("answers", {})
    if request.method == "POST":
        user_answer = request.form.get("answer")
        answers[str(step)] = user_answer
        session["answers"] = answers
    if step < len(QUESTION):
        step = step + 1 
        return redirect(url_for("question", step = step))
    else:
        return redirect(url_for("result"))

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



if __name__ == "__main__":
    # Запускаем веб-сервер:
    app.run()
