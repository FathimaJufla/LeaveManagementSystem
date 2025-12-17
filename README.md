# Leave Management System (LMS)

A Django-based web application for managing student and teacher accounts with separate authentication systems. The system provides registration and login functionality for both students and teachers, with personalized dashboards.

## Features

- **User Registration**: Separate registration forms for students and teachers
- **User Authentication**: Login system with session management
- **Department Selection**: Dropdown selection for departments (FS A, FS B, FS C)
- **Personalized Dashboards**: Welcome pages displaying logged-in user's name
- **Session Management**: Secure session-based authentication
- **Modern UI**: Responsive design using Tailwind CSS

## Technologies Used

- **Backend**: Django 5.2
- **Database**: SQLite3
- **Frontend**: HTML, Tailwind CSS
- **Python**: 3.x

## Project Structure

```
lms_project/
├── lms_project/          # Main project configuration
│   ├── settings.py       # Django settings
│   ├── urls.py           # Main URL configuration
│   └── wsgi.py
├── lmsapp/               # Main app
│   ├── views.py          # Home page view
│   └── urls.py
├── studentapp/           # Student application
│   ├── models.py         # Student model
│   ├── views.py          # Student views (register, login, dashboard)
│   ├── forms.py          # Student registration form
│   └── urls.py           # Student URL patterns
├── teacherapp/           # Teacher application
│   ├── models.py         # Teacher model
│   ├── views.py          # Teacher views (register, login, dashboard)
│   ├── forms.py          # Teacher registration form
│   └── urls.py           # Teacher URL patterns
├── templates/            # HTML templates
│   ├── home.html         # Home page
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   ├── student_dashboard.html  # Student dashboard
│   └── teacher_dashboard.html  # Teacher dashboard
├── db.sqlite3            # SQLite database
└── manage.py             # Django management script
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Steps

1. **Clone or navigate to the project directory**
   ```bash
   cd lms_project
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Django**
   ```bash
   pip install django
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (optional, for admin access)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Home page: `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## URL Patterns

### Main URLs
- `/` - Home page
- `/admin/` - Django admin panel

### Student URLs
- `/student/` - Student dashboard
- `/student/login/` - Student login page
- `/student/register/` - Student registration page

### Teacher URLs
- `/teacher/` - Teacher dashboard
- `/teacher/login/` - Teacher login page
- `/teacher/register/` - Teacher registration page

## Models

### Student Model
- `name`: CharField (max_length=30)
- `department`: CharField with choices (FS A, FS B, FS C)
- `email`: EmailField (unique)
- `password`: CharField (max_length=100)

### Teacher Model
- `name`: CharField (max_length=30)
- `department`: CharField with choices (FS A, FS B, FS C)
- `email`: EmailField (unique)
- `password`: CharField (max_length=100)

## Usage

### For Students

1. **Registration**
   - Navigate to `/student/register/`
   - Fill in the registration form:
     - Name
     - Department (select from dropdown)
     - Email (must be unique)
     - Password
   - Click "Sign Up"
   - You'll be redirected to the login page

2. **Login**
   - Navigate to `/student/login/`
   - Enter your email and password
   - Click "Sign in"
   - You'll be redirected to your dashboard

3. **Dashboard**
   - View personalized welcome message with your name

### For Teachers

1. **Registration**
   - Navigate to `/teacher/register/`
   - Fill in the registration form (same fields as student)
   - Click "Sign Up"
   - You'll be redirected to the login page

2. **Login**
   - Navigate to `/teacher/login/`
   - Enter your email and password
   - Click "Sign in"
   - You'll be redirected to your dashboard

3. **Dashboard**
   - View personalized welcome message with your name

## Features in Detail

### Registration Form
- Validates email uniqueness
- Department selection via dropdown
- Password field (hidden input)
- Form validation with error handling

### Login System
- Email and password authentication
- Session-based authentication
- Error messages for invalid credentials
- Automatic redirect to dashboard on success

### Session Management
- User ID and name stored in session
- Session persists across requests
- Secure session handling

## Development Notes

- The project uses SQLite3 as the default database
- Passwords are stored in plain text (not recommended for production)
- Session data is stored server-side
- CSRF protection is enabled
- Debug mode is enabled (set `DEBUG = False` for production)

## Security Considerations

⚠️ **Important**: This is a development project. For production use, consider:

1. **Password Hashing**: Use Django's built-in password hashing (e.g., `make_password()` and `check_password()`)
2. **HTTPS**: Enable HTTPS for secure data transmission
3. **Environment Variables**: Store `SECRET_KEY` and sensitive data in environment variables
4. **Debug Mode**: Set `DEBUG = False` in production
5. **Allowed Hosts**: Configure `ALLOWED_HOSTS` properly
6. **Database**: Consider using PostgreSQL or MySQL for production
7. **Session Security**: Configure secure session cookies

## Future Enhancements

- [ ] Password hashing implementation
- [ ] Leave request functionality
- [ ] Leave approval/rejection system
- [ ] Leave history tracking
- [ ] Email notifications
- [ ] User profile management
- [ ] Password reset functionality
- [ ] Admin panel customization
- [ ] API endpoints
- [ ] Unit tests

## Contributing

This is a learning project. Feel free to fork, modify, and enhance as needed.

## License

This project is open source and available for educational purposes.

## Author

**Fathima Jufla**

Developed as part of Django learning project.

---

**Note**: This project is for educational purposes. Ensure proper security measures are implemented before deploying to production.

