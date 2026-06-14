PriceBot Dynamic Pricing Cloud

Project Overview

PriceBot Dynamic Pricing Cloud is a cloud-based retail pricing management platform developed using Flask, MySQL, Docker, and AWS EC2.

The application enables administrators to dynamically update product prices through an interactive web dashboard while maintaining product information in a MySQL database.

⸻

Features

* Dynamic Product Price Management
* Product Inventory Dashboard
* Real-Time Price Updates
* MySQL Database Integration
* Docker Containerization
* Docker Compose Deployment
* Automated Database Backup using Cron Jobs
* AWS EC2 Cloud Deployment
* Modern Responsive User Interface

⸻

Technology Stack

Backend

* Python
* Flask

Database

* MySQL

Cloud Platform

* AWS EC2

DevOps Tools

* Docker
* Docker Compose
* Linux Systemd
* Cron Jobs

⸻

Project Structure

pricebot-app/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── backup.sh
├── pricebot_backup.sql
├── README.md
└── venv/

⸻

Installation Steps

Clone Repository

git clone <repository-url>
cd pricebot-app

Create Virtual Environment

python3 -m venv venv
source venv/bin/activate

Install Dependencies

pip install -r requirements.txt

Run Application

python app.py

Application runs on:

http://<EC2-PUBLIC-IP>:5000

⸻

Docker Deployment

Build Docker Image

docker-compose build

Start Containers

docker-compose up -d

Check Running Containers

docker ps

View Logs

docker-compose logs

Dockerized application runs on:

http://<EC2-PUBLIC-IP>:5001

⸻

Database Configuration

Database Name:

pricebot

Database User:

pricebot

⸻

Backup Automation

Database backups are generated using:

backup.sh

Cron Job:

0 2 * * * /home/ubuntu/pricebot-app/backup.sh >> /home/ubuntu/pricebot-app/backup.log 2>&1

⸻

AWS Services Used

* Amazon EC2
* Security Groups
* Ubuntu Linux

⸻

Project Outcomes

* Successfully deployed a Flask application on AWS EC2.
* Integrated MySQL database connectivity.
* Implemented dynamic pricing functionality.
* Containerized application using Docker.
* Automated database backup process using Cron Jobs.
* Created a cloud-hosted pricing management dashboard.

⸻

Author

Pratima Vanakhade
