from django.shortcuts import render

announcements = [
    {'id': 1, 'title': 'October', 'content': 'Teachers month and midterms exam.'},
    {'id': 2, 'title': '2025', 'content': 'A year full of challenges.'},
    {'id': 3, 'title': 'No classes', 'content': 'Because of hand, foot, and mouth diseases.'},
    {'id': 4, 'title': 'December', 'content': 'Christmas is coming and money is waving.'},
    {'id': 5, 'title': 'Quote', 'content': 'A more forgiving attitude makes it easier to develop wisdom…Likewise a deeper capacity for wisdom makes it easier to forgive.'},
]

def home(request):
    return render(request, 'announcements/home.html')

def list_announcements(request):
    return render(request, 'announcements/list.html', {'announcements': announcements})

def announcement_detail(request, id):
    announcement = next((a for a in announcements if a['id'] == id), None)
    if not announcement:
        return render(request, 'announcements/detail.html', {'announcement': None})

    words = announcement['content'].split()
    word_limit = 5  
    short_content = ' '.join(words[:word_limit]) + ('...' if len(words) > word_limit else '')
    is_long = len(words) > word_limit

    context = {
        'announcement': announcement,
        'short_content': short_content,
        'is_long': is_long
    }
    return render(request, 'announcements/detail.html', context)
