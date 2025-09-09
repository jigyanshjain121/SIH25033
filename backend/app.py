"""
Flask API for PM Internship Matching System
Provides RESTful endpoints for the matching engine
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys
import json
from datetime import datetime

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from matching_engine import InternshipMatchingEngine
from data_generator import DataGenerator

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)  # Enable CORS for all routes

# Initialize the matching engine
engine = InternshipMatchingEngine()
generator = DataGenerator()

# In-memory storage (replace with database in production)
candidates_db = []
internships_db = []
matches_db = []

# Initialize with sample data
def initialize_data():
    global candidates_db, internships_db
    candidates_db = generator.generate_candidates(200)
    internships_db = generator.generate_internships(75)
    print(f"Initialized with {len(candidates_db)} candidates and {len(internships_db)} internships")

@app.route('/')
def index():
    """Serve the frontend application"""
    return send_from_directory('../frontend', 'index.html')

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'service': 'PM Internship Matching API'
    })

@app.route('/api/candidates', methods=['GET'])
def get_candidates():
    """Get all candidates with optional filtering"""
    try:
        # Get query parameters for filtering
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 20))
        search = request.args.get('search', '').lower()
        category = request.args.get('category', '')
        
        # Filter candidates
        filtered_candidates = candidates_db
        
        if search:
            filtered_candidates = [
                c for c in filtered_candidates
                if search in c['name'].lower() or 
                   search in c['university'].lower() or
                   any(search in skill.lower() for skill in c['skills'])
            ]
        
        if category:
            filtered_candidates = [
                c for c in filtered_candidates
                if c['social_category'] == category
            ]
        
        # Paginate
        start = (page - 1) * per_page
        end = start + per_page
        paginated = filtered_candidates[start:end]
        
        return jsonify({
            'success': True,
            'data': paginated,
            'total': len(filtered_candidates),
            'page': page,
            'per_page': per_page
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/candidates', methods=['POST'])
def add_candidate():
    """Add a new candidate"""
    try:
        candidate = request.json
        candidate['id'] = f"CAN{len(candidates_db) + 1:04d}"
        candidates_db.append(candidate)
        
        return jsonify({
            'success': True,
            'data': candidate,
            'message': 'Candidate added successfully'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/candidates/<candidate_id>', methods=['GET'])
def get_candidate(candidate_id):
    """Get a specific candidate by ID"""
    try:
        candidate = next((c for c in candidates_db if c['id'] == candidate_id), None)
        
        if not candidate:
            return jsonify({'success': False, 'error': 'Candidate not found'}), 404
        
        return jsonify({
            'success': True,
            'data': candidate
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/internships', methods=['GET'])
def get_internships():
    """Get all internships with optional filtering"""
    try:
        # Get query parameters
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 20))
        sector = request.args.get('sector', '')
        location = request.args.get('location', '')
        search = request.args.get('search', '').lower()
        
        # Filter internships
        filtered_internships = internships_db
        
        if sector:
            filtered_internships = [
                i for i in filtered_internships
                if i['sector'] == sector
            ]
        
        if location:
            filtered_internships = [
                i for i in filtered_internships
                if i['location'] == location
            ]
        
        if search:
            filtered_internships = [
                i for i in filtered_internships
                if search in i['title'].lower() or 
                   search in i['company'].lower() or
                   any(search in skill.lower() for skill in i['required_skills'])
            ]
        
        # Paginate
        start = (page - 1) * per_page
        end = start + per_page
        paginated = filtered_internships[start:end]
        
        return jsonify({
            'success': True,
            'data': paginated,
            'total': len(filtered_internships),
            'page': page,
            'per_page': per_page
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/internships', methods=['POST'])
def add_internship():
    """Add a new internship"""
    try:
        internship = request.json
        internship['id'] = f"INT{len(internships_db) + 1:04d}"
        internships_db.append(internship)
        
        return jsonify({
            'success': True,
            'data': internship,
            'message': 'Internship added successfully'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/match', methods=['POST'])
def perform_matching():
    """Perform AI-based matching"""
    try:
        # Get matching parameters
        params = request.json or {}
        min_score = params.get('min_score', 50)
        priority_factor = params.get('priority_factor', 'balanced')
        matching_mode = params.get('matching_mode', 'auto')
        capacity_constraints = params.get('capacity_constraints', True)
        
        # Perform matching
        matches = engine.match_candidates_to_internships(
            candidates_db,
            internships_db,
            capacity_constraints=capacity_constraints
        )
        
        # Filter by minimum score
        filtered_matches = [m for m in matches if m['score'] >= min_score]
        
        # Store matches
        global matches_db
        matches_db = filtered_matches
        
        # Generate diversity report
        diversity_report = engine.generate_diversity_report(filtered_matches, candidates_db)
        
        return jsonify({
            'success': True,
            'data': {
                'matches': filtered_matches[:50],  # Return top 50 matches
                'total_matches': len(filtered_matches),
                'diversity_report': diversity_report,
                'timestamp': datetime.now().isoformat()
            },
            'message': f'Successfully matched {len(filtered_matches)} candidates'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/match/candidate/<candidate_id>', methods=['GET'])
def get_candidate_matches(candidate_id):
    """Get internship recommendations for a specific candidate"""
    try:
        candidate = next((c for c in candidates_db if c['id'] == candidate_id), None)
        
        if not candidate:
            return jsonify({'success': False, 'error': 'Candidate not found'}), 404
        
        # Get recommendations
        recommendations = engine.get_recommendations(candidate, internships_db, top_n=10)
        
        return jsonify({
            'success': True,
            'data': {
                'candidate': candidate,
                'recommendations': recommendations
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Get system statistics"""
    try:
        # Calculate various statistics
        total_candidates = len(candidates_db)
        total_internships = len(internships_db)
        total_matches = len(matches_db)
        
        # Calculate diversity metrics
        rural_count = sum(1 for c in candidates_db if c.get('from_rural_area', False))
        female_count = sum(1 for c in candidates_db if c.get('gender', '') == 'Female')
        
        # Calculate average match score
        avg_score = 0
        if matches_db:
            avg_score = sum(m['score'] for m in matches_db) / len(matches_db)
        
        # Sector distribution
        sector_distribution = {}
        for internship in internships_db:
            sector = internship.get('sector', 'Unknown')
            sector_distribution[sector] = sector_distribution.get(sector, 0) + 1
        
        # Skills demand
        skills_demand = {}
        for internship in internships_db:
            for skill in internship.get('required_skills', []):
                skills_demand[skill] = skills_demand.get(skill, 0) + 1
        
        # Skills supply
        skills_supply = {}
        for candidate in candidates_db:
            for skill in candidate.get('skills', []):
                skills_supply[skill] = skills_supply.get(skill, 0) + 1
        
        return jsonify({
            'success': True,
            'data': {
                'total_candidates': total_candidates,
                'total_internships': total_internships,
                'total_matches': total_matches,
                'average_match_score': round(avg_score, 2),
                'diversity': {
                    'rural_percentage': round((rural_count / total_candidates * 100) if total_candidates > 0 else 0, 2),
                    'female_percentage': round((female_count / total_candidates * 100) if total_candidates > 0 else 0, 2)
                },
                'sector_distribution': sector_distribution,
                'top_skills_demand': dict(sorted(skills_demand.items(), key=lambda x: x[1], reverse=True)[:10]),
                'top_skills_supply': dict(sorted(skills_supply.items(), key=lambda x: x[1], reverse=True)[:10])
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/reports/diversity', methods=['GET'])
def get_diversity_report():
    """Get detailed diversity report"""
    try:
        if not matches_db:
            return jsonify({
                'success': True,
                'data': {
                    'message': 'No matches available. Please run matching first.'
                }
            })
        
        report = engine.generate_diversity_report(matches_db, candidates_db)
        
        return jsonify({
            'success': True,
            'data': report
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/export', methods=['GET'])
def export_data():
    """Export system data"""
    try:
        export_format = request.args.get('format', 'json')
        
        data = {
            'export_timestamp': datetime.now().isoformat(),
            'statistics': {
                'total_candidates': len(candidates_db),
                'total_internships': len(internships_db),
                'total_matches': len(matches_db)
            },
            'candidates': candidates_db[:10],  # Export sample for demo
            'internships': internships_db[:10],  # Export sample for demo
            'matches': matches_db[:10]  # Export sample for demo
        }
        
        if export_format == 'json':
            return jsonify(data)
        else:
            return jsonify({'success': False, 'error': 'Unsupported format'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/reset', methods=['POST'])
def reset_data():
    """Reset all data to initial state"""
    try:
        initialize_data()
        global matches_db
        matches_db = []
        
        return jsonify({
            'success': True,
            'message': 'Data reset successfully',
            'data': {
                'candidates': len(candidates_db),
                'internships': len(internships_db)
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'success': False, 'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'success': False, 'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Initialize data on startup
    initialize_data()
    
    # Run the Flask app
    print("Starting PM Internship Matching API...")
    print("Access the application at: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
