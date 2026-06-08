from typing import List, Tuple

SKILL_TRACKS = [
    {
        'name': 'Data Science',
        'match': ['tensorflow', 'keras', 'pytorch', 'machine learning', 'deep learning', 'flask', 'streamlit'],
        'skills': [
            'Data Visualization', 'Predictive Analysis', 'Statistical Modeling', 'Data Mining',
            'Clustering & Classification', 'Data Analytics', 'Quantitative Analysis', 'Web Scraping',
            'ML Algorithms', 'Keras', 'Pytorch', 'Probability', 'Scikit-learn', 'Tensorflow',
            'Flask', 'Streamlit'
        ]
    },
    {
        'name': 'Web Development',
        'match': [
            'react', 'django', 'node js', 'react js', 'php', 'laravel', 'magento', 'wordpress',
            'javascript', 'angular js', 'c#', 'asp.net', 'flask'
        ],
        'skills': [
            'React', 'Django', 'Node JS', 'React JS', 'PHP', 'Laravel', 'Magento', 'WordPress',
            'JavaScript', 'Angular JS', 'C#', 'Flask', 'SDK'
        ]
    },
    {
        'name': 'Android Development',
        'match': ['android', 'android development', 'flutter', 'kotlin', 'xml', 'kivy'],
        'skills': [
            'Android', 'Android development', 'Flutter', 'Kotlin', 'XML', 'Java',
            'Kivy', 'GIT', 'SDK', 'SQLite'
        ]
    },
    {
        'name': 'iOS Development',
        'match': ['ios', 'ios development', 'swift', 'cocoa', 'cocoa touch', 'xcode'],
        'skills': [
            'iOS', 'iOS Development', 'Swift', 'Cocoa', 'Cocoa Touch', 'Xcode',
            'Objective-C', 'SQLite', 'Plist', 'StoreKit', 'UI-Kit', 'AV Foundation', 'Auto-Layout'
        ]
    },
    {
        'name': 'UI/UX Development',
        'match': [
            'ux', 'adobe xd', 'figma', 'zeplin', 'balsamiq', 'prototyping', 'wireframes',
            'storyframes', 'photoshop', 'adobe illustrator', 'after effects', 'premier pro',
            'adobe indesign', 'user research', 'user experience'
        ],
        'skills': [
            'UI', 'User Experience', 'Adobe XD', 'Figma', 'Zeplin', 'Balsamiq', 'Prototyping',
            'Wireframes', 'Storyframes', 'Adobe Photoshop', 'Editing', 'Illustrator',
            'After Effects', 'Premier Pro', 'InDesign', 'Wireframe', 'User Research'
        ]
    }
]

OTHER_SKILLS = [
    'english', 'communication', 'writing', 'microsoft office', 'leadership',
    'customer management', 'social media'
]


def detect_candidate_level(resume_text: str, page_count: int) -> str:
    if page_count < 1:
        return 'NA'

    normalized = resume_text.upper()
    if 'INTERNSHIP' in normalized or 'INTERNSHIPS' in normalized:
        return 'Intermediate'
    if 'EXPERIENCE' in normalized or 'WORK EXPERIENCE' in normalized:
        return 'Experienced'
    return 'Fresher'


def choose_recommendation(skills: List[str]) -> Tuple[str, List[str], str]:
    for skill in skills:
        normalized = skill.lower()
        for track in SKILL_TRACKS:
            if normalized in track['match']:
                return track['name'], track['skills'], track['name']

    return 'NA', ['No Recommendations'], 'No Recommendation Available'


def score_resume(resume_text: str) -> int:
    score = 0
    if 'Objective' in resume_text or 'Summary' in resume_text:
        score += 6
    if 'Education' in resume_text or 'School' in resume_text or 'College' in resume_text:
        score += 12
    if 'EXPERIENCE' in resume_text or 'Experience' in resume_text or 'WORK EXPERIENCE' in resume_text or 'Work Experience' in resume_text:
        score += 16
    if 'INTERNSHIPS' in resume_text or 'INTERNSHIP' in resume_text or 'Internships' in resume_text or 'Internship' in resume_text:
        score += 6
    if 'SKILLS' in resume_text or 'SKILL' in resume_text or 'Skills' in resume_text or 'Skill' in resume_text:
        score += 7
    if 'HOBBIES' in resume_text or 'Hobbies' in resume_text:
        score += 4
    if 'INTERESTS' in resume_text or 'Interests' in resume_text:
        score += 5
    if 'ACHIEVEMENTS' in resume_text or 'Achievements' in resume_text:
        score += 13
    if 'CERTIFICATIONS' in resume_text or 'Certifications' in resume_text or 'Certification' in resume_text:
        score += 12
    if 'PROJECTS' in resume_text or 'PROJECT' in resume_text or 'Projects' in resume_text or 'Project' in resume_text:
        score += 19
    return score
