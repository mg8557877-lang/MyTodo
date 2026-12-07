from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# הגדרת נושא לכל קטגוריה
themes = {'עבודה': 'work', 'לימודים': 'study', 'בית': 'home', 'פנאי': 'fun'}
tasks = { 'עבודה': [], 'לימודים': [], 'בית': [], 'פנאי': [] }

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/category/<name>')
def show_category(name):
    cat_tasks = tasks.get(name, [])
    # חישוב אחוזים למד התקדמות
    total = len(cat_tasks)
    done = sum(1 for t in cat_tasks if t['done'])
    progress = (done / total * 100) if total > 0 else 0
    return render_template('tasks.html', category=name, tasks=cat_tasks, theme=themes[name], progress=progress)

@app.route('/add/<category>', methods=['POST'])
def add(category):
    tasks[category].append({'name': request.form['task'], 'date': request.form['date'], 'done': False})
    return redirect(f'/category/{category}')

@app.route('/toggle/<category>/<int:index>')
def toggle(category, index):
    tasks[category][index]['done'] = not tasks[category][index]['done']
    return redirect(f'/category/{category}')

if __name__ == '__main__':
    app.run(debug=True)