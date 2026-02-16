# Django Social Media Platform

A social media platform built with Django and Django REST Framework.

## Features

- User registration and authentication
- Create and manage posts
- Comment on posts
- Like posts
- Follow users
- News feed

## Installation

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## API Endpoints

- POST /api/auth/register - Register user
- POST /api/auth/login - Login
- GET /api/auth/profile - Get profile
- GET /api/posts/ - List posts
- POST /api/posts/ - Create post
- GET /api/posts/feed/ - Get feed
- POST /api/comments/ - Create comment
- POST /api/likes/post/<id>/ - Toggle like
