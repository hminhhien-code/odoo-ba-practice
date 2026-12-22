{
    'name': 'eLearning Quiz Retake',
    'version': '1.0.0',
    'author': 'Streamline Store',
    'category': 'Website/eLearning',
    'summary': 'Let attendees retake the quiz of a content they already completed',
    'description': """
Once a content quiz is completed, eLearning locks it; only course editors get a Reset
button. This module shows a Retake quiz button to the attendees too.

The button marks the content as not done, as "Mark To Do" already does in documentation
courses: the karma won by the quiz is taken back and the attempts count is kept, so the
next success gives the reward of the next attempt and retaking cannot be used to farm
karma.
""",
    'depends': ['website_slides'],
    'assets': {
        'web.assets_frontend': [
            'website_slides_quiz_retake/static/src/interactions/slides_course_quiz.js',
            'website_slides_quiz_retake/static/src/xml/slide_quiz.xml',
        ],
        'web.assets_tests': [
            'website_slides_quiz_retake/static/tests/tours/*.js',
        ],
    },
    'license': 'LGPL-3',
}
