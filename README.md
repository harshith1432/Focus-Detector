# Focus Detector 🎯

[![CI](https://github.com/harshith1432/Focus-Detector/actions/workflows/ci.yml/badge.svg)](https://github.com/harshith1432/Focus-Detector/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Python](https://img.shields.io/badge/python-3.12-blue.svg)

Focus Detector is a premium productivity tracking software designed to help you understand where your time goes. It automatically tracks your active window every second and categorizes it into Productive, Distracting, or Neutral activity.

## ✨ Features

- **Real-time Tracking**: Observes active windows with 1-second precision.
- **Smart Categorization**: Automatically identifies productive tools (VS Code, Chrome, Terminal) and distractions (Social Media).
- **Interactive Dashboard**: Sleek dark-mode interface with live updates and doughnut charts.
- **Local Time Support**: All logs and analytics are recorded and displayed in your local timezone.
- **Focus Mode**: Built-in Pomodoro timer to maintain deep work sessions.
- **Activity Logs**: Detailed history of your daily app usage.
- **Custom Rules**: Define your own categories for specific applications.

## 🛠️ Tech Stack

- **Backend**: Python, Flask, SQLAlchemy
- **Database**: PostgreSQL (Neon.tech)
- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (Vanilla)
- **Tracking Engines**: `psutil`, `pygetwindow`, `pynput`

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- PostgreSQL Database

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/harshith1432/Focus-Detector.git
   cd Focus-Detector
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**:
   Create a `.env` file in the root directory:
   ```env
   DATABASE_URL=your_postgresql_url
   SECRET_KEY=your_secret_key
   ```

4. **Initialize the database**:
   ```bash
   python init_db.py
   ```

5. **Run the application**:
   ```bash
   python app.py
   ```

## 📸 Dashboard Preview

The dashboard provides a real-time overview of your Focus Score and time breakdown across different categories.

---

Developed by Harshith D as part of the 100 Days Program.
