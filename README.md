# 🌐 Blog Sphere – Django Blogging Platform

Blog Sphere is a dynamic, multi-user blogging platform developed using **Python and Django**. It allows users to explore articles, register and log in, publish blog posts, upload featured images, browse content by categories, and interact through comments.

The project includes a dedicated dashboard for managing blog posts, categories, and users. It is deployed on **PythonAnywhere**.

## 🚀 Live Demo

- **Live Website:** [https://mahesh07.pythonanywhere.com/](https://mahesh07.pythonanywhere.com/)
- **GitHub Repository:** [https://github.com/maheshsuyal/blog-sphere](https://github.com/maheshsuyal/blog-sphere)

---

## ✨ Key Features

### 👤 User Authentication

- User registration with username, email, and password.
- User login and logout functionality.
- Django's built-in authentication system.
- Authenticated users can access the dashboard.
- Users can participate in blog discussions through comments.

### 📝 Blog Management

- Create, edit, and manage blog posts.
- Add blog titles, descriptions, and content.
- Upload featured images using Django ImageField.
- Organize posts into different categories.
- Set post status as Draft or Published.
- Mark posts as featured.
- Automatically generate unique URL-friendly slugs from blog titles.
- Display publication dates and author information.

### 📂 Category Management

- Create new blog categories.
- Edit existing categories.
- Delete categories.
- Browse articles based on selected categories.

### 💬 Comment System

- Authenticated users can comment on blog posts.
- Display comments with usernames and timestamps.
- Show the total number of comments on each article.
- Comments are connected to their respective users and blog posts.

### 🔍 Search Functionality

- Search published blog posts.
- Search articles by title, short description, and content.
- Display matching search results dynamically.

### 📊 Admin Dashboard

- Dashboard displaying total categories and blog posts.
- Manage blog posts through a dedicated interface.
- Add, edit, and delete categories.
- Manage registered users.
- Add and update user information.
- Manage blog publication status and featured posts.

### 🌍 Dynamic Website Content

- Featured posts section on the homepage.
- Recent articles section.
- Individual blog detail pages.
- Dynamic category navigation.
- About section managed through the database.
- Social media links managed dynamically.
- Custom 404 error page.

---

## 🛠️ Technologies Used

| Technology               | Purpose                      |
| ------------------------ | ---------------------------- |
| Python                   | Backend programming          |
| Django                   | Web framework                |
| SQLite                   | Database                     |
| HTML5                    | Web page structure           |
| CSS3                     | Styling                      |
| Bootstrap 4              | Responsive UI components     |
| Django Template Language | Dynamic frontend rendering   |
| Pillow                   | Image processing and uploads |
| Django Authentication    | User registration and login  |
| Django ORM               | Database operations          |
| django-crispy-forms      | Form rendering               |
| Git & GitHub             | Version control              |
| PythonAnywhere           | Application deployment       |

---

## 📁 Project Structure

```text
blog-sphere/
│
├── blog_main/
│   ├── static/
│   │   ├── css/
│   │   └── images/
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── forms.py
│   └── wsgi.py
│
├── blogs/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── context_processors.py
│
├── dashboards/
│   ├── migrations/
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── features/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── admin.py
│
├── templates/
│   ├── dashboard/
│   ├── base.html
│   ├── home.html
│   ├── blogs.html
│   ├── login.html
│   ├── register.html
│   ├── search.html
│   └── 404.html
│
├── media/
│   └── uploads/
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🗄️ Database Models

The project uses Django ORM and SQLite for database management.

### 1. User

Uses Django's built-in User model to manage user accounts and authentication.

### 2. Category

Stores blog categories with category names and timestamps.

### 3. Blog

Stores blog information, including:

- Title
- Slug
- Category
- Author
- Featured image
- Short description
- Blog content
- Draft/Published status
- Featured post status
- Created and updated timestamps

### 4. Comment

Stores user comments associated with individual blog posts.

### 5. About

Stores the website's heading and description.

### 6. SocialLinks

Stores social media platform names and their respective URLs.

---

## ⚙️ Installation and Setup

Follow these steps to run Blog Sphere locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/maheshsuyal/blog-sphere.git
```

### Step 2: Navigate to the Project Directory

```bash
cd blog-sphere
```

### Step 3: Create a Virtual Environment

**Windows:**

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create a Superuser

```bash
python manage.py createsuperuser
```

Enter your username, email, and password.

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

---

## ☁️ Deployment

Blog Sphere has been deployed on **PythonAnywhere**.

The deployment involves:

- Setting up a Python virtual environment.
- Installing project dependencies.
- Configuring the Django WSGI application.
- Configuring the production database.
- Setting up static and media file mappings.
- Running the application through PythonAnywhere's web hosting environment.

---

## 📚 What I Learned

While developing this project, I gained practical experience in:

- Building web applications using the Django framework.
- Understanding Django's MVT architecture.
- Creating and managing Django models.
- Performing database operations using Django ORM.
- Implementing user registration and authentication.
- Handling GET and POST requests.
- Working with Django ModelForms.
- Implementing CRUD operations.
- Managing file and image uploads.
- Creating dynamic templates using Django Template Language.
- Implementing search and category-based filtering.
- Deploying a Django application on PythonAnywhere.
- Managing project code using Git and GitHub.

---

## 🔮 Future Enhancements

- Implement advanced role-based access control.
- Add pagination for blog listings.
- Improve search with additional filters.
- Add comment moderation.
- Introduce user profile management.
- Add automated testing for application functionality.
- Improve production database and backup management.

---

## 👨‍💻 Author

**Mahesh Suyal**

B.Tech – Computer Science and Engineering

- GitHub: [https://github.com/maheshsuyal](https://github.com/maheshsuyal)

---

⭐ If you find this project useful, consider giving the repository a star!
