from django.shortcuts import render

def index(request):
    info = {
        'welcome': 'Welcome to my bookstore',
        'bookstore_name': 'Yuliya`s books',
        'est': '2025',
        'about': 'This is a bookstore page that was created in order to learn Django!',
    }
    return render(request, 'Bookstore/index.html', context=info)

def books(request):
    books = ['On the Origin of Species',
             '1984',
             'The Great Gatsby',
             'War and Peace',
             'Lord Of The Rings',
            ]
    return render(request, 'Bookstore/books.html', context={'books':books})

def about(request):
    info = {
        'bookstore_name': 'Yuliya`s books',
        'mission': 'Promote reading for all ages.\nProvide a curated selection of classic and modern literature.\nHost community events and book clubs.\nOffer a welcoming and inspiring environment for book lovers.',
        'address': 'Street 123, 456 78 Stockholm',
        'tel_number': '123 456 78 90',

    }
    return render(request, 'Bookstore/about.html', context=info)

def relative(request):
    return render(request, 'Bookstore/relative_url_templates.html')
