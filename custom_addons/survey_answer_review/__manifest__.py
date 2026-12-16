{
    'name': 'Survey Answer Review',
    'version': '1.0.0',
    'author': 'Streamline Store',
    'category': 'Marketing/Surveys',
    'summary': 'Explain answers and let participants retake the questions they got wrong',
    'depends': ['survey'],
    'data': [
        'views/survey_question_views.xml',
        'views/survey_survey_views.xml',
        'views/survey_templates.xml',
    ],
    'assets': {
        'survey.survey_assets': [
            'survey_answer_review/static/src/interactions/survey_form.js',
        ],
    },
    'license': 'LGPL-3',
}
