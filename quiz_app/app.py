from flask import Flask, session, request, redirect, render_template, url_for
from random import shuffle
from db_scripts import init_db, add_sample_data, get_quises, get_question_after, check_answer

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'


def start_quiz(quiz_id):
    session['quiz'] = int(quiz_id)
    session['last_question'] = 0
    session['answers'] = 0
    session['total'] = 0


def end_quiz():
    session.clear()


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        quiz_id = request.form.get('quiz')
        start_quiz(quiz_id)
        return redirect(url_for('test'))

    quizzes = get_quises()
    return render_template('start.html', q_list=quizzes)


@app.route('/test', methods=['GET', 'POST'])
def test():
    if 'quiz' not in session:
        return redirect(url_for('index'))

    if request.method == 'POST':
        answer = request.form.get('ans_text')
        q_id = int(request.form.get('q_id'))

        session['last_question'] = q_id
        session['total'] += 1

        if check_answer(q_id, answer):
            session['answers'] += 1

    next_question = get_question_after(session['last_question'], session['quiz'])

    if next_question is None:
        return redirect(url_for('result'))

    answers_list = [
        next_question[2],
        next_question[3],
        next_question[4],
        next_question[5]
    ]

    shuffle(answers_list)

    return render_template(
        'test.html',
        question=next_question[1],
        quest_id=next_question[0],
        answers_list=answers_list
    )


@app.route('/result')
def result():
    right = session.get('answers', 0)
    total = session.get('total', 0)

    percentage = 0
    if total > 0:
        percentage = round((right / total) * 100, 1)

    end_quiz()

    return render_template(
        'result.html',
        right=right,
        total=total,
        percentage=percentage
    )


if __name__ == "__main__":
    init_db()
    add_sample_data()
    app.run(debug=True)
