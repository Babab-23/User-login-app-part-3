from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary data store (you could replace this with a database)
resume_data = {}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    global resume_data

    resume_data = {
        'name': request.form['name'],
        'email': request.form['email'],
        'phone': request.form['phone'],
        'summary': request.form['summary'],
        'skills': request.form['skills'].split(','),  # comma-separated
        'education': request.form['education'],
        'experience': request.form['experience']
    }

    return redirect(url_for('resume'))

@app.route('/resume')
def resume():
    return render_template('resume.html', data=resume_data)

if __name__ == '__main__':
    app.run(debug=True)
