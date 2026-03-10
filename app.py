from flask import Flask, request

app = Flask(__name__)

# Головна сторінка з інструкцією
@app.route('/')
def index():
    return """
    <h1>Вітаємо у Flask API!</h1>
    <p>Використовуйте наступні посилання для перевірки завдань:</p>
    <ul>
        <li><b>Завдання 1 (Множення):</b> <a href="/multiply/5">/multiply/5</a></li>
        <li><b>Завдання 2 (Факторіал):</b> <a href="/factorial?num=5">/factorial?num=5</a></li>
        <li><b>Завдання 3 (Парність):</b> <a href="/even_odd/10">/even_odd/10</a></li>
        <li><b>Завдання 4 (Калькулятор):</b> <a href="/calc?a=10&b=2&op=add">/calc?a=10&b=2&op=add</a></li>
        <li><b>Завдання 5 (Прості числа):</b> <a href="/primes?limit=20">/primes?limit=20</a></li>
    </ul>
    <p><i>Примітка: Ви можете змінювати числа прямо в адресному рядку браузера.</i></p>
    """

@app.route('/multiply/<int:n>')
def multiply(n):
    res = ""
    for i in range(1, 11):
        res += f"{n} x {i} = {n * i}\n"
    return res

@app.route('/factorial')
def factorial():
    num_str = request.args.get('num')
    if not num_str or not num_str.isdigit():
        return "Будь ласка, вкажіть коректне число (наприклад: ?num=5)"
    num = int(num_str)
    res = 1
    for i in range(1, num + 1):
        res *= i
    return f"Факторіал числа {num} дорівнює {res}"

@app.route('/even_odd/<int:n>')
def even_odd(n):
    status = "парним" if n % 2 == 0 else "непарним"
    return f"Число {n} є {status}"

@app.route('/calc')
def calc():
    try:
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        op = request.args.get('op')
        if op == 'add': res, sym = a + b, "+"
        elif op == 'sub': res, sym = a - b, "-"
        elif op == 'mul': res, sym = a * b, "*"
        elif op == 'div':
            if b == 0: return "Помилка: Ділення на нуль"
            res, sym = a / b, "/"
        else: return "Операція не підтримується"
        return f"Результат: {a} {sym} {b} = {res}"
    except:
        return "Вкажіть числа a та b"

@app.route('/primes')
def primes():
    limit_str = request.args.get('limit')
    try:
        limit = int(limit_str)
        if limit < 2: return "Вкажіть число більше 1"
        res = []
        for num in range(2, limit + 1):
            if all(num % i != 0 for i in range(2, int(num**0.5) + 1)):
                res.append(str(num))
        return f"Прості числа до {limit}: " + ", ".join(res)
    except:
        return "Вкажіть число limit"

if __name__ == '__main__':
    app.run(debug=True)