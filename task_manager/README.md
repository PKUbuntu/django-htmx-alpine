# task_manager

Task management application built with Django, HTMX, and Alpine.js.

## Features

- Create, read, update, and delete tasks
- Mark tasks as complete/incomplete without page refresh
- Filter tasks by status (all, active, completed)
- Search tasks with debounced requests
- Responsive design
- Confirmation dialogs for deletions

## Installation

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Start the development server:
   ```bash
   python manage.py runserver
   ```

## Technology Stack

- **Backend**: Django
- **Dynamic HTML**: HTMX
- **Reactive Components**: Alpine.js
- **Styling**: CSS (can be extended with Bootstrap, Tailwind, etc.)
