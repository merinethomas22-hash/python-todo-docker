from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

app.jinja_env.globals.update(enumerate=enumerate)

tasks = []

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        tasks.append({'text': task, 'done': False})
    return redirect(url_for('index'))

@app.route('/delete/<int:index>')
def delete(index):
    tasks.pop(index)
    return redirect(url_for('index'))

@app.route('/complete/<int:index>')
def complete(index):
    tasks[index]['done'] = not tasks[index]['done']
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)