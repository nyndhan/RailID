// Enhanced QRTracker Railway Management Dashboard

// Application data
const appData = {
  statistics: {
    total_components: 26800000,
    qr_codes_generated: 25500000,
    recent_installations: 12847,
    maintenance_due: 247
  },
  component_distribution: {
    elasticclip: 10720000,
    railpad: 8576000,
    liner: 5092000,
    sleeper: 2412000
  },
  monthly_trends: [
    {"month": "Jan", "installations": 1200000, "qr_generated": 1150000},
    {"month": "Feb", "installations": 1350000, "qr_generated": 1300000},
    {"month": "Mar", "installations": 1500000, "qr_generated": 1450000},
    {"month": "Apr", "installations": 1400000, "qr_generated": 1380000},
    {"month": "May", "installations": 1600000, "qr_generated": 1550000},
    {"month": "Jun", "installations": 1450000, "qr_generated": 1420000}
  ],
  railway_zones: {
    "CR": 2450000, "WR": 2180000, "ER": 1980000, "NR": 2100000,
    "SR": 1950000, "ECR": 1680000, "NCR": 1520000, "WCR": 1420000,
    "ECoR": 1380000, "SCR": 1650000, "SWR": 1280000, "NFR": 980000,
    "NWR": 1150000, "SER": 1320000, "SECR": 1180000, "NER": 950000, "SCoR": 890000
  },
  sample_components: [
    {
      "id": "EC2024001234", "type": "elasticclip", "status": "installed", "zone": "CR",
      "batch": "EC-CR-2024-001", "vendor": "VENDOR001", "manufacturing_date": "2024-01-15",
      "installation_date": "2024-03-20", "track_section": "CR-MM-001"
    },
    {
      "id": "RP2024005678", "type": "railpad", "status": "stored", "zone": "WR",
      "batch": "RP-WR-2024-002", "vendor": "VENDOR002", "manufacturing_date": "2024-02-10",
      "installation_date": null, "track_section": null
    },
    {
      "id": "LN2024009876", "type": "liner", "status": "manufactured", "zone": "ER",
      "batch": "LN-ER-2024-003", "vendor": "VENDOR003", "manufacturing_date": "2024-03-05",
      "installation_date": null, "track_section": null
    },
    {
      "id": "SL2024004321", "type": "sleeper", "status": "maintenance", "zone": "NR",
      "batch": "SL-NR-2024-004", "vendor": "VENDOR004", "manufacturing_date": "2023-12-20",
      "installation_date": "2024-01-15", "track_section": "NR-DL-002"
    }
  ],
  ai_insights: {
    high_risk_components: 127,
    predicted_failures: 23,
    maintenance_optimizations: 89,
    cost_savings_projected: 2450000
  }
};

// Charts
let distributionChart, trendsChart;

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    initializeNavigation();
    initializeThemeToggle();
    initializeCharts();
    populateDashboard();
    initializeFilters();
    simulateRealTimeUpdates();
});

// Navigation functionality
function initializeNavigation() {
    const navLinks = document.querySelectorAll('.nav-link');
    const sections = document.querySelectorAll('.content-section');

    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            e.stopPropagation();
            
            // Remove active class from all links and sections
            navLinks.forEach(l => l.classList.remove('active'));
            sections.forEach(s => s.classList.remove('active'));
            
            // Add active class to clicked link
            this.classList.add('active');
            
            // Show corresponding section
            const sectionId = this.getAttribute('data-section');
            const targetSection = document.getElementById(sectionId);
            if (targetSection) {
                targetSection.classList.add('active');
                
                // Initialize section-specific content if needed
                if (sectionId === 'dashboard') {
                    setTimeout(() => {
                        initializeCharts();
                    }, 100);
                }
            }
            
            return false;
        });
    });
    
    // Prevent form elements from triggering navigation
    document.addEventListener('click', function(e) {
        if (e.target.matches('input, select, textarea, button:not(.nav-link)')) {
            e.stopPropagation();
        }
    });
}

// Theme toggle functionality
function initializeThemeToggle() {
    const themeToggle = document.getElementById('themeToggle');
    if (!themeToggle) return;
    
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    
    // Set initial theme
    if (prefersDark) {
        document.documentElement.setAttribute('data-color-scheme', 'dark');
        themeToggle.innerHTML = '<i class="fas fa-sun"></i>';
    }
    
    themeToggle.addEventListener('click', function(e) {
        e.preventDefault();
        e.stopPropagation();
        
        const currentTheme = document.documentElement.getAttribute('data-color-scheme');
        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
        
        document.documentElement.setAttribute('data-color-scheme', newTheme);
        this.innerHTML = newTheme === 'dark' ? '<i class="fas fa-sun"></i>' : '<i class="fas fa-moon"></i>';
        
        // Reinitialize charts after theme change
        setTimeout(() => {
            if (distributionChart) distributionChart.destroy();
            if (trendsChart) trendsChart.destroy();
            initializeCharts();
        }, 100);
    });
}

// Initialize charts
function initializeCharts() {
    // Distribution Chart
    const distributionCtx = document.getElementById('distributionChart');
    if (distributionCtx) {
        if (distributionChart) {
            distributionChart.destroy();
        }
        distributionChart = new Chart(distributionCtx, {
            type: 'doughnut',
            data: {
                labels: ['Elastic Clips', 'Rail Pads', 'Liners', 'Sleepers'],
                datasets: [{
                    data: [
                        appData.component_distribution.elasticclip,
                        appData.component_distribution.railpad,
                        appData.component_distribution.liner,
                        appData.component_distribution.sleeper
                    ],
                    backgroundColor: ['#1FB8CD', '#FFC185', '#B4413C', '#5D878F']
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    // Trends Chart
    const trendsCtx = document.getElementById('trendsChart');
    if (trendsCtx) {
        if (trendsChart) {
            trendsChart.destroy();
        }
        trendsChart = new Chart(trendsCtx, {
            type: 'line',
            data: {
                labels: appData.monthly_trends.map(item => item.month),
                datasets: [{
                    label: 'Installations',
                    data: appData.monthly_trends.map(item => item.installations),
                    borderColor: '#1FB8CD',
                    backgroundColor: 'rgba(31, 184, 205, 0.1)',
                    tension: 0.4,
                    fill: true
                }, {
                    label: 'QR Generated',
                    data: appData.monthly_trends.map(item => item.qr_generated),
                    borderColor: '#FFC185',
                    backgroundColor: 'rgba(255, 193, 133, 0.1)',
                    tension: 0.4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            callback: function(value) {
                                return formatNumber(value);
                            }
                        }
                    }
                },
                plugins: {
                    legend: {
                        position: 'top'
                    }
                }
            }
        });
    }
}

// Populate dashboard with data
function populateDashboard() {
    populateZones();
    populateActivity();
    populateComponents();
    populateRecommendations();
    populateSyncLogs();
    populateMaintenanceSchedule();
}

// Populate railway zones
function populateZones() {
    const zonesGrid = document.getElementById('zonesGrid');
    if (!zonesGrid) return;

    const zonesHtml = Object.entries(appData.railway_zones).map(([zone, count]) => `
        <div class="zone-chip">
            <h4>${zone}</h4>
            <p>${formatNumber(count)}</p>
        </div>
    `).join('');

    zonesGrid.innerHTML = zonesHtml;
}

// Populate activity timeline
function populateActivity() {
    const timeline = document.getElementById('activityTimeline');
    if (!timeline) return;

    const activities = [
        { icon: 'fas fa-plus', title: 'New batch processed', desc: '1,247 elastic clips - CR Zone', time: '2 min ago' },
        { icon: 'fas fa-qrcode', title: 'QR codes generated', desc: '5,000 codes for batch RP-WR-2024-015', time: '8 min ago' },
        { icon: 'fas fa-wrench', title: 'Maintenance completed', desc: 'Track section NR-DL-002', time: '15 min ago' },
        { icon: 'fas fa-chart-line', title: 'AI analysis complete', desc: 'Predictive maintenance report ready', time: '1 hour ago' },
        { icon: 'fas fa-sync', title: 'UDM sync completed', desc: 'Data synchronized with portal', time: '2 hours ago' }
    ];

    const activitiesHtml = activities.map(activity => `
        <div class="activity-item">
            <div class="activity-icon">
                <i class="${activity.icon}"></i>
            </div>
            <div class="activity-content">
                <h5>${activity.title}</h5>
                <p>${activity.desc} • ${activity.time}</p>
            </div>
        </div>
    `).join('');

    timeline.innerHTML = activitiesHtml;
}

// Populate components table
function populateComponents() {
    const componentsTable = document.getElementById('componentsTable');
    if (!componentsTable) return;

    // Generate more sample data
    const componentTypes = ['elasticclip', 'railpad', 'liner', 'sleeper'];
    const statuses = ['manufactured', 'stored', 'installed', 'maintenance', 'retired'];
    const zones = Object.keys(appData.railway_zones);
    const vendors = ['VENDOR001', 'VENDOR002', 'VENDOR003', 'VENDOR004', 'VENDOR005'];

    const components = [];
    
    // Add sample components
    components.push(...appData.sample_components);
    
    // Generate additional components
    for (let i = 0; i < 20; i++) {
        const type = componentTypes[Math.floor(Math.random() * componentTypes.length)];
        const status = statuses[Math.floor(Math.random() * statuses.length)];
        const zone = zones[Math.floor(Math.random() * zones.length)];
        const vendor = vendors[Math.floor(Math.random() * vendors.length)];
        
        components.push({
            id: `${type.toUpperCase().substr(0,2)}2024${String(Math.floor(Math.random() * 999999)).padStart(6, '0')}`,
            type: type,
            status: status,
            zone: zone,
            batch: `${type.toUpperCase().substr(0,2)}-${zone}-2024-${String(Math.floor(Math.random() * 99) + 1).padStart(3, '0')}`,
            vendor: vendor,
            manufacturing_date: generateRandomDate(new Date(2024, 0, 1), new Date()),
            installation_date: status === 'installed' ? generateRandomDate(new Date(2024, 2, 1), new Date()) : null,
            track_section: status === 'installed' ? `${zone}-${generateRandomCode()}-${String(Math.floor(Math.random() * 999) + 1).padStart(3, '0')}` : null
        });
    }

    const componentsHtml = components.map(component => `
        <tr>
            <td>${component.id}</td>
            <td>${formatComponentType(component.type)}</td>
            <td><span class="status-badge ${component.status}">${component.status}</span></td>
            <td>${component.zone}</td>
            <td>${component.batch}</td>
            <td>${component.vendor}</td>
            <td>${formatDate(component.manufacturing_date)}</td>
            <td>
                <button class="btn btn--sm btn--outline" onclick="viewComponent('${component.id}')">View</button>
                <button class="btn btn--sm btn--secondary" onclick="editComponent('${component.id}')">Edit</button>
            </td>
        </tr>
    `).join('');

    componentsTable.innerHTML = componentsHtml;
}

// Populate AI recommendations
function populateRecommendations() {
    const recommendationsList = document.getElementById('recommendationsList');
    if (!recommendationsList) return;

    const recommendations = [
        {
            title: 'Predictive Maintenance Alert',
            description: 'Component batch EC-CR-2024-001 showing early wear patterns. Schedule maintenance within 30 days.',
            priority: 'high'
        },
        {
            title: 'Inventory Optimization',
            description: 'Western Railway zone running low on rail pads. Recommend increasing procurement by 15%.',
            priority: 'medium'
        },
        {
            title: 'Quality Improvement',
            description: 'VENDOR003 components showing 98.5% reliability. Consider expanding partnership.',
            priority: 'low'
        },
        {
            title: 'Cost Reduction Opportunity',
            description: 'Bulk procurement scheduling could reduce costs by ₹12.5L annually.',
            priority: 'medium'
        }
    ];

    const recommendationsHtml = recommendations.map(rec => `
        <div class="recommendation-item">
            <div class="recommendation-icon">
                <i class="fas fa-lightbulb"></i>
            </div>
            <div class="recommendation-content">
                <h5>${rec.title}</h5>
                <p>${rec.description}</p>
            </div>
        </div>
    `).join('');

    recommendationsList.innerHTML = recommendationsHtml;
}

// Populate sync logs
function populateSyncLogs() {
    const syncLogs = document.getElementById('syncLogs');
    if (!syncLogs) return;

    const logs = [
        { type: 'success', message: '[2024-09-21 19:58:32] UDM Portal sync completed successfully - 12,847 records updated', time: '2 min ago' },
        { type: 'success', message: '[2024-09-21 19:55:15] TMS Portal data synchronization complete - 247 maintenance records processed', time: '5 min ago' },
        { type: 'warning', message: '[2024-09-21 19:52:00] Slow response from UDM portal - retrying connection', time: '8 min ago' },
        { type: 'success', message: '[2024-09-21 19:48:30] Batch QR generation completed - 5,000 codes processed', time: '12 min ago' },
        { type: 'success', message: '[2024-09-21 19:45:00] Component lifecycle data updated - 1,247 components processed', time: '15 min ago' }
    ];

    const logsHtml = logs.map(log => `
        <div class="log-entry ${log.type}">
            ${log.message}
        </div>
    `).join('');

    syncLogs.innerHTML = logsHtml;
}

// Populate maintenance schedule
function populateMaintenanceSchedule() {
    const maintenanceSchedule = document.getElementById('maintenanceSchedule');
    if (!maintenanceSchedule) return;

    const schedules = [
        {
            title: 'Track Section CR-MM-001',
            description: 'Elastic clip replacement - High priority',
            date: '2024-09-25',
            components: '247 components'
        },
        {
            title: 'Track Section WR-AH-003',
            description: 'Rail pad inspection and maintenance',
            date: '2024-09-28',
            components: '156 components'
        },
        {
            title: 'Track Section NR-DL-002',
            description: 'Sleeper replacement program',
            date: '2024-10-02',
            components: '89 components'
        },
        {
            title: 'Track Section ER-HW-005',
            description: 'Preventive maintenance cycle',
            date: '2024-10-05',
            components: '324 components'
        }
    ];

    const schedulesHtml = schedules.map(schedule => `
        <div class="schedule-item">
            <div class="schedule-info">
                <h5>${schedule.title}</h5>
                <p>${schedule.description} • ${schedule.components}</p>
            </div>
            <div class="schedule-date">
                ${formatDate(schedule.date)}
            </div>
        </div>
    `).join('');

    maintenanceSchedule.innerHTML = schedulesHtml;
}

// Initialize filters
function initializeFilters() {
    const componentSearch = document.getElementById('componentSearch');
    const typeFilter = document.getElementById('typeFilter');
    const statusFilter = document.getElementById('statusFilter');

    if (componentSearch) {
        componentSearch.addEventListener('input', function(e) {
            e.stopPropagation();
            filterComponents();
        });
    }
    
    if (typeFilter) {
        typeFilter.addEventListener('change', function(e) {
            e.stopPropagation();
            filterComponents();
        });
    }
    
    if (statusFilter) {
        statusFilter.addEventListener('change', function(e) {
            e.stopPropagation();
            filterComponents();
        });
    }
}

// Filter components function
function filterComponents() {
    // This would typically filter the components table
    // For demo purposes, we'll just show a visual feedback
    const table = document.getElementById('componentsTable');
    if (table) {
        table.style.opacity = '0.7';
        setTimeout(() => {
            table.style.opacity = '1';
        }, 300);
    }
}

// Component action handlers
function viewComponent(id) {
    alert(`Viewing component: ${id}`);
}

function editComponent(id) {
    alert(`Editing component: ${id}`);
}

// Simulate real-time updates
function simulateRealTimeUpdates() {
    setInterval(() => {
        updateStatistics();
        updateActivityTimeline();
    }, 30000); // Update every 30 seconds
}

// Update statistics with small random changes
function updateStatistics() {
    const totalComponentsEl = document.getElementById('totalComponents');
    const qrGeneratedEl = document.getElementById('qrGenerated');
    const recentInstallsEl = document.getElementById('recentInstalls');

    if (totalComponentsEl) {
        const current = parseInt(totalComponentsEl.textContent.replace(/[^\d]/g, ''));
        const increment = Math.floor(Math.random() * 100) + 1;
        const newValue = current + increment;
        totalComponentsEl.textContent = formatNumber(newValue);
    }

    if (qrGeneratedEl) {
        const current = parseInt(qrGeneratedEl.textContent.replace(/[^\d]/g, ''));
        const increment = Math.floor(Math.random() * 50) + 1;
        const newValue = current + increment;
        qrGeneratedEl.textContent = formatNumber(newValue);
    }

    if (recentInstallsEl) {
        const current = parseInt(recentInstallsEl.textContent.replace(/[^\d,]/g, '').replace(/,/g, ''));
        const increment = Math.floor(Math.random() * 10) + 1;
        const newValue = current + increment;
        recentInstallsEl.textContent = newValue.toLocaleString();
    }
}

// Update activity timeline
function updateActivityTimeline() {
    const timeline = document.getElementById('activityTimeline');
    if (!timeline) return;

    const newActivities = [
        { icon: 'fas fa-plus', title: 'New batch processed', desc: `${Math.floor(Math.random() * 2000) + 500} components - ${getRandomZone()}`, time: 'Just now' },
        { icon: 'fas fa-sync', title: 'Data synchronized', desc: 'Portal sync completed successfully', time: 'Just now' }
    ];

    const randomActivity = newActivities[Math.floor(Math.random() * newActivities.length)];
    
    const newActivityHtml = `
        <div class="activity-item">
            <div class="activity-icon">
                <i class="${randomActivity.icon}"></i>
            </div>
            <div class="activity-content">
                <h5>${randomActivity.title}</h5>
                <p>${randomActivity.desc} • ${randomActivity.time}</p>
            </div>
        </div>
    `;

    timeline.insertAdjacentHTML('afterbegin', newActivityHtml);
    
    // Remove old activities to prevent overflow
    const activities = timeline.querySelectorAll('.activity-item');
    if (activities.length > 8) {
        activities[activities.length - 1].remove();
    }
}

// Utility functions
function formatNumber(num) {
    if (num >= 1000000) {
        return (num / 1000000).toFixed(1) + 'M';
    } else if (num >= 1000) {
        return (num / 1000).toFixed(1) + 'K';
    }
    return num.toString();
}

function formatComponentType(type) {
    const types = {
        'elasticclip': 'Elastic Clip',
        'railpad': 'Rail Pad',
        'liner': 'Liner',
        'sleeper': 'Sleeper'
    };
    return types[type] || type;
}

function formatDate(dateString) {
    if (!dateString) return '-';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-IN', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

function generateRandomDate(start, end) {
    const date = new Date(start.getTime() + Math.random() * (end.getTime() - start.getTime()));
    return date.toISOString().split('T')[0];
}

function generateRandomCode() {
    const codes = ['MM', 'AH', 'DL', 'HW', 'BL', 'KL', 'RJ', 'GJ'];
    return codes[Math.floor(Math.random() * codes.length)];
}

function getRandomZone() {
    const zones = Object.keys(appData.railway_zones);
    return zones[Math.floor(Math.random() * zones.length)];
}