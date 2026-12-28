# BookMyShow – Movie Ticket Booking Website

BookMyShow is a Django-based Movie Ticket Booking Web Application designed to make online movie ticket booking simple and convenient. Users can explore available movies, view movie details, and book movie tickets through an easy-to-use interface.

## Features

- **Movie Browsing:** Explore available movies through an organized movie listing.
- **Movie Details:** View detailed information about selected movies.
- **Movie Selection:** Select movies for the ticket booking process.
- **Online Ticket Booking:** Book movie tickets through the website.
- **User-Friendly Interface:** Simple and easy-to-navigate website design.
- **Dynamic Web Pages:** Display movie-related information using Django templates.
- **Backend Integration:** Handle application functionality using Python and Django.

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML5, CSS3, JavaScript
- **Database:** Update according to your actual project database.

## Project Structure

```text
BookMyShow/
├── manage.py
├── requirements.txt
├── myproject/             # Main Django project settings
├── myapp/                 # Application views, models and URLs
├── templates/             # HTML templates
├── static/                # CSS, JavaScript and images
└── media/                 # Uploaded media files (if used)
```

*Note: Update the folder names according to your actual Django project structure.*

## Screenshots

Add your actual project screenshots inside the `screenshots/` folder.

- **Home Page:** `![Home Page](screenshots/home.png)`
- **Movie Listing:** `![Movie Listing](screenshots/movies.png)`
- **Movie Details:** `![Movie Details](screenshots/movie-details.png)`
- **Ticket Booking:** `![Ticket Booking](screenshots/booking.png)`

## Installation Guide

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/bookmyshow-movie-booking.git
cd bookmyshow-movie-booking
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Database

Configure your database settings in Django's `settings.py` according to your project setup.

### 5. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

`http://127.0.0.1:8000/`

## Known Limitations

- The application is currently configured for local development.
- Movie and booking availability depends on the data stored in the database.
- Production deployment requires proper server and database configuration.

## Future Roadmap

- Add movie search and category filters.
- Implement theatre and showtime selection.
- Add interactive seat selection.
- Integrate secure online payment functionality.
- Generate digital booking confirmations.
- Add user booking history and cancellation options.
