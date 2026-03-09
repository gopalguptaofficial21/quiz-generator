import streamlit as st

st.set_page_config(page_title='AI Quiz Generator', layout='wide')
st.title('AI Quiz Generator')
st.subheader('Select a topic and generate MCQ questions')

topics = ['Python Programming', 'Machine Learning', 'Artificial Intelligence', 'Data Science']

questions = {
    'Python Programming': [
        {'q': 'Which keyword defines a function in Python?', 'options': ['Select answer', 'func', 'def', 'define', 'function'], 'answer': 'def'},
        {'q': 'Which method adds element at end of list?', 'options': ['Select answer', 'add()', 'append()', 'insert()', 'push()'], 'answer': 'append()'},
        {'q': 'Which symbol is used for comments?', 'options': ['Select answer', '//', '/* */', '#', '--'], 'answer': '#'},
    ],
    'Machine Learning': [
        {'q': 'Which algorithm is used for classification?', 'options': ['Select answer', 'Linear Regression', 'Decision Tree', 'K-Means', 'PCA'], 'answer': 'Decision Tree'},
        {'q': 'Which library is used for ML in Python?', 'options': ['Select answer', 'NumPy', 'Pandas', 'Scikit-learn', 'Matplotlib'], 'answer': 'Scikit-learn'},
        {'q': 'What is overfitting?', 'options': ['Select answer', 'Model performs well', 'Model memorizes training data', 'Model is simple', 'None'], 'answer': 'Model memorizes training data'},
    ],
    'Artificial Intelligence': [
        {'q': 'What is NLP?', 'options': ['Select answer', 'Natural Language Processing', 'New Learning Process', 'Neural Logic Program', 'None'], 'answer': 'Natural Language Processing'},
        {'q': 'Which company made ChatGPT?', 'options': ['Select answer', 'Google', 'Microsoft', 'OpenAI', 'Meta'], 'answer': 'OpenAI'},
        {'q': 'What is neural network inspired by?', 'options': ['Select answer', 'Computer circuits', 'Human brain', 'Solar system', 'None'], 'answer': 'Human brain'},
    ],
    'Data Science': [
        {'q': 'Which library is used for data analysis?', 'options': ['Select answer', 'NumPy', 'Pandas', 'Flask', 'Django'], 'answer': 'Pandas'},
        {'q': 'Which chart shows percentage distribution?', 'options': ['Select answer', 'Bar chart', 'Line chart', 'Pie chart', 'Scatter plot'], 'answer': 'Pie chart'},
        {'q': 'Which library is used for plotting graphs?', 'options': ['Select answer', 'Pandas', 'NumPy', 'Matplotlib', 'Scikit-learn'], 'answer': 'Matplotlib'},
    ],
}

selected_topic = st.selectbox('Select Topic', topics)
num_questions = st.slider('Number of Questions', 1, 3, 3)

if 'quiz_started' not in st.session_state:
    st.session_state.quiz_started = False

if st.button('Generate Quiz'):
    st.session_state.quiz_started = True

if st.session_state.quiz_started:
    st.subheader(f'Quiz on {selected_topic}')
    quiz_questions = questions[selected_topic][:num_questions]

    user_answers = []
    for i, q in enumerate(quiz_questions):
        st.write(f'**Q{i+1}. {q["q"]}**')
        answer = st.radio('', q['options'], key=f'q{i}')
        user_answers.append((answer, q['answer']))
        st.write('---')

    if st.button('Submit Quiz'):
        score = 0
        st.subheader('Results:')
        for i, (user_ans, correct_ans) in enumerate(user_answers):
            if user_ans == correct_ans:
                st.success(f'Q{i+1}: Correct!')
                score += 1
            elif user_ans == 'Select answer':
                st.warning(f'Q{i+1}: Not answered! Correct answer: {correct_ans}')
            else:
                st.error(f'Q{i+1}: Wrong! Correct answer: {correct_ans}')

        st.subheader(f'Your Score: {score}/{num_questions}')
        if score == num_questions:
            st.balloons()
            st.success('Perfect Score! Excellent!')
        elif score >= num_questions // 2:
            st.warning('Good effort! Keep practicing.')
        else:
            st.error('Keep studying and try again!')
