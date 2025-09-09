// PM Internship Matching System - Frontend JavaScript

// Sample data (will be replaced with API calls in production)
let candidates = [];
let internships = [];
let matches = [];

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
    setupEventListeners();
    loadSampleData();
});

function initializeApp() {
    // Set up tab navigation
    const tabButtons = document.querySelectorAll('.tab-btn');
    tabButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            switchTab(this.dataset.tab);
        });
    });

    // Update slider value display
    const minScoreSlider = document.getElementById('minScore');
    if (minScoreSlider) {
        minScoreSlider.addEventListener('input', function() {
            document.getElementById('minScoreValue').textContent = this.value + '%';
        });
    }
}

function setupEventListeners() {
    // Search functionality
    const candidateSearch = document.getElementById('candidateSearch');
    if (candidateSearch) {
        candidateSearch.addEventListener('input', debounce(searchCandidates, 300));
    }

    const internshipSearch = document.getElementById('internshipSearch');
    if (internshipSearch) {
        internshipSearch.addEventListener('input', debounce(searchInternships, 300));
    }

    // Sector filter
    const sectorFilter = document.getElementById('sectorFilter');
    if (sectorFilter) {
        sectorFilter.addEventListener('change', filterInternshipsBySector);
    }
}

function switchTab(tabName) {
    // Hide all tab contents
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });

    // Remove active class from all buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    // Show selected tab
    document.getElementById(tabName).classList.add('active');
    
    // Add active class to clicked button
    document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');

    // Load data for specific tabs
    if (tabName === 'dashboard') {
        updateDashboard();
    } else if (tabName === 'candidates') {
        loadCandidates();
    } else if (tabName === 'internships') {
        loadInternships();
    } else if (tabName === 'reports') {
        generateReports();
    }
}

function loadSampleData() {
    // Generate sample candidates
    candidates = generateSampleCandidates(200);
    
    // Generate sample internships
    internships = generateSampleInternships(75);
    
    // Update dashboard
    updateDashboard();
}

function generateSampleCandidates(count) {
    const sampleCandidates = [];
    const firstNames = ['Aarav', 'Aditi', 'Arjun', 'Ananya', 'Rahul', 'Priya', 'Rohan', 'Sneha'];
    const lastNames = ['Sharma', 'Verma', 'Patel', 'Kumar', 'Singh', 'Reddy', 'Gupta'];
    const universities = ['IIT Delhi', 'IIT Bombay', 'NIT Trichy', 'BITS Pilani', 'Delhi University'];
    const skills = ['Python', 'Java', 'JavaScript', 'Machine Learning', 'Data Analysis', 'Web Development'];
    const locations = ['Delhi', 'Mumbai', 'Bangalore', 'Chennai', 'Hyderabad', 'Pune'];
    const categories = ['General', 'OBC', 'SC', 'ST', 'EWS'];

    for (let i = 0; i < count; i++) {
        const firstName = firstNames[Math.floor(Math.random() * firstNames.length)];
        const lastName = lastNames[Math.floor(Math.random() * lastNames.length)];
        
        sampleCandidates.push({
            id: `CAN${String(i + 1).padStart(4, '0')}`,
            name: `${firstName} ${lastName}`,
            email: `${firstName.toLowerCase()}.${lastName.toLowerCase()}@student.edu`,
            university: universities[Math.floor(Math.random() * universities.length)],
            gpa: (Math.random() * 4 + 6).toFixed(2),
            skills: getRandomSubset(skills, 3 + Math.floor(Math.random() * 3)),
            preferred_locations: getRandomSubset(locations, 2 + Math.floor(Math.random() * 2)),
            social_category: categories[Math.floor(Math.random() * categories.length)],
            from_rural_area: Math.random() < 0.3,
            from_aspirational_district: Math.random() < 0.25,
            gender: Math.random() < 0.5 ? 'Male' : 'Female',
            internships_completed: Math.floor(Math.random() * 3)
        });
    }
    
    return sampleCandidates;
}

function generateSampleInternships(count) {
    const sampleInternships = [];
    const companies = ['TechCorp India', 'Digital Solutions', 'InnovateTech', 'DataMinds', 'CloudFirst'];
    const titles = ['Software Development Intern', 'Data Analytics Intern', 'ML Intern', 'Web Development Intern'];
    const sectors = ['Information Technology', 'Finance', 'Healthcare', 'E-commerce', 'Education'];
    const locations = ['Delhi', 'Mumbai', 'Bangalore', 'Chennai', 'Hyderabad', 'Pune'];
    const skills = ['Python', 'Java', 'JavaScript', 'Machine Learning', 'Data Analysis', 'SQL'];
    const workModes = ['On-site', 'Remote', 'Hybrid'];

    for (let i = 0; i < count; i++) {
        sampleInternships.push({
            id: `INT${String(i + 1).padStart(4, '0')}`,
            title: titles[Math.floor(Math.random() * titles.length)],
            company: companies[Math.floor(Math.random() * companies.length)],
            sector: sectors[Math.floor(Math.random() * sectors.length)],
            location: locations[Math.floor(Math.random() * locations.length)],
            required_skills: getRandomSubset(skills, 3 + Math.floor(Math.random() * 3)),
            min_gpa: (Math.random() * 2 + 6).toFixed(1),
            duration: [2, 3, 6][Math.floor(Math.random() * 3)],
            stipend: Math.floor(Math.random() * 20000) + 5000,
            capacity: Math.floor(Math.random() * 5) + 1,
            work_mode: workModes[Math.floor(Math.random() * workModes.length)]
        });
    }
    
    return sampleInternships;
}

function getRandomSubset(array, count) {
    const shuffled = array.sort(() => 0.5 - Math.random());
    return shuffled.slice(0, count);
}

function updateDashboard() {
    // Update statistics
    document.getElementById('totalCandidates').textContent = candidates.length;
    document.getElementById('totalInternships').textContent = internships.length;
    document.getElementById('totalMatches').textContent = matches.length;
    document.getElementById('avgScore').textContent = matches.length > 0 
        ? Math.round(matches.reduce((sum, m) => sum + m.score, 0) / matches.length) + '%'
        : '0%';

    // Create charts
    createScoreChart();
    createDiversityChart();
}

function createScoreChart() {
    const ctx = document.getElementById('scoreChart');
    if (!ctx) return;

    // Destroy existing chart if it exists
    if (window.scoreChart) {
        window.scoreChart.destroy();
    }

    const scoreRanges = {
        '90-100': 0,
        '80-89': 0,
        '70-79': 0,
        '60-69': 0,
        '50-59': 0,
        'Below 50': 0
    };

    matches.forEach(match => {
        if (match.score >= 90) scoreRanges['90-100']++;
        else if (match.score >= 80) scoreRanges['80-89']++;
        else if (match.score >= 70) scoreRanges['70-79']++;
        else if (match.score >= 60) scoreRanges['60-69']++;
        else if (match.score >= 50) scoreRanges['50-59']++;
        else scoreRanges['Below 50']++;
    });

    window.scoreChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: Object.keys(scoreRanges),
            datasets: [{
                label: 'Number of Matches',
                data: Object.values(scoreRanges),
                backgroundColor: 'rgba(79, 70, 229, 0.6)',
                borderColor: 'rgba(79, 70, 229, 1)',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    }
                }
            }
        }
    });
}

function createDiversityChart() {
    const ctx = document.getElementById('diversityChart');
    if (!ctx) return;

    // Destroy existing chart if it exists
    if (window.diversityChart) {
        window.diversityChart.destroy();
    }

    const ruralCount = candidates.filter(c => c.from_rural_area).length;
    const urbanCount = candidates.length - ruralCount;
    const femaleCount = candidates.filter(c => c.gender === 'Female').length;
    const maleCount = candidates.length - femaleCount;

    window.diversityChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Rural', 'Urban', 'Female', 'Male'],
            datasets: [{
                data: [ruralCount, urbanCount, femaleCount, maleCount],
                backgroundColor: [
                    'rgba(16, 185, 129, 0.6)',
                    'rgba(6, 182, 212, 0.6)',
                    'rgba(236, 72, 153, 0.6)',
                    'rgba(59, 130, 246, 0.6)'
                ],
                borderColor: [
                    'rgba(16, 185, 129, 1)',
                    'rgba(6, 182, 212, 1)',
                    'rgba(236, 72, 153, 1)',
                    'rgba(59, 130, 246, 1)'
                ],
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                }
            }
        }
    });
}

function loadCandidates() {
    const tbody = document.getElementById('candidatesTableBody');
    if (!tbody) return;

    tbody.innerHTML = '';
    
    // Display first 20 candidates
    candidates.slice(0, 20).forEach(candidate => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${candidate.id}</td>
            <td>${candidate.name}</td>
            <td>${candidate.university}</td>
            <td>${candidate.gpa}</td>
            <td>
                <div class="skills-tags">
                    ${candidate.skills.slice(0, 3).map(skill => 
                        `<span class="skill-tag">${skill}</span>`
                    ).join('')}
                </div>
            </td>
            <td>${candidate.preferred_locations.slice(0, 2).join(', ')}</td>
            <td>${candidate.social_category}</td>
            <td>
                <button class="btn-secondary" onclick="viewCandidate('${candidate.id}')">View</button>
                <button class="btn-primary" onclick="matchCandidate('${candidate.id}')">Match</button>
            </td>
        `;
        tbody.appendChild(row);
    });
}

function loadInternships() {
    const grid = document.getElementById('internshipsGrid');
    if (!grid) return;

    grid.innerHTML = '';
    
    internships.slice(0, 12).forEach(internship => {
        const card = document.createElement('div');
        card.className = 'internship-card';
        
        const badgeClass = internship.work_mode === 'Remote' ? 'badge-remote' : 
                          internship.work_mode === 'On-site' ? 'badge-onsite' : 'badge-hybrid';
        
        card.innerHTML = `
            <div class="internship-header">
                <div>
                    <h3 class="internship-title">${internship.title}</h3>
                    <p class="company-name">${internship.company}</p>
                </div>
                <span class="internship-badge ${badgeClass}">${internship.work_mode}</span>
            </div>
            <div class="internship-details">
                <div class="detail-item">
                    <svg width="16" height="16" fill="currentColor" viewBox="0 0 16 16">
                        <path d="M8 16s6-5.686 6-10A6 6 0 0 0 2 6c0 4.314 6 10 6 10zm0-7a3 3 0 1 1 0-6 3 3 0 0 1 0 6z"/>
                    </svg>
                    ${internship.location}
                </div>
                <div class="detail-item">
                    <svg width="16" height="16" fill="currentColor" viewBox="0 0 16 16">
                        <path d="M4 10.781c.148 1.667 1.513 2.85 3.591 3.003V15h1.043v-1.216c2.27-.179 3.678-1.438 3.678-3.3 0-1.59-.947-2.51-2.956-3.028l-.722-.187V3.467c1.122.11 1.879.714 2.07 1.616h1.47c-.166-1.6-1.54-2.748-3.54-2.875V1H7.591v1.233c-1.939.23-3.27 1.472-3.27 3.156 0 1.454.966 2.483 2.661 2.917l.61.162v4.031c-1.149-.17-1.94-.8-2.131-1.718H4zm3.391-3.836c-1.043-.263-1.6-.825-1.6-1.616 0-.944.704-1.641 1.8-1.828v3.495l-.2-.05zm1.591 1.872c1.287.323 1.852.859 1.852 1.769 0 1.097-.826 1.828-2.2 1.939V8.73l.348.086z"/>
                    </svg>
                    ₹${internship.stipend}/month
                </div>
                <div class="detail-item">
                    <svg width="16" height="16" fill="currentColor" viewBox="0 0 16 16">
                        <path d="M8 3.5a.5.5 0 0 0-1 0V9a.5.5 0 0 0 .252.434l3.5 2a.5.5 0 0 0 .496-.868L8 8.71V3.5z"/>
                        <path d="M8 16A8 8 0 1 0 8 0a8 8 0 0 0 0 16zm7-8A7 7 0 1 1 1 8a7 7 0 0 1 14 0z"/>
                    </svg>
                    ${internship.duration} months
                </div>
                <div class="detail-item">
                    <svg width="16" height="16" fill="currentColor" viewBox="0 0 16 16">
                        <path d="M7 14s-1 0-1-1 1-4 5-4 5 3 5 4-1 1-1 1H7zm4-6a3 3 0 1 0 0-6 3 3 0 0 0 0 6z"/>
                        <path fill-rule="evenodd" d="M5.216 14A2.238 2.238 0 0 1 5 13c0-1.355.68-2.75 1.936-3.72A6.325 6.325 0 0 0 5 9c-4 0-5 3-5 4s1 1 1 1h4.216z"/>
                    </svg>
                    ${internship.capacity} positions
                </div>
            </div>
        `;
        
        grid.appendChild(card);
    });
}

function startMatching() {
    const progressContainer = document.getElementById('matchingProgress');
    const resultsContainer = document.getElementById('matchingResults');
    const progressFill = document.getElementById('progressFill');
    const progressPercent = document.getElementById('progressPercent');
    
    // Show progress
    progressContainer.style.display = 'block';
    resultsContainer.style.display = 'none';
    
    // Simulate matching process
    let progress = 0;
    const interval = setInterval(() => {
        progress += 10;
        progressFill.style.width = progress + '%';
        progressPercent.textContent = progress + '%';
        
        if (progress >= 100) {
            clearInterval(interval);
            performMatching();
        }
    }, 200);
}

function performMatching() {
    const minScore = parseInt(document.getElementById('minScore').value);
    const startTime = Date.now();
    
    // Clear existing matches
    matches = [];
    
    // Simple matching algorithm (placeholder for actual AI matching)
    candidates.forEach(candidate => {
        internships.forEach(internship => {
            const score = calculateMatchScore(candidate, internship);
            if (score >= minScore && matches.length < 50) {
                matches.push({
                    candidate_id: candidate.id,
                    candidate_name: candidate.name,
                    internship_id: internship.id,
                    internship_title: internship.title,
                    company: internship.company,
                    score: score
                });
            }
        });
    });
    
    // Sort matches by score
    matches.sort((a, b) => b.score - a.score);
    
    // Take top matches
    matches = matches.slice(0, 30);
    
    const processingTime = ((Date.now() - startTime) / 1000).toFixed(1);
    
    // Display results
    displayMatchingResults(processingTime);
}

function calculateMatchScore(candidate, internship) {
    let score = 50; // Base score
    
    // Skills match (up to 30 points)
    const skillsMatch = candidate.skills.filter(skill => 
        internship.required_skills.includes(skill)
    ).length;
    score += (skillsMatch / internship.required_skills.length) * 30;
    
    // GPA match (up to 10 points)
    if (parseFloat(candidate.gpa) >= parseFloat(internship.min_gpa)) {
        score += 10;
    }
    
    // Location match (up to 10 points)
    if (candidate.preferred_locations.includes(internship.location)) {
        score += 10;
    }
    
    // Add random variation for demo
    score += Math.random() * 10 - 5;
    
    return Math.min(Math.max(Math.round(score), 0), 100);
}

function displayMatchingResults(processingTime) {
    const progressContainer = document.getElementById('matchingProgress');
    const resultsContainer = document.getElementById('matchingResults');
    const matchesList = document.getElementById('matchesList');
    
    progressContainer.style.display = 'none';
    resultsContainer.style.display = 'block';
    
    // Update summary
    document.getElementById('matchedCount').textContent = matches.length;
    document.getElementById('avgMatchScore').textContent = 
        Math.round(matches.reduce((sum, m) => sum + m.score, 0) / matches.length) + '%';
    document.getElementById('processingTime').textContent = processingTime + 's';
    
    // Display matches
    matchesList.innerHTML = '';
    matches.forEach(match => {
        const scoreClass = match.score >= 80 ? 'score-high' : 
                          match.score >= 60 ? 'score-medium' : 'score-low';
        
        const matchItem = document.createElement('div');
        matchItem.className = 'match-item';
        matchItem.innerHTML = `
            <div class="match-info">
                <strong>${match.candidate_name}</strong> → 
                <strong>${match.internship_title}</strong> at ${match.company}
            </div>
            <div class="match-score">
                <span class="score-badge ${scoreClass}">${match.score}% Match</span>
                <button class="btn-primary" onclick="confirmMatch('${match.candidate_id}', '${match.internship_id}')">
                    Confirm
                </button>
            </div>
        `;
        matchesList.appendChild(matchItem);
    });
    
    // Update dashboard
    updateDashboard();
}

function runQuickMatch() {
    switchTab('matching');
    setTimeout(() => startMatching(), 500);
}

function generateReports() {
    generateDiversityReport();
    createSectorChart();
    createLocationChart();
    generateSkillsGapReport();
}

function generateDiversityReport() {
    const reportDiv = document.getElementById('diversityReport');
    if (!reportDiv) return;
    
    const totalCandidates = candidates.length;
    const ruralCount = candidates.filter(c => c.from_rural_area).length;
    const aspirationalCount = candidates.filter(c => c.from_aspirational_district).length;
    const femaleCount = candidates.filter(c => c.gender === 'Female').length;
    
    const categories = ['General', 'OBC', 'SC', 'ST', 'EWS'];
    const categoryDistribution = {};
    categories.forEach(cat => {
        categoryDistribution[cat] = candidates.filter(c => c.social_category === cat).length;
    });
    
    reportDiv.innerHTML = `
        <div class="metric-row">
            <span class="metric-label">Rural Representation</span>
            <span class="metric-value">${((ruralCount / totalCandidates) * 100).toFixed(1)}%</span>
        </div>
        <div class="metric-row">
            <span class="metric-label">Aspirational Districts</span>
            <span class="metric-value">${((aspirationalCount / totalCandidates) * 100).toFixed(1)}%</span>
        </div>
        <div class="metric-row">
            <span class="metric-label">Female Candidates</span>
            <span class="metric-value">${((femaleCount / totalCandidates) * 100).toFixed(1)}%</span>
        </div>
        ${Object.entries(categoryDistribution).map(([cat, count]) => `
            <div class="metric-row">
                <span class="metric-label">${cat}</span>
                <span class="metric-value">${((count / totalCandidates) * 100).toFixed(1)}%</span>
            </div>
        `).join('')}
    `;
}

function createSectorChart() {
    const ctx = document.getElementById('sectorChart');
    if (!ctx) return;
    
    // Destroy existing chart if it exists
    if (window.sectorChart) {
        window.sectorChart.destroy();
    }
    
    const sectorCounts = {};
    internships.forEach(internship => {
        sectorCounts[internship.sector] = (sectorCounts[internship.sector] || 0) + 1;
    });
    
    window.sectorChart = new Chart(ctx, {
        type: 'pie',
        data: {
            labels: Object.keys(sectorCounts),
            datasets: [{
                data: Object.values(sectorCounts),
                backgroundColor: [
                    'rgba(79, 70, 229, 0.6)',
                    'rgba(6, 182, 212, 0.6)',
                    'rgba(16, 185, 129, 0.6)',
                    'rgba(245, 158, 11, 0.6)',
                    'rgba(239, 68, 68, 0.6)'
                ]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });
}

function createLocationChart() {
    const ctx = document.getElementById('locationChart');
    if (!ctx) return;
    
    // Destroy existing chart if it exists
    if (window.locationChart) {
        window.locationChart.destroy();
    }
    
    const locationCounts = {};
    internships.forEach(internship => {
        locationCounts[internship.location] = (locationCounts[internship.location] || 0) + 1;
    });
    
    window.locationChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: Object.keys(locationCounts),
            datasets: [{
                label: 'Number of Internships',
                data: Object.values(locationCounts),
                backgroundColor: 'rgba(6, 182, 212, 0.6)',
                borderColor: 'rgba(6, 182, 212, 1)',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}

function generateSkillsGapReport() {
    const reportDiv = document.getElementById('skillsGapReport');
    if (!reportDiv) return;
    
    // Count required skills
    const requiredSkills = {};
    internships.forEach(internship => {
        internship.required_skills.forEach(skill => {
            requiredSkills[skill] = (requiredSkills[skill] || 0) + 1;
        });
    });
    
    // Count available skills
    const availableSkills = {};
    candidates.forEach(candidate => {
        candidate.skills.forEach(skill => {
            availableSkills[skill] = (availableSkills[skill] || 0) + 1;
        });
    });
    
    // Calculate gaps
    const skillGaps = [];
    Object.keys(requiredSkills).forEach(skill => {
        const demand = requiredSkills[skill];
        const supply = availableSkills[skill] || 0;
        const gap = demand - supply;
        if (gap > 0) {
            skillGaps.push({ skill, demand, supply, gap });
        }
    });
    
    skillGaps.sort((a, b) => b.gap - a.gap);
    
    reportDiv.innerHTML = `
        <h4>Top Skills in Demand</h4>
        ${skillGaps.slice(0, 5).map(item => `
            <div class="metric-row">
                <span class="metric-label">${item.skill}</span>
                <span class="metric-value">Gap: ${item.gap} (Demand: ${item.demand}, Supply: ${item.supply})</span>
            </div>
        `).join('')}
    `;
}

// Utility functions
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

function searchCandidates() {
    const searchTerm = document.getElementById('candidateSearch').value.toLowerCase();
    // Implement search logic
    console.log('Searching candidates:', searchTerm);
}

function searchInternships() {
    const searchTerm = document.getElementById('internshipSearch').value.toLowerCase();
    // Implement search logic
    console.log('Searching internships:', searchTerm);
}

function filterInternshipsBySector() {
    const sector = document.getElementById('sectorFilter').value;
    // Implement filter logic
    console.log('Filtering by sector:', sector);
}

function viewCandidate(id) {
    const candidate = candidates.find(c => c.id === id);
    if (candidate) {
        alert(`Viewing candidate: ${candidate.name}\nUniversity: ${candidate.university}\nGPA: ${candidate.gpa}`);
    }
}

function matchCandidate(id) {
    const candidate = candidates.find(c => c.id === id);
    if (candidate) {
        alert(`Finding matches for: ${candidate.name}`);
    }
}

function confirmMatch(candidateId, internshipId) {
    alert(`Match confirmed!\nCandidate: ${candidateId}\nInternship: ${internshipId}`);
}

function addCandidate() {
    alert('Add Candidate form would open here');
}

function addInternship() {
    alert('Add Internship form would open here');
}

function generateReport() {
    alert('Generating comprehensive report...');
}

function exportData() {
    const data = {
        candidates: candidates.length,
        internships: internships.length,
        matches: matches.length,
        timestamp: new Date().toISOString()
    };
    
    const dataStr = JSON.stringify(data, null, 2);
    const dataUri = 'data:application/json;charset=utf-8,'+ encodeURIComponent(dataStr);
    
    const exportFileDefaultName = 'pm_internship_data.json';
    
    const linkElement = document.createElement('a');
    linkElement.setAttribute('href', dataUri);
    linkElement.setAttribute('download', exportFileDefaultName);
    linkElement.click();
}

function closeModal() {
    document.getElementById('modal').classList.remove('show');
}
