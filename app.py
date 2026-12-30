
from flask import Flask, render_template, request, redirect, url_for, flash, get_flashed_messages
import mysql.connector

app = Flask(__name__)
app.secret_key = "average_calculator_secret_key"

@app.route('/', methods=['GET', 'POST'])
def home():

    result = None

    import os

    db = mysql.connector.connect(
        host=os.environ.get("TIDB_HOST"),
        port=4000,
        user=os.environ.get("TIDB_USER"),
        password=os.environ.get("TIDB_PASSWORD"),
        database="calculator_db",
        ssl_verify_cert=True,
        ssl_verify_identity=True,
        ssl_ca="isrgrootx1.pem",
        use_pure=True
    )

    cursor = db.cursor()

    if request.method == 'POST':

        a = float(request.form['num1'])
        b = float(request.form['num2'])
        c = float(request.form['num3'])

        result = (a + b + c) / 3

        query = """
        INSERT INTO average (num1, num2, num3, result)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (a, b, c, result))
        db.commit()

        cursor.close()
        db.close()

        flash(str(result))

        return redirect(url_for('home'))

    messages = get_flashed_messages()

    if messages:
        result = messages[0]

    cursor.execute("SELECT * FROM average ORDER BY id DESC")
    records = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template(
        'index.html',
        result=result,
        records=records
    )

if __name__ == '__main__':
    app.run(debug=True)


