# Web-Threat-Intelligence
A Python Flask-based Threat Intelligence Dashboard integrated with VirusTotal API.
# Web Threat Intelligence Dashboard

A web-based cybersecurity project built with Python and Flask to analyze suspicious IP addresses, domains, and URLs using VirusTotal threat intelligence.

## About the Project

This project started as a way to explore how threat intelligence works in real-world cybersecurity environments.

The application allows users to submit an IP address, domain, or URL and retrieve its available security analysis from VirusTotal. It also stores submitted indicators in a local SQLite database for future reference.

The main objective is to understand how external threat intelligence services can be integrated into a simple security analysis tool.

**Note:** Despite the project name, this version uses VirusTotal's public threat intelligence API. It does not directly access or monitor dark web services.

## Features

- Identify IP addresses, domains, and URLs.
- Retrieve available reputation data through VirusTotal.
- Display malicious, suspicious, harmless, and undetected results.
- Store submitted indicators in an SQLite database.
- View analysis results through a Flask web dashboard.

## Technologies

- Python
- Flask
- HTML and CSS
- SQLite
- VirusTotal API

## Project Structure

```text
DarkWeb_Threat_Intelligence/
│
├── app.py
├── database.py
├── threat_analyzer.py
├── virustotal.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Getting Started

### Requirements

- Python 3.11 or later
- Internet connection
- VirusTotal API key

### Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Move into the project directory:

```bash
cd DarkWeb_Threat_Intelligence
```

Install the required packages:

```bash
pip install -r requirements.txt
```

### API Configuration

Create a `.env` file in the project directory and add your VirusTotal API key:

```env
VIRUSTOTAL_API_KEY=your_api_key
```

Keep this file private. Do not upload your API key to GitHub.

### Run the Application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## Testing

I tested the application using a sample IP address (`8.8.8.8`) and successfully retrieved its available VirusTotal analysis statistics.

The results are displayed as detection counts from VirusTotal. They should not be treated as a guarantee that an indicator is safe.

## Current Development

The basic dashboard and VirusTotal integration are working.

Planned improvements include:

- Risk score calculation
- Improved threat history
- PDF report generation
- Better visualization of analysis results

## What I Learned

While developing this project, I gained practical experience with Flask, API integration, JSON response handling, environment variables, and SQLite database operations.

This project is part of my ongoing learning in cybersecurity and threat intelligence.

## Author

**Srilekha Sunil**

B.Sc. Cyber Security

[GitHub Profile](https://github.com/srilekhasunil65-byte)
