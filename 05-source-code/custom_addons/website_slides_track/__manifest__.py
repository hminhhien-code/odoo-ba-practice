{
    'name': 'eLearning Tracks',
    'version': '1.0.0',
    'author': 'Streamline Store',
    'category': 'Website/eLearning',
    'summary': 'One course, several tracks: learners pick a track and see only its contents',
    'description': """
A course can hold several tracks (a driving licence class, an English level...).
Each content or section is tagged with the tracks it belongs to, or with none when
it is common to all of them. Learners pick a track on the course page, start on the
course's default track, and their progress counts only the contents of their track.
""",
    'depends': ['website_slides'],
    'data': [
        'security/ir.access.csv',
        'views/slide_channel_views.xml',
        'views/slide_slide_views.xml',
        'views/website_slides_templates_course.xml',
    ],
    'license': 'LGPL-3',
}
