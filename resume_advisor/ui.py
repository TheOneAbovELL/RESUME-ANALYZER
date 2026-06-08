import datetime
import os
import platform
import random
import secrets
import socket
import time

import geocoder
import pandas as pd
import plotly.express as px
import streamlit as st
from geopy.geocoders import Nominatim
from PIL import Image
from streamlit_tags import st_tags

from .core import extract_pdf_text, get_csv_download_link, render_pdf
from .db import connect_db, insert_feedback, insert_user_data
from .recommendations import choose_recommendation, detect_candidate_level, score_resume
from .resources import (
    android_course,
    ds_course,
    interview_videos,
    ios_course,
    resume_videos,
    uiux_course,
    web_course,
)
from pyresparser import ResumeParser


def _build_sidebar():
    st.sidebar.markdown('# Select Section')
    return st.sidebar.selectbox('Go to', ['User', 'Feedback', 'About', 'Admin'])


def _load_logo():
    logo_path = os.path.join('assets', 'logo', 'RESUM.png')
    if os.path.exists(logo_path):
        st.image(Image.open(logo_path), use_column_width=True)
    else:
        st.title('Omjee Resume Advisor')


def _get_geodata():
    host_name = socket.gethostname()
    ip_add = socket.gethostbyname(host_name)
    dev_user = os.getlogin()
    os_name_ver = f'{platform.system()} {platform.release()}'
    latlong = geocoder.ip('me').latlng
    geolocator = Nominatim(user_agent='resume-advisor')
    location = geolocator.reverse(latlong, language='en') if latlong else None
    address = location.raw.get('address', {}) if location else {}
    return host_name, ip_add, dev_user, os_name_ver, latlong, address.get('city', ''), address.get('state', ''), address.get('country', '')


def _recommend_courses(track_name):
    if track_name == 'Data Science':
        return ds_course
    if track_name == 'Web Development':
        return web_course
    if track_name == 'Android Development':
        return android_course
    if track_name == 'iOS Development':
        return ios_course
    if track_name == 'UI/UX Development':
        return uiux_course
    return []


def _render_user_section(connection):
    st.markdown('<h5 style="text-align:left; color:#021659;">Upload your resume to get personalized recommendations.</h5>', unsafe_allow_html=True)
    name = st.text_input('Name*')
    email = st.text_input('Email*')
    mobile = st.text_input('Mobile Number*')

    resume_file = st.file_uploader('Upload Resume (PDF only)', type=['pdf'])
    if resume_file is None:
        return

    with st.spinner('Analyzing resume...'):
        time.sleep(2)

    os.makedirs('uploads', exist_ok=True)
    upload_path = os.path.join('uploads', resume_file.name)
    with open(upload_path, 'wb') as handler:
        handler.write(resume_file.getbuffer())

    render_pdf(upload_path)
    parsed_resume = ResumeParser(upload_path).get_extracted_data()
    resume_text = extract_pdf_text(upload_path)

    if not parsed_resume:
        st.error('Unable to extract resume details.')
        return

    st.header('Resume Analysis')
    st.success(f'Hello {parsed_resume.get("name", "Candidate")}')
    st.subheader('Extracted Information')
    st.text(f"Name: {parsed_resume.get('name', '')}")
    st.text(f"Email: {parsed_resume.get('email', '')}")
    st.text(f"Contact: {parsed_resume.get('mobile_number', '')}")
    st.text(f"Degree: {parsed_resume.get('degree', '')}")
    st.text(f"Resume pages: {parsed_resume.get('no_of_pages', '')}")

    candidate_level = detect_candidate_level(resume_text, parsed_resume.get('no_of_pages', 0))
    if candidate_level == 'Intermediate':
        st.markdown('<h4 style="color:#1ed760;">You are at intermediate level!</h4>', unsafe_allow_html=True)
    elif candidate_level == 'Experienced':
        st.markdown('<h4 style="color:#fba171;">You are at experience level!</h4>', unsafe_allow_html=True)
    elif candidate_level == 'NA':
        st.markdown('<h4 style="color:#d73b5c;">You are at Fresher level!</h4>', unsafe_allow_html=True)
    else:
        st.markdown('<h4 style="color:#fba171;">You are at Fresher level!!</h4>', unsafe_allow_html=True)

    st.subheader('Skills Recommendation')
    skills = parsed_resume.get('skills', []) or []
    st_tags(label='Your Current Skills', text='Detected skills from resume', value=skills, key='user_skills')

    track_name, recommended_skills, _ = choose_recommendation(skills)
    if track_name != 'NA':
        st.success(f'Our analysis suggests you are headed toward {track_name} roles.')
    else:
        st.warning('Currently the tool is optimized for Data Science, Web, Android, iOS, and UI/UX roles.')

    st_tags(label='Recommended Skills', text='Suggested skills for your resume', value=recommended_skills, key='recommended_skills')
    course_list = _recommend_courses(track_name)
    if course_list:
        st.subheader('Course & Certification Recommendations')
        count = st.slider('Number of recommendations', 1, min(10, len(course_list)), 5)
        random.shuffle(course_list)
        for index, (title, link) in enumerate(course_list[:count], start=1):
            st.markdown(f'{index}. [{title}]({link})')

    st.subheader('Resume Tips & Ideas')
    resume_score_value = score_resume(resume_text)

    if 'Objective' in resume_text or 'Summary' in resume_text:
        st.markdown('<h5 style="color:#1ed760;">[+] Awesome! You have added Objective/Summary</h5>', unsafe_allow_html=True)
    else:
        st.markdown('<h5>Please add your career objective.</h5>', unsafe_allow_html=True)
    if 'Education' in resume_text or 'School' in resume_text or 'College' in resume_text:
        st.markdown('<h5 style="color:#1ed760;">[+] Awesome! You have added Education Details</h5>', unsafe_allow_html=True)
    else:
        st.markdown('<h5>Please add education details.</h5>', unsafe_allow_html=True)
    if 'EXPERIENCE' in resume_text or 'Experience' in resume_text or 'WORK EXPERIENCE' in resume_text or 'Work Experience' in resume_text:
        st.markdown('<h5 style="color:#1ed760;">[+] Awesome! You have added Experience</h5>', unsafe_allow_html=True)
    else:
        st.markdown('<h5>Please add experience details.</h5>', unsafe_allow_html=True)
    if 'INTERNSHIPS' in resume_text or 'INTERNSHIP' in resume_text or 'Internships' in resume_text or 'Internship' in resume_text:
        st.markdown('<h5 style="color:#1ed760;">[+] Awesome! You have added Internships</h5>', unsafe_allow_html=True)
    else:
        st.markdown('<h5>Please add internships.</h5>', unsafe_allow_html=True)
    if 'SKILLS' in resume_text or 'SKILL' in resume_text or 'Skills' in resume_text or 'Skill' in resume_text:
        st.markdown('<h5 style="color:#1ed760;">[+] Awesome! You have added Skills</h5>', unsafe_allow_html=True)
    else:
        st.markdown('<h5>Please add skills.</h5>', unsafe_allow_html=True)
    if 'HOBBIES' in resume_text or 'Hobbies' in resume_text:
        st.markdown('<h5 style="color:#1ed760;">[+] Awesome! You have added Hobbies</h5>', unsafe_allow_html=True)
    else:
        st.markdown('<h5>Please add hobbies.</h5>', unsafe_allow_html=True)
    if 'INTERESTS' in resume_text or 'Interests' in resume_text:
        st.markdown('<h5 style="color:#1ed760;">[+] Awesome! You have added Interest</h5>', unsafe_allow_html=True)
    else:
        st.markdown('<h5>Please add interests.</h5>', unsafe_allow_html=True)
    if 'ACHIEVEMENTS' in resume_text or 'Achievements' in resume_text:
        st.markdown('<h5 style="color:#1ed760;">[+] Awesome! You have added Achievements</h5>', unsafe_allow_html=True)
    else:
        st.markdown('<h5>Please add achievements.</h5>', unsafe_allow_html=True)
    if 'CERTIFICATIONS' in resume_text or 'Certifications' in resume_text or 'Certification' in resume_text:
        st.markdown('<h5 style="color:#1ed760;">[+] Awesome! You have added Certifications</h5>', unsafe_allow_html=True)
    else:
        st.markdown('<h5>Please add certifications.</h5>', unsafe_allow_html=True)
    if 'PROJECTS' in resume_text or 'PROJECT' in resume_text or 'Projects' in resume_text or 'Project' in resume_text:
        st.markdown('<h5 style="color:#1ed760;">[+] Awesome! You have added Projects</h5>', unsafe_allow_html=True)
    else:
        st.markdown('<h5>Please add projects.</h5>', unsafe_allow_html=True)

    st.subheader('Resume Score')
    progress = st.progress(0)
    for step in range(resume_score_value):
        time.sleep(0.05)
        progress.progress(step + 1)
    st.success(f'Your Resume Writing Score: {resume_score_value}')
    st.warning('This score is based on resume content structure.')

    host_name, ip_add, dev_user, os_name_ver, latlong, city, state, country = _get_geodata()
    record = (
        secrets.token_urlsafe(12),
        ip_add,
        host_name,
        dev_user,
        os_name_ver,
        str(latlong),
        city,
        state,
        country,
        name,
        email,
        mobile,
        parsed_resume.get('name', ''),
        parsed_resume.get('email', ''),
        str(resume_score_value),
        datetime.datetime.utcnow().strftime('%Y-%m-%d_%H:%M:%S'),
        str(parsed_resume.get('no_of_pages', 0)),
        track_name,
        candidate_level,
        str(skills),
        str(recommended_skills),
        str(_recommend_courses(track_name)),
        resume_file.name,
    )
    insert_user_data(connection, record)

    st.header('Bonus Resources')
    st.video(random.choice(resume_videos))
    st.video(random.choice(interview_videos))
    st.balloons()


def _render_feedback_section(connection):
    st.subheader('Feedback')
    with st.form('feedback_form'):
        name = st.text_input('Name')
        email = st.text_input('Email')
        score = st.slider('Rate the tool', 1, 5)
        comment = st.text_input('Comments')
        submitted = st.form_submit_button('Submit')
        if submitted:
            insert_feedback(
                connection,
                (name, email, score, comment, datetime.datetime.utcnow().strftime('%Y-%m-%d_%H:%M:%S')),
            )
            st.success('Thanks! Your feedback is saved.')
            st.balloons()

    feedback_data = pd.read_sql('SELECT * FROM user_feedback', connection)
    st.subheader('Feedback Summary')
    labels = feedback_data['feed_score'].unique()
    values = feedback_data['feed_score'].value_counts()
    fig = __import__('plotly.express').express.pie(values=values, names=labels, title='User ratings')
    st.plotly_chart(fig)
    cursor = connection.cursor()
    cursor.execute('SELECT feed_name, comments FROM user_feedback')
    history = cursor.fetchall()
    st.subheader('Comment History')
    st.dataframe(pd.DataFrame(history, columns=['User', 'Comment']))


def _render_about_section():
    st.subheader('About Omjee Resume Advisor')
    st.markdown(
        '''
        Omjee Resume Advisor parses PDF resumes, extracts key details, and suggests improvements for better career visibility.

        Use the User section to analyze resumes, Feedback to share opinions, and Admin to review results.
        ''',
        unsafe_allow_html=True,
    )
    st.markdown('Built with 💡 by Omjee')


def _render_admin_section(connection):
    st.subheader('Admin Portal')
    username = st.text_input('Username')
    password = st.text_input('Password', type='password')
    if st.button('Login'):
        if username == 'admin' and password == 'admin@omjee':
            user_data = pd.read_sql('SELECT * FROM user_data', connection)
            st.dataframe(user_data)
            st.markdown(get_csv_download_link(user_data, 'user_data.csv', 'Download user report'), unsafe_allow_html=True)
            feedback_data = pd.read_sql('SELECT * FROM user_feedback', connection)
            st.dataframe(feedback_data)
            values = len(user_data)
            st.success(f'Welcome Admin! Total {values} users have used the tool.')
        else:
            st.error('Invalid credentials')


def main():
    st.set_page_config(page_title='Omjee Resume Advisor', page_icon=os.path.join('assets', 'logo', 'recommend.png'))
    _load_logo()
    section = _build_sidebar()
    connection = connect_db()

    if section == 'User':
        _render_user_section(connection)
    elif section == 'Feedback':
        _render_feedback_section(connection)
    elif section == 'About':
        _render_about_section()
    else:
        _render_admin_section(connection)
