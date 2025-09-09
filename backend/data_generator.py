"""
Sample Data Generator for PM Internship Matching System
Generates realistic candidate and internship data for testing
"""

import random
import json
from typing import List, Dict
import uuid
from datetime import datetime, timedelta

class DataGenerator:
    def __init__(self):
        self.skills_pool = [
            'Python', 'Java', 'JavaScript', 'C++', 'SQL', 'R',
            'Machine Learning', 'Data Analysis', 'Web Development',
            'Mobile Development', 'Cloud Computing', 'DevOps',
            'Project Management', 'Communication', 'Leadership',
            'Problem Solving', 'Teamwork', 'Research'
        ]
        
        self.locations = [
            'Delhi', 'Mumbai', 'Bangalore', 'Chennai', 'Kolkata',
            'Hyderabad', 'Pune', 'Ahmedabad', 'Jaipur', 'Lucknow',
            'Bhopal', 'Patna', 'Chandigarh', 'Guwahati', 'Kochi'
        ]
        
        self.sectors = [
            'Information Technology', 'Finance & Banking', 'Healthcare',
            'Manufacturing', 'Education', 'E-commerce', 'Consulting',
            'Media & Entertainment', 'Agriculture', 'Energy & Power',
            'Telecommunications', 'Retail', 'Government', 'NGO/Social'
        ]
        
        self.companies = [
            'TechCorp India', 'Digital Solutions Ltd', 'InnovateTech',
            'DataMinds Analytics', 'CloudFirst Systems', 'AI Ventures',
            'FinTech Solutions', 'HealthTech India', 'EduTech Innovations',
            'GreenEnergy Corp', 'SmartCity Solutions', 'AgriTech India',
            'MediaWorks', 'ConsultPro', 'StartupHub'
        ]
        
        self.first_names = [
            'Aarav', 'Aditi', 'Arjun', 'Ananya', 'Rahul', 'Priya',
            'Rohan', 'Sneha', 'Vikram', 'Kavya', 'Siddharth', 'Ishaan',
            'Aisha', 'Kabir', 'Zara', 'Aryan', 'Diya', 'Vivaan',
            'Meera', 'Krish', 'Sara', 'Ayush', 'Nisha', 'Dev'
        ]
        
        self.last_names = [
            'Sharma', 'Verma', 'Patel', 'Kumar', 'Singh', 'Reddy',
            'Gupta', 'Joshi', 'Nair', 'Mehta', 'Agarwal', 'Iyer',
            'Banerjee', 'Rao', 'Khanna', 'Mishra', 'Pandey', 'Saxena'
        ]
        
        self.universities = [
            'IIT Delhi', 'IIT Bombay', 'IIT Madras', 'IIT Kanpur',
            'NIT Trichy', 'NIT Warangal', 'BITS Pilani', 'Delhi University',
            'JNU', 'Jadavpur University', 'Anna University', 'VIT',
            'Manipal University', 'Amity University', 'SRM University'
        ]
        
        self.degrees = [
            'B.Tech Computer Science', 'B.Tech Electronics', 'B.Tech Mechanical',
            'BCA', 'B.Sc Computer Science', 'B.Sc Mathematics', 'B.Com',
            'BBA', 'B.A Economics', 'B.Tech Civil', 'B.Tech Chemical',
            'B.Sc Statistics', 'B.Des', 'B.Arch'
        ]
    
    def generate_candidates(self, count: int = 100) -> List[Dict]:
        """Generate sample candidate profiles"""
        candidates = []
        
        for i in range(count):
            # Basic info
            gender = random.choice(['Male', 'Female'])
            first_name = random.choice(self.first_names)
            last_name = random.choice(self.last_names)
            
            # Academic info
            gpa = round(random.uniform(6.0, 9.8), 2)
            year_of_study = random.choice([2, 3, 4])
            
            # Skills - select 3-7 random skills
            num_skills = random.randint(3, 7)
            skills = random.sample(self.skills_pool, num_skills)
            
            # Location preferences - select 2-5 locations
            num_locations = random.randint(2, 5)
            preferred_locations = random.sample(self.locations, num_locations)
            
            # Sector interests - select 2-4 sectors
            num_sectors = random.randint(2, 4)
            interested_sectors = random.sample(self.sectors, num_sectors)
            
            # Affirmative action factors
            from_rural = random.random() < 0.3  # 30% from rural areas
            from_aspirational = random.random() < 0.25  # 25% from aspirational districts
            social_category = random.choices(
                ['General', 'OBC', 'SC', 'ST', 'EWS'],
                weights=[40, 30, 15, 10, 5]
            )[0]
            first_gen_learner = random.random() < 0.2  # 20% first generation learners
            
            # Past experience
            internships_completed = random.choices([0, 1, 2], weights=[60, 30, 10])[0]
            
            candidate = {
                'id': f"CAN{str(uuid.uuid4())[:8]}",
                'name': f"{first_name} {last_name}",
                'email': f"{first_name.lower()}.{last_name.lower()}@student.edu",
                'gender': gender,
                'age': random.randint(18, 24),
                'university': random.choice(self.universities),
                'degree': random.choice(self.degrees),
                'year_of_study': year_of_study,
                'gpa': gpa,
                'skills': skills,
                'preferred_locations': preferred_locations,
                'interested_sectors': interested_sectors,
                'from_rural_area': from_rural,
                'from_aspirational_district': from_aspirational,
                'social_category': social_category,
                'first_generation_learner': first_gen_learner,
                'internships_completed': internships_completed,
                'available_from': datetime.now().strftime('%Y-%m-%d'),
                'duration_preference': random.choice([2, 3, 6])  # months
            }
            
            candidates.append(candidate)
        
        return candidates
    
    def generate_internships(self, count: int = 50) -> List[Dict]:
        """Generate sample internship opportunities"""
        internships = []
        
        for i in range(count):
            company = random.choice(self.companies)
            sector = random.choice(self.sectors)
            location = random.choice(self.locations)
            
            # Required skills - select 3-6 skills
            num_skills = random.randint(3, 6)
            required_skills = random.sample(self.skills_pool, num_skills)
            
            # Generate meaningful title based on skills
            title_templates = [
                "Software Development Intern",
                "Data Analytics Intern",
                "Machine Learning Intern",
                "Web Development Intern",
                "Business Analysis Intern",
                "Marketing Analytics Intern",
                "Product Management Intern",
                "Research Intern",
                "Cloud Engineering Intern",
                "UI/UX Design Intern"
            ]
            
            internship = {
                'id': f"INT{str(uuid.uuid4())[:8]}",
                'title': random.choice(title_templates),
                'company': company,
                'sector': sector,
                'location': location,
                'description': f"Exciting internship opportunity at {company} in {sector} sector. "
                              f"Work on real-world projects and gain hands-on experience.",
                'required_skills': required_skills,
                'min_gpa': round(random.uniform(6.0, 8.0), 1),
                'experience_required': random.choice([0, 0, 0, 1]),  # Most don't require experience
                'duration': random.choice([2, 3, 6]),  # months
                'stipend': random.choice([5000, 10000, 15000, 20000, 25000]),
                'capacity': random.randint(1, 5),  # Number of interns they can take
                'location_specific': random.random() < 0.7,  # 70% are location specific
                'diversity_target': round(random.uniform(0.3, 0.7), 2),
                'start_date': (datetime.now() + timedelta(days=random.randint(30, 90))).strftime('%Y-%m-%d'),
                'application_deadline': (datetime.now() + timedelta(days=random.randint(7, 30))).strftime('%Y-%m-%d'),
                'work_mode': random.choice(['On-site', 'Remote', 'Hybrid'])
            }
            
            internships.append(internship)
        
        return internships
    
    def save_to_json(self, data: List[Dict], filename: str):
        """Save generated data to JSON file"""
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_from_json(self, filename: str) -> List[Dict]:
        """Load data from JSON file"""
        with open(filename, 'r') as f:
            return json.load(f)
    
    def generate_sample_dataset(self):
        """Generate and save a complete sample dataset"""
        print("Generating sample candidates...")
        candidates = self.generate_candidates(200)
        self.save_to_json(candidates, '../data/candidates.json')
        print(f"Generated {len(candidates)} candidates")
        
        print("Generating sample internships...")
        internships = self.generate_internships(75)
        self.save_to_json(internships, '../data/internships.json')
        print(f"Generated {len(internships)} internships")
        
        return candidates, internships

if __name__ == "__main__":
    generator = DataGenerator()
    candidates, internships = generator.generate_sample_dataset()
    
    # Print some statistics
    print("\n=== Dataset Statistics ===")
    print(f"Total Candidates: {len(candidates)}")
    print(f"Total Internships: {len(internships)}")
    
    # Calculate diversity metrics
    rural_count = sum(1 for c in candidates if c['from_rural_area'])
    aspirational_count = sum(1 for c in candidates if c['from_aspirational_district'])
    female_count = sum(1 for c in candidates if c['gender'] == 'Female')
    
    print(f"\nDiversity Metrics:")
    print(f"Rural Candidates: {rural_count} ({rural_count/len(candidates)*100:.1f}%)")
    print(f"Aspirational District: {aspirational_count} ({aspirational_count/len(candidates)*100:.1f}%)")
    print(f"Female Candidates: {female_count} ({female_count/len(candidates)*100:.1f}%)")
    
    # Skills distribution
    all_skills = []
    for c in candidates:
        all_skills.extend(c['skills'])
    
    from collections import Counter
    skill_counts = Counter(all_skills)
    print(f"\nTop 5 Most Common Skills:")
    for skill, count in skill_counts.most_common(5):
        print(f"  {skill}: {count} candidates")
