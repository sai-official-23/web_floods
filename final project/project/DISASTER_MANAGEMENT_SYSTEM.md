# AI-Based Disaster Alert & Management System
## Complete Documentation & Setup Guide

---

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Technology Stack](#technology-stack)
3. [System Architecture](#system-architecture)
4. [Features](#features)
5. [Installation & Setup](#installation--setup)
6. [Project Structure](#project-structure)
7. [API Endpoints](#api-endpoints)
8. [Database Schema](#database-schema)
9. [Configuration](#configuration)
10. [Usage Guide](#usage-guide)
11. [Future Enhancements](#future-enhancements)
12. [Troubleshooting](#troubleshooting)

---

## 🎯 Project Overview

**DisasterAlert** is a comprehensive, real-time disaster management system designed for college campuses and institutional deployment. It leverages modern web technologies to provide instant disaster alerts, emergency response coordination, and lifesaving guidance.

### Key Objectives:
- Real-time disaster monitoring and early warning systems
- Campus-wide emergency coordination and response
- Accessible first aid and safety information
- AI-powered emergency guidance
- One-click SOS system with location sharing
- Interactive risk mapping and evacuation planning

### Target Users:
- Campus students and faculty
- Emergency management authorities
- Campus security and administration
- First responders

---

## 💻 Technology Stack

### Backend
- **Framework:** Python Flask 2.3.3
- **ORM:** SQLAlchemy 3.0.5
- **Database:** SQLite 3 (can upgrade to MySQL/PostgreSQL)
- **APIs:** OpenWeatherMap, USGS Earthquake Data

### Frontend
- **Markup:** HTML5
- **Styling:** CSS3 with custom animations
- **Interactivity:** Vanilla JavaScript (ES6+)
- **Mapping:** Leaflet.js v1.9.4
- **Maps Data:** OpenStreetMap

### Deployment
- Python 3.8+
- pip (Python package manager)
- Any web browser with modern JavaScript support

---

## 🏗️ System Architecture

### Data Flow Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   External Data Sources                     │
│  (OpenWeatherMap API, USGS Earthquake API)                 │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Flask Backend Server                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  /api/weather│  │/api/earthquakes│ │ /api/alerts │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  /api/sos    │  │ /api/chat    │  │/api/init-db │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              SQLite Database                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │DisasterAlert │  │  SafeZones   │  │EmergencyCtct │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                              │
│  ┌──────────────┐                                           │
│  │ SOSRequests  │                                           │
│  └──────────────┘                                           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              HTML/CSS/JavaScript Frontend                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Dashboard  │  │   Live Map   │  │   Chat UI    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
```

### Database Schema

**DisasterAlert Table**
```sql
- id (Primary Key)
- type (earthquake, flood, fire, cyclone)
- severity (critical, high, medium, low)
- location (Text)
- latitude (Float)
- longitude (Float)
- description (Text)
- timestamp (DateTime)
- status (active, resolved)
```

**SafeZone Table**
```sql
- id (Primary Key)
- name (Text)
- latitude (Float)
- longitude (Float)
- zone_type (shelter, assembly, medical)
- capacity (Integer)
- description (Text)
```

**EmergencyContact Table**
```sql
- id (Primary Key)
- name (Text)
- category (Police, Medical, Fire, Disaster, Campus)
- phone (String)
- email (String)
- location (Text)
```

**SOSRequest Table**
```sql
- id (Primary Key)
- user_name (Text)
- latitude (Float)
- longitude (Float)
- description (Text)
- timestamp (DateTime)
- status (pending, acknowledged, resolved)
- phone (String)
```

---

## ✨ Features

### 1. **Real-Time Disaster Monitoring**
- Live weather data integration (temperature, humidity, rainfall, wind speed)
- Seismic activity monitoring (earthquake magnitude, depth, location)
- Automatic alert generation based on thresholds:
  - Rainfall > 100mm/hour → Flood Alert
  - Earthquake Magnitude ≥ 5.0 → Critical Alert

### 2. **Interactive Campus Disaster Risk Map**
- Leaflet.js-based interactive mapping
- **Marker Types:**
  - Active disaster alerts (red/orange markers)
  - Safe zones/shelters (green markers)
  - Campus center point (blue marker)
  - User location (blue circle)
- **Zone Visualization:**
  - Color-coded risk zones (danger, alert, safe)
  - Evacuation route planning
  - Distance calculation to nearest safe zone
- **User Interactions:**
  - Zoom, pan, and rotate
  - Toggle layer visibility
  - Popup information on marker click
  - Fullscreen mode
  - Real-time refresh

### 3. **AI Emergency Assistant**
- Rule-based knowledge system (not ML-heavy)
- Instant response to queries about:
  - Earthquake safety protocols
  - Flood management
  - Fire evacuation procedures
  - Cyclone preparedness
  - First aid techniques
  - Emergency preparedness
- Natural language understanding for common queries
- Formatted response with step-by-step guidance

### 4. **Comprehensive First Aid Guides**
**Disaster-Specific Guides:**
- **Earthquake:** DROP-COVER-HOLD protocol, aftershock safety
- **Flood:** Evacuation procedures, contamination risks, water safety
- **Fire:** Fire triangle awareness, evacuation paths, burn first aid
- **Cyclone:** Sheltering procedures, wind safety, recovery steps

**First Aid Topics:**
- Severe bleeding and tourniquet application
- Fracture and sprain management (R.I.C.E protocol)
- Burn treatment procedures
- Choking (Heimlich maneuver)
- CPR (informational - hands-on training recommended)

**Emergency Kit Essentials:**
- Bandages and dressings
- Medications and antiseptics
- Medical tools and supplies
- Documentation and emergency contacts

### 5. **Real-Time Alerts & Notifications**
- **Alert Severity Levels:**
  - Critical (red) - Immediate danger
  - High (orange) - Warning issued
  - Medium (yellow) - Advisory
  - Low (blue) - Information
- **Alert Delivery:**
  - Dashboard notifications
  - Banner alerts on home page
  - Browser push notifications
  - Color-coded severity indicators
- **Alert Details:**
  - Alert type and location
  - Timestamp and description
  - Coordinates for mapping
  - Status tracking (active/resolved)

### 6. **SOS & Emergency Contacts**
- **SOS System:**
  - One-click emergency alert button
  - Automatic GPS location sharing
  - User information submission (name, phone, description)
  - Real-time dispatch to authorities
  - SOS request tracking

- **Emergency Contacts:**
  - National hotlines (Police 100, Ambulance 102, Fire 101)
  - Campus-specific emergency contacts
  - Quick-call functionality
  - Contact information management

### 7. **Campus-Wide Integration**
- Predefined safe zones with capacity information
- Emergency assembly points
- Campus-specific contact database
- Customizable deployment for different campuses

---

## 📦 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (for version control)
- Modern web browser

### Step 1: Clone or Download Project

```bash
# Navigate to project directory
cd /path/to/disaster-management-system
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt
```

### Step 4: Configuration

Create a `.env` file in the project root:

```env
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here-change-in-production
OPENWEATHER_API_KEY=c0e03e7a25a2bbf6c6e9c9b37a2c5b8d
CAMPUS_LAT=28.7041
CAMPUS_LON=77.1025
CAMPUS_NAME=Your Campus Name
```

### Step 5: Initialize Database

```bash
python app.py
```

The app will automatically create the database on first run.

### Step 6: Run the Application

```bash
python app.py
```

Output:
```
 * Running on http://127.0.0.1:5000 (Press CTRL+C to quit)
```

### Step 7: Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

---

## 📁 Project Structure

```
disaster-management-system/
│
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── .env                           # Environment variables
├── database.db                    # SQLite database (auto-created)
│
├── templates/                     # HTML Templates
│   ├── base.html                 # Navigation & layout
│   ├── index.html                # Home page
│   ├── dashboard.html            # Alerts dashboard
│   ├── map.html                  # Interactive map
│   ├── first-aid.html            # First aid guides
│   ├── chat.html                 # AI assistant chat
│   ├── emergency-contacts.html    # Emergency services
│   ├── about.html                # About page
│   ├── 404.html                  # Not found page
│   └── 500.html                  # Error page
│
├── static/                       # Static assets
│   ├── css/
│   │   ├── style.css            # Main stylesheet
│   │   └── animations.css       # Animation definitions
│   │
│   └── js/
│       ├── main.js              # Global functionality
│       ├── map.js               # Map management
│       ├── chat.js              # Chat handling
│       └── alerts.js            # Alert management
│
└── README files
    └── DISASTER_MANAGEMENT_SYSTEM.md  # This file
```

---

## 🔌 API Endpoints

### Weather API
**GET** `/api/weather`
```json
Response:
{
    "temperature": 28.5,
    "humidity": 65,
    "rainfall": 5.2,
    "wind_speed": 8.5,
    "description": "partly cloudy",
    "pressure": 1012
}
```

### Earthquake API
**GET** `/api/earthquakes`
```json
Response:
[
    {
        "magnitude": 5.2,
        "depth": 10.5,
        "latitude": 28.7,
        "longitude": 77.1,
        "location": "Delhi Region",
        "time": 1699000000000,
        "url": "https://earthquake.usgs.gov/..."
    }
]
```

### Get Alerts
**GET** `/api/alerts`
```json
Response:
[
    {
        "id": 1,
        "type": "earthquake",
        "severity": "high",
        "location": "Campus Library",
        "latitude": 28.7045,
        "longitude": 77.1025,
        "description": "Earthquake detected...",
        "timestamp": "2024-01-15 10:30:00"
    }
]
```

### Send SOS
**POST** `/api/sos`
```json
Request:
{
    "name": "John Doe",
    "phone": "9876543210",
    "description": "Earthquake, person injured",
    "latitude": 28.7041,
    "longitude": 77.1025
}

Response:
{
    "success": true,
    "message": "SOS request sent...",
    "sos_id": 1
}
```

### AI Chat
**POST** `/api/chat`
```json
Request:
{
    "message": "What to do during an earthquake?"
}

Response:
{
    "response": "EARTHQUAKE SAFETY GUIDE:\nBEFORE:\n- Keep an emergency kit ready...\n"
}
```

---

## 🗄️ Database Schema Details

### DisasterAlert Table
```sql
CREATE TABLE disaster_alert (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type VARCHAR(50) NOT NULL,
    severity VARCHAR(20) NOT NULL,
    location VARCHAR(200),
    latitude FLOAT,
    longitude FLOAT,
    description TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'active'
);
```

**Severity Values:** critical, high, medium, low
**Type Values:** earthquake, flood, fire, cyclone, landslide, storm
**Status Values:** active, resolved

### SafeZone Table
```sql
CREATE TABLE safe_zone (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(200) NOT NULL,
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL,
    zone_type VARCHAR(50),
    capacity INTEGER,
    description TEXT
);
```

**Zone Types:** shelter, assembly, medical, office, storage

---

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| FLASK_APP | Flask application file | app.py |
| FLASK_ENV | Environment (development/production) | development |
| SECRET_KEY | Secret key for sessions | change-in-production |
| OPENWEATHER_API_KEY | API key for weather data | provided |
| CAMPUS_LAT | Campus center latitude | 28.7041 |
| CAMPUS_LON | Campus center longitude | 77.1025 |

### Disaster Thresholds

Default alert thresholds in `app.py`:

```python
# Flood Alert
if rainfall > 100mm:  # Heavy rainfall
    create_alert('flood', 'high')

# Earthquake Alert
if magnitude >= 5.0:  # Significant earthquake
    create_alert('earthquake', 'critical')
```

You can modify these in the `check_disaster_threshold()` function.

---

## 📖 Usage Guide

### For Students/Users

1. **Check Dashboard**
   - Go to Dashboard to view all active alerts
   - Alerts are color-coded by severity
   - Click alert details to see location on map

2. **View Interactive Map**
   - See safe zones marked in green
   - Active alerts marked in red/orange
   - Toggle layers to show/hide different information
   - Click markers for detailed information

3. **Get First Aid Help**
   - Navigate to First Aid section
   - Select disaster type or first aid topic
   - Follow step-by-step instructions
   - Print or bookmark guides for offline access

4. **Ask AI Assistant**
   - Type any question about disaster safety
   - Get instant, detailed responses
   - Use quick question buttons for common topics

5. **Send SOS**
   - Click SOS button in emergency
   - Enter your details
   - Allow location sharing (recommended)
   - Emergency responders will be notified

6. **Access Emergency Contacts**
   - Find all emergency contact numbers
   - Call directly from your device
   - Quick reference poster for printing

### For Administrators

1. **Database Initialization**
   - First run: `POST /api/init-db` to populate database
   - Adds default safe zones and emergency contacts

2. **Monitor Alerts**
   - Check dashboard for active alerts
   - View alert details and locations
   - Manually resolve alerts when necessary

3. **Customize Information**
   - Add/edit safe zones in database
   - Update emergency contact list
   - Modify alert thresholds in `app.py`

4. **Backup Data**
   - Regular database backups recommended
   - Export SOS requests for analysis
   - Archive alert history

---

## 🚀 Future Enhancements

### Short-Term (1-3 months)
1. **Mobile App**
   - React Native/Flutter cross-platform app
   - Offline-first architecture
   - Push notifications

2. **Enhanced Analytics**
   - Dashboard for administrators
   - Alert history and trends
   - Response time metrics

3. **Multi-Language Support**
   - Hindi, Telugu, Tamil support
   - Geolocation-based language selection

### Medium-Term (3-6 months)
1. **Machine Learning Integration**
   - Predictive alert system
   - Anomaly detection in sensor data
   - Pattern recognition from historical data

2. **IoT Integration**
   - Temperature and humidity sensors
   - Structural health monitoring
   - Water level sensors for flood detection

3. **Video Streaming**
   - Live CCTV feeds during emergencies
   - Real-time situational awareness
   - Archive for post-incident analysis

### Long-Term (6-12 months)
1. **Advanced Features**
   - Drone integration for aerial surveillance
   - Automated resource allocation
   - Predictive evacuation routes

2. **Integration with Official Systems**
   - Connection to government disaster management
   - Real-time data sharing with authorities
   - Federated multi-campus network

3. **AI Enhancement**
   - Natural language processing improvements
   - Voice-based commands and reporting
   - Computer vision for hazard detection

---

## 🐛 Troubleshooting

### Common Issues

**1. Port 5000 Already in Use**
```bash
# Use different port
python -m flask run --port 5001

# Or kill process using port 5000 (Linux/Mac)
lsof -ti:5000 | xargs kill -9
```

**2. API Keys Not Working**
- Verify API key in `.env` file
- Check internet connection
- APIs may have rate limits - wait a few minutes

**3. Database Not Found**
```bash
# Reinitialize database
rm database.db
python app.py

# Then go to http://localhost:5000/api/init-db
```

**4. Map Not Loading**
- Check browser console for JavaScript errors
- Verify Leaflet CDN is accessible
- Check OpenStreetMap tile server connectivity

**5. Geolocation Not Working**
- Only works on HTTPS or localhost
- User must grant location permission
- Check browser geolocation settings

**6. Chat Not Responding**
- Verify backend is running
- Check Flask is processing requests
- Look for errors in Flask console

### Debug Mode

```python
# In app.py, change to:
app.run(debug=True, host='0.0.0.0', port=5000)

# Provides detailed error messages and auto-reload
```

### Logs

Flask logs are printed to console:
```
[2024-01-15 10:30:45] GET /api/weather - 200
[2024-01-15 10:30:50] POST /api/sos - 201
```

Check for errors with prefix `ERROR:`.

---

## 📊 Performance Considerations

### Optimization Tips

1. **Database Indexing**
```python
# Add indexes for frequently queried fields
db.Index('idx_alert_type', DisasterAlert.type)
db.Index('idx_alert_timestamp', DisasterAlert.timestamp)
```

2. **Caching**
```python
# Cache static weather data for 5 minutes
@app.route('/api/weather')
@cache.cached(timeout=300)
def get_weather():
    ...
```

3. **API Rate Limiting**
```python
# Limit API calls to prevent overload
from flask_limiter import Limiter
limiter = Limiter(app)

@limiter.limit("30 per minute")
def get_alerts():
    ...
```

---

## 📄 Licensing & Citation

This project is developed for educational purposes and disaster management demonstration.

**For Academic Use:**
- Feel free to use and modify for educational projects
- Credit the original development
- Share improvements with community

**Patent Considerations:**
- Unique AI-based early warning system
- Integrated first aid knowledge base
- Campus-specific risk mapping algorithm
- One-click SOS with location sharing

---

## 👥 Faculty Presentation Points

### Key Innovation Aspects
1. **Real-Time Integration:** Multiple API sources for instant data
2. **AI-Powered Guidance:** Rule-based system for accessible assistance
3. **Campus-Specific:** Designed for institutional deployment
4. **User-Centric:** Simple interface for emergency situations
5. **Multi-Modal Alerts:** Browser, push, and banner notifications

### Research Paper Topics
- Disaster preparedness in educational institutions
- Emergency response system effectiveness
- AI-based early warning systems
- Geospatial analysis of risk zones
- User behavior in emergency situations

### Demo Workflow
1. Show real-time weather/earthquake data integration
2. Demonstrate SOS trigger and location sharing
3. Show AI assistant with disaster queries
4. Navigate interactive map with risk zones
5. Display first aid guides accessibility

---

## 📞 Support & Contributions

For issues, suggestions, or contributions:
1. Document the issue clearly
2. Provide reproduction steps
3. Include system information
4. Suggest potential solutions

---

## 🎓 Conclusion

DisasterAlert demonstrates a practical application of modern web technologies for social impact. It combines real-time data processing, interactive mapping, AI-powered guidance, and emergency response coordination in a single, accessible platform.

The system is ready for:
- College campus deployment
- Demo and viva presentations
- Patent filing and commercialization
- Further research and enhancement

---

**Version:** 1.0
**Last Updated:** January 2024
**Status:** Production Ready
