💧 BiyoRaad – Smart Water Finder

A Web-Based Smart Water Management System for Somaliland

BiyoRaad is a web-based smart water management platform designed to improve access to water information and support better water resource management in Hargeisa and its surrounding districts, Somaliland.

The system connects community members, water officers, and administrators through one platform where users can locate water sources, check water availability, report water-related problems, and manage water services.

Our goal is to use technology to make water information more accessible, encourage community participation, and support effective water management.

⸻

🌍 Project Overview

Access to reliable water information is an important challenge for many communities. People need a convenient way to identify nearby water sources and know whether water is available.

BiyoRaad aims to address this challenge by providing a centralized platform for water source information, community reporting, location management, and water billing operations.

Initial Project Coverage: Hargeisa and its surrounding districts, Maroodi Jeex, Somaliland.

🎯 Project Objectives

* Make water source information easier to access.
* Help communities locate registered water sources.
* Provide information about water availability.
* Allow residents to report water shortages and water-related problems.
* Help water officers monitor and manage water sources.
* Support water usage tracking and billing management.
* Improve communication between communities and water management authorities.

✨ Key Features

1. Water Source Finder

* View registered water sources.
* Explore water source locations.
* Check water availability status.
* View individual water source details.

2. Water Availability Monitoring

Water sources can have the following statuses:

* Available
* Low
* Dry
* Unknown

3. Community Reporting

* Submit water-related reports.
* Report water shortages and problems.
* Track submitted reports.
* Allow authorized officers to review and update reports.

4. Interactive Map

* Explore water source locations.
* View registered locations.
* Support location-based water information.

5. User Management

* User registration and login.
* User profile management.
* Password change functionality.
* Role-based access control.

6. Dashboard

* Community member dashboard.
* Water officer dashboard.
* Administrator dashboard.
* Water management information and statistics.

7. Water Billing Management

* Manage water meters.
* Record water meter readings.
* Generate bills based on recorded usage.
* View billing information.
* Record payments.
* Track overdue bills.

8. Location Management

* Manage regions and districts.
* Manage towns and locations.
* Organize registered water sources by location.

👥 User Roles

Role	Responsibilities
Administrator	Manages users, locations, water sources, and system operations.
Water Officer	Manages water sources, reviews reports, and records meter readings.
Community Member	Finds water sources, submits reports, views usage, and manages bills.

🛠️ Technologies Used

Technology	Purpose
Python	Main programming language
Django 6.1.3	Backend web framework
Django REST Framework	REST API development
HTML5	Web page structure
CSS3	Interface styling
JavaScript	Frontend functionality
Bootstrap 5	Responsive interface
SQLite	Development database
Leaflet	Interactive maps
OpenStreetMap	Map data
Chart.js	Data visualization

📂 Project Structure

BiyoRaad-Final/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── biyoraad/
│   ├── accounts/
│   ├── billing/
│   ├── dashboard/
│   ├── locations/
│   ├── reports/
│   ├── water_sources/
│   ├── assets/
│   └── templates and pages
│
├── design/
│   ├── HTML prototypes
│   ├── css/
│   └── assets/
│
├── docs/
│   ├── database/
│   └── project-management/
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore

⚙️ Installation and Setup

Follow these steps to run BiyoRaad on your local computer.

Prerequisites

* Python 3.12 or later.
* Visual Studio Code (recommended).
* Git.
* Internet connection for external map and frontend resources.

Step 1: Clone the Repository

git clone https://github.com/huda-saed/BiyoRaad-Smart-Water-Finder.git

Step 2: Open the Project Folder

cd BiyoRaad-Smart-Water-Finder

Step 3: Create a Virtual Environment

python -m venv venv

Step 4: Activate the Virtual Environment

For Windows:

venv\Scripts\activate

For macOS/Linux:

source venv/bin/activate

Step 5: Install Dependencies

pip install -r requirements.txt

Step 6: Apply Database Migrations

python manage.py migrate

Step 7: Load Optional Demo Data

python manage.py seed_demo

This command creates sample data for demonstration and testing.

Step 8: Run the Development Server

python manage.py runserver

Step 9: Open BiyoRaad

Visit:

http://127.0.0.1:8000/

To create a new administrator account, use:

python manage.py createsuperuser

🧪 Testing

To run the project’s automated tests:

python manage.py test

The project documentation reports 63 automated tests covering backend functionality, database operations, and billing.

🔗 API Endpoints

Endpoint	Description
/api/regions/	Region management
/api/districts/	District management
/api/towns/	Town management
/api/locations/	Location management
/api/water-sources/	Water source management
/api/reports/	Community reports
/api/meters/	Water meter management
/api/usages/	Water usage records
/api/bills/	Billing information
/api/payments/	Payment management
/api/dashboard/	Dashboard statistics

📍 Project Location and Scope

BiyoRaad initially focuses on Hargeisa and its surrounding districts in the Maroodi Jeex region of Somaliland.

The system supports location management, allowing administrators to manage registered towns and locations.

The initial scope is designed to address local water information and management needs.

👥 Our Team

BiyoRaad is developed by a team of five members. Each member contributes specific skills and responsibilities to the successful development of the project.

No.	Team Member	Role
1	Huda Saed Osman	Frontend Developer
2	Amina Sa’ad Daaud	UI/UX Designer
3	Asma Mohmed Artan	Project Manager
4	Safa Abdi Lahi Sheikh Hassan	Backend Developer
5	Xamda Abdi Ali	Database Developer & Tester

Team Collaboration

* Frontend Developer: Develops the user interface and integrates frontend functionality.
* UI/UX Designer: Designs the user experience, layouts, and visual components.
* Project Manager: Coordinates tasks, manages project documentation, and monitors progress.
* Backend Developer: Develops server-side functionality, authentication, permissions, and APIs.
* Database Developer & Tester: Works on database design, billing data, testing, and database documentation.

Together, our team works to build a practical technology solution for water management challenges in Somaliland.

🚀 Future Improvements

* Expand water source coverage to more regions of Somaliland.
* Improve water availability monitoring.
* Introduce more advanced map features.
* Improve reporting and analytics.
* Enhance mobile accessibility.
* Introduce additional water management capabilities.

💡 Project Vision

Our vision is to build a reliable digital platform that helps communities access water information, report water-related challenges, and improve water resource management.

We believe technology can play an important role in supporting communities and improving access to essential resources.

BiyoRaad – Find Water. Share Information. Support Communities.

⸻

📌 Project Information

Project Name: BiyoRaad – Smart Water Finder

Project Type: Web-Based Water Management System

Location: Hargeisa, Somaliland

Development Team: 5 Members

Repository: https://github.com/huda-saed/BiyoRaad-Smart-Water-Finder

Developed for: Telesom Academy Developers Competition

⸻

Building digital solutions for real-world challenges in Somaliland.
