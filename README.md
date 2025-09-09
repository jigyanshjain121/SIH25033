# PM Internship Matching System

An AI-powered internship matching platform designed for the PM Internship Scheme, enabling intelligent matching of candidates with internship opportunities based on multiple criteria including skills, qualifications, location preferences, and affirmative action considerations.

## 🎯 Features

### Core Functionality
- **AI-Based Matching Engine**: Sophisticated algorithm that considers multiple factors for optimal candidate-internship matching
- **Multi-Criteria Evaluation**: Skills alignment, location preferences, academic qualifications, sector interests
- **Affirmative Action Support**: Special consideration for candidates from rural/aspirational districts and various social categories
- **Capacity Management**: Respects internship capacity constraints and past participation limits

### Web Interface
- **Interactive Dashboard**: Real-time statistics and visualizations
- **Candidate Management**: View, search, and filter candidate profiles
- **Internship Listings**: Browse and manage internship opportunities
- **AI Matching Console**: Configure and execute matching with customizable parameters
- **Comprehensive Reports**: Diversity metrics, skills gap analysis, and performance statistics

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Edge, Safari)

### Installation

1. **Navigate to the project directory**:
```bash
cd PM-Internship-Matching
```

2. **Install Python dependencies**:
```bash
pip install -r requirements.txt
```

3. **Run the application**:
```bash
cd backend
python app.py
```

4. **Access the application**:
Open your browser and navigate to `http://localhost:5000`

## 🏗️ Project Structure

```
PM-Internship-Matching/
│
├── backend/                    # Backend API and matching engine
│   ├── app.py                 # Flask API server
│   ├── matching_engine.py     # Core AI matching algorithm
│   └── data_generator.py      # Sample data generation utilities
│
├── frontend/                   # Web interface
│   ├── index.html             # Main HTML file
│   ├── styles.css             # CSS styling
│   └── app.js                 # Frontend JavaScript logic
│
├── data/                      # Data storage (generated at runtime)
│   ├── candidates.json        # Candidate profiles
│   └── internships.json       # Internship listings
│
├── requirements.txt           # Python dependencies
└── README.md                 # Project documentation
```

## 💡 How It Works

### Matching Algorithm

The AI matching engine uses a sophisticated scoring system that evaluates:

1. **Skills Matching** (25% weight)
   - Compares candidate skills with internship requirements
   - Uses cosine similarity for vector comparison

2. **Location Preferences** (15% weight)
   - Matches candidate location preferences with internship locations
   - Considers location flexibility

3. **Sector Interests** (20% weight)
   - Aligns candidate interests with internship sectors
   - Supports multiple sector preferences

4. **Academic Qualifications** (15% weight)
   - Evaluates GPA and educational background
   - Checks minimum qualification requirements

5. **Affirmative Action** (15% weight)
   - Prioritizes candidates from rural/aspirational districts
   - Considers social category representation
   - Supports first-generation learners

6. **Experience Level** (10% weight)
   - Evaluates past internship experience
   - Ensures fair distribution of opportunities

### Matching Process

1. **Data Input**: System loads candidate and internship data
2. **Feature Extraction**: Converts profiles to numerical vectors
3. **Score Calculation**: Computes match scores using weighted criteria
4. **Optimization**: Applies capacity constraints and diversity targets
5. **Result Generation**: Produces ranked matches with explanations

## 📊 Features Demonstration

### Dashboard
- View system statistics in real-time
- Monitor matching performance
- Track diversity metrics
- Visualize data through interactive charts

### Candidate Management
- Browse candidate profiles
- Filter by skills, location, category
- View detailed candidate information
- Individual matching recommendations

### Internship Opportunities
- List all available internships
- Filter by sector, location, requirements
- View internship details and requirements
- Track capacity and applications

### AI Matching
- Configure matching parameters
- Set minimum match scores
- Choose priority factors (skills, diversity, location)
- Execute batch matching
- View detailed match results with scores

### Reports & Analytics
- Diversity distribution analysis
- Skills gap identification
- Sector-wise placement statistics
- Location-based analysis
- Export data for external analysis

## 🔧 Configuration

### Matching Parameters

You can adjust the matching weights in `backend/matching_engine.py`:

```python
self.weights = {
    'skills': 0.25,
    'location': 0.15,
    'sector': 0.20,
    'qualifications': 0.15,
    'affirmative_action': 0.15,
    'experience': 0.10
}
```

### API Endpoints

The system provides RESTful API endpoints:

- `GET /api/candidates` - Retrieve candidates
- `GET /api/internships` - Retrieve internships
- `POST /api/match` - Perform matching
- `GET /api/statistics` - Get system statistics
- `GET /api/reports/diversity` - Generate diversity report

## 🎨 User Interface

The frontend provides an intuitive interface with:
- **Responsive Design**: Works on desktop and mobile devices
- **Interactive Charts**: Powered by Chart.js
- **Real-time Updates**: Dynamic content loading
- **Modern UI**: Clean, professional design with smooth animations

## 📈 Performance

- Handles 1000+ candidates efficiently
- Processes matches in under 5 seconds
- Scalable architecture for growth
- Optimized matching algorithm

## 🔐 Future Enhancements

- Database integration (PostgreSQL/MongoDB)
- User authentication and role management
- Email notifications for matches
- Advanced ML models for better predictions
- Resume parsing and skill extraction
- Interview scheduling integration
- Mobile application development

## 🤝 Contributing

This is a prototype system designed for demonstration purposes. For production deployment, consider:
- Adding proper authentication
- Implementing a production database
- Setting up proper logging
- Adding input validation
- Implementing rate limiting
- Setting up monitoring and alerts

## 📝 License

This project is created for the PM Internship Scheme as a demonstration prototype.

## 👥 Contact

For questions or support regarding this matching system, please contact the development team.

---

**Note**: This is a functional prototype demonstrating the AI-based matching capabilities. The system uses sample data for demonstration purposes. In a production environment, it would connect to actual candidate and internship databases.
