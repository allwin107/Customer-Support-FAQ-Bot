// Load analytics data
async function loadAnalytics() {
    try {
        const response = await fetch('/api/analytics');
        const data = await response.json();
        
        // Update stats
        document.getElementById('totalQueries').textContent = data.total_queries;
        document.getElementById('resolvedQueries').textContent = data.resolved_queries;
        document.getElementById('escalations').textContent = data.escalations;
        document.getElementById('automationRate').textContent = data.automation_rate + '%';
        document.getElementById('activeSessions').textContent = data.active_sessions;
        
        // Update intents list
        const intentsList = document.getElementById('intentsList');
        intentsList.innerHTML = '';
        
        const sortedIntents = Object.entries(data.intents)
            .sort((a, b) => b[1] - a[1])
            .slice(0, 10);
        
        if (sortedIntents.length === 0) {
            intentsList.innerHTML = '<p style="color: #999;">No data yet</p>';
        } else {
            sortedIntents.forEach(([intent, count]) => {
                const item = document.createElement('div');
                item.className = 'intent-item';
                item.innerHTML = `
                    <span class="intent-name">${intent}</span>
                    <span class="intent-count">${count}</span>
                `;
                intentsList.appendChild(item);
            });
        }
        
    } catch (error) {
        console.error('Failed to load analytics:', error);
    }
}

// Load categories
async function loadCategories() {
    try {
        const response = await fetch('/api/categories');
        const data = await response.json();
        
        const categoriesList = document.getElementById('categoriesList');
        categoriesList.innerHTML = '';
        
        data.categories.forEach(category => {
            const badge = document.createElement('div');
            badge.className = 'category-badge';
            badge.textContent = category;
            categoriesList.appendChild(badge);
        });
        
    } catch (error) {
        console.error('Failed to load categories:', error);
    }
}

// Auto-refresh every 5 seconds
setInterval(loadAnalytics, 5000);

// Initial load
loadAnalytics();
loadCategories();
