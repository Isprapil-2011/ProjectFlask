from flask import Flask, render_template

app = Flask(__name__)

def page1():
    return render_template("page1.html")

def page2():
    return render_template("page2.html")

def page3():
    return render_template("page3.html")

def page4():
    return render_template("page4.html")

def page5():
    return render_template("page5.html")

app.add_url_rule('/', 'index', page1)  
app.add_url_rule('/page2', 'page2', page2)  
app.add_url_rule('/page3', 'page3', page3)  
app.add_url_rule('/page4', 'page4', page4)  
app.add_url_rule('/page5', 'page5', page5)  

if __name__ == "__main__":
    # Запускаем веб-сервер:
    app.run() 