"""
AI-based Internship Matching Engine for PM Internship Scheme
This module implements the core matching algorithm using ML techniques
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics.pairwise import cosine_similarity
from typing import Dict, List, Tuple
import json
from datetime import datetime

class InternshipMatchingEngine:
    """
    AI-powered matching engine that considers multiple factors:
    - Skills alignment
    - Location preferences
    - Sector interests
    - Academic qualifications
    - Affirmative action (rural/aspirational districts, social categories)
    - Past participation
    - Industry capacity
    """
    
    def __init__(self):
        self.skill_encoder = LabelEncoder()
        self.location_encoder = LabelEncoder()
        self.sector_encoder = LabelEncoder()
        self.scaler = StandardScaler()
        self.weights = {
            'skills': 0.25,
            'location': 0.15,
            'sector': 0.20,
            'qualifications': 0.15,
            'affirmative_action': 0.15,
            'experience': 0.10
        }
        
    def preprocess_candidate(self, candidate: Dict) -> np.ndarray:
        """
        Convert candidate profile to numerical feature vector
        """
        features = []
        
        # Skills matching score (using one-hot encoding)
        skills_vector = self._encode_skills(candidate.get('skills', []))
        features.extend(skills_vector)
        
        # Academic score (normalized 0-1)
        gpa = candidate.get('gpa', 0) / 10.0
        features.append(gpa)
        
        # Experience level (0-1 scale)
        experience = min(candidate.get('internships_completed', 0) / 3.0, 1.0)
        features.append(experience)
        
        # Location flexibility (0-1)
        location_flex = len(candidate.get('preferred_locations', [])) / 10.0
        features.append(min(location_flex, 1.0))
        
        # Affirmative action score
        aa_score = self._calculate_affirmative_action_score(candidate)
        features.append(aa_score)
        
        return np.array(features)
    
    def preprocess_internship(self, internship: Dict) -> np.ndarray:
        """
        Convert internship requirements to numerical feature vector
        """
        features = []
        
        # Required skills vector
        skills_vector = self._encode_skills(internship.get('required_skills', []))
        features.extend(skills_vector)
        
        # Minimum GPA requirement
        min_gpa = internship.get('min_gpa', 0) / 10.0
        features.append(min_gpa)
        
        # Experience requirement
        exp_req = min(internship.get('experience_required', 0) / 3.0, 1.0)
        features.append(exp_req)
        
        # Location constraint (1 if specific, 0 if flexible)
        location_specific = 1.0 if internship.get('location_specific', False) else 0.0
        features.append(location_specific)
        
        # Diversity target
        diversity_target = internship.get('diversity_target', 0.5)
        features.append(diversity_target)
        
        return np.array(features)
    
    def _encode_skills(self, skills: List[str]) -> List[float]:
        """
        Create a fixed-size skill vector representation
        """
        all_skills = [
            'Python', 'Java', 'JavaScript', 'C++', 'SQL', 'R',
            'Machine Learning', 'Data Analysis', 'Web Development',
            'Mobile Development', 'Cloud Computing', 'DevOps',
            'Project Management', 'Communication', 'Leadership',
            'Problem Solving', 'Teamwork', 'Research'
        ]
        
        skill_vector = [0.0] * len(all_skills)
        for skill in skills:
            if skill in all_skills:
                idx = all_skills.index(skill)
                skill_vector[idx] = 1.0
        
        return skill_vector
    
    def _calculate_affirmative_action_score(self, candidate: Dict) -> float:
        """
        Calculate affirmative action score based on various factors
        """
        score = 0.0
        
        # Rural/aspirational district bonus
        if candidate.get('from_rural_area', False):
            score += 0.3
        if candidate.get('from_aspirational_district', False):
            score += 0.3
            
        # Social category considerations
        category = candidate.get('social_category', 'General')
        category_scores = {
            'SC': 0.2,
            'ST': 0.2,
            'OBC': 0.15,
            'EWS': 0.15,
            'General': 0.0
        }
        score += category_scores.get(category, 0.0)
        
        # Gender diversity
        if candidate.get('gender', '').lower() == 'female':
            score += 0.1
        
        # First-generation learner
        if candidate.get('first_generation_learner', False):
            score += 0.1
            
        return min(score, 1.0)
    
    def calculate_match_score(self, candidate: Dict, internship: Dict) -> float:
        """
        Calculate overall match score between candidate and internship
        """
        # Get feature vectors
        candidate_features = self.preprocess_candidate(candidate)
        internship_features = self.preprocess_internship(internship)
        
        # Ensure vectors are same length
        min_len = min(len(candidate_features), len(internship_features))
        candidate_features = candidate_features[:min_len]
        internship_features = internship_features[:min_len]
        
        # Calculate base similarity
        similarity = cosine_similarity(
            candidate_features.reshape(1, -1),
            internship_features.reshape(1, -1)
        )[0][0]
        
        # Apply additional matching rules
        score_adjustments = 0.0
        
        # Location preference matching
        if self._check_location_match(candidate, internship):
            score_adjustments += 0.1
        
        # Sector interest matching
        if self._check_sector_match(candidate, internship):
            score_adjustments += 0.15
        
        # Check if candidate hasn't exceeded participation limit
        if candidate.get('internships_completed', 0) < 2:
            score_adjustments += 0.05
        
        # Final score (normalized to 0-100)
        final_score = (similarity + score_adjustments) * 50
        return min(max(final_score, 0), 100)
    
    def _check_location_match(self, candidate: Dict, internship: Dict) -> bool:
        """
        Check if candidate's location preferences match internship location
        """
        preferred_locations = candidate.get('preferred_locations', [])
        internship_location = internship.get('location', '')
        
        return internship_location in preferred_locations or len(preferred_locations) == 0
    
    def _check_sector_match(self, candidate: Dict, internship: Dict) -> bool:
        """
        Check if candidate's sector interests align with internship sector
        """
        interested_sectors = candidate.get('interested_sectors', [])
        internship_sector = internship.get('sector', '')
        
        return internship_sector in interested_sectors or len(interested_sectors) == 0
    
    def match_candidates_to_internships(
        self, 
        candidates: List[Dict], 
        internships: List[Dict],
        capacity_constraints: bool = True
    ) -> List[Dict]:
        """
        Main matching algorithm - assigns candidates to internships
        Returns list of matches with scores
        """
        matches = []
        assigned_candidates = set()
        internship_assignments = {i['id']: [] for i in internships}
        
        # Calculate all match scores
        all_scores = []
        for candidate in candidates:
            for internship in internships:
                score = self.calculate_match_score(candidate, internship)
                all_scores.append({
                    'candidate_id': candidate['id'],
                    'candidate_name': candidate['name'],
                    'internship_id': internship['id'],
                    'internship_title': internship['title'],
                    'company': internship['company'],
                    'score': score
                })
        
        # Sort by score (highest first)
        all_scores.sort(key=lambda x: x['score'], reverse=True)
        
        # Assign candidates to internships
        for match in all_scores:
            candidate_id = match['candidate_id']
            internship_id = match['internship_id']
            
            # Check if candidate already assigned
            if candidate_id in assigned_candidates:
                continue
            
            # Check capacity constraints
            if capacity_constraints:
                internship = next(i for i in internships if i['id'] == internship_id)
                if len(internship_assignments[internship_id]) >= internship.get('capacity', 1):
                    continue
            
            # Make assignment
            if match['score'] >= 50:  # Minimum threshold
                matches.append(match)
                assigned_candidates.add(candidate_id)
                internship_assignments[internship_id].append(candidate_id)
        
        return matches
    
    def generate_diversity_report(self, matches: List[Dict], candidates: List[Dict]) -> Dict:
        """
        Generate diversity metrics for the matching results
        """
        matched_ids = [m['candidate_id'] for m in matches]
        matched_candidates = [c for c in candidates if c['id'] in matched_ids]
        
        total_matched = len(matched_candidates)
        if total_matched == 0:
            return {}
        
        report = {
            'total_matched': total_matched,
            'rural_representation': sum(1 for c in matched_candidates if c.get('from_rural_area', False)) / total_matched * 100,
            'aspirational_district': sum(1 for c in matched_candidates if c.get('from_aspirational_district', False)) / total_matched * 100,
            'gender_distribution': {
                'female': sum(1 for c in matched_candidates if c.get('gender', '').lower() == 'female') / total_matched * 100,
                'male': sum(1 for c in matched_candidates if c.get('gender', '').lower() == 'male') / total_matched * 100
            },
            'social_category_distribution': {},
            'average_match_score': np.mean([m['score'] for m in matches])
        }
        
        # Calculate social category distribution
        categories = ['SC', 'ST', 'OBC', 'EWS', 'General']
        for category in categories:
            count = sum(1 for c in matched_candidates if c.get('social_category', '') == category)
            report['social_category_distribution'][category] = count / total_matched * 100 if total_matched > 0 else 0
        
        return report
    
    def get_recommendations(self, candidate: Dict, internships: List[Dict], top_n: int = 5) -> List[Dict]:
        """
        Get top N internship recommendations for a specific candidate
        """
        recommendations = []
        
        for internship in internships:
            score = self.calculate_match_score(candidate, internship)
            recommendations.append({
                'internship_id': internship['id'],
                'title': internship['title'],
                'company': internship['company'],
                'location': internship['location'],
                'sector': internship['sector'],
                'match_score': score,
                'match_reasons': self._get_match_reasons(candidate, internship, score)
            })
        
        # Sort by score and return top N
        recommendations.sort(key=lambda x: x['match_score'], reverse=True)
        return recommendations[:top_n]
    
    def _get_match_reasons(self, candidate: Dict, internship: Dict, score: float) -> List[str]:
        """
        Generate human-readable reasons for the match
        """
        reasons = []
        
        # Check skill matches
        candidate_skills = set(candidate.get('skills', []))
        required_skills = set(internship.get('required_skills', []))
        matched_skills = candidate_skills.intersection(required_skills)
        if matched_skills:
            reasons.append(f"Skills match: {', '.join(matched_skills)}")
        
        # Location match
        if self._check_location_match(candidate, internship):
            reasons.append(f"Location preference matched: {internship['location']}")
        
        # Sector match
        if self._check_sector_match(candidate, internship):
            reasons.append(f"Sector interest aligned: {internship['sector']}")
        
        # GPA match
        if candidate.get('gpa', 0) >= internship.get('min_gpa', 0):
            reasons.append("Meets academic requirements")
        
        # Affirmative action
        if candidate.get('from_rural_area', False) or candidate.get('from_aspirational_district', False):
            reasons.append("Priority candidate (Rural/Aspirational District)")
        
        return reasons
