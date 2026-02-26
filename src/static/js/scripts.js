document.addEventListener('DOMContentLoaded', () => {
    const resources = ['wood', 'stone', 'gold'];

    // Update all resource counts from server in a single request
    function updateAllCounts() {
        fetch('/api/get-counts')
            .then(r => r.json())
            .then(data => {
                resources.forEach(resource => {
                    const span = document.getElementById(`${resource}-count`);
                    if (span && data[resource] !== undefined) {
                        span.textContent = data[resource];
                    }
                });
            })
            .catch(err => console.error('fetch error', err));
    }

    // Set up all resources
    resources.forEach(resource => {
        const button = document.getElementById(`get-${resource}`);
        
        // Handle button click
        button.addEventListener('click', () => {
            fetch(`/api/increment-${resource}`, { method: 'POST' })
                .then(r => r.json())
                .then(data => {
                    if (!data.success) {
                        console.error(`increment-${resource} failed`, data);
                    }
                })
                .catch(err => console.error('fetch error', err));
        });
    });

    // Fetch all resource counts every 100ms for smooth updates
    setInterval(updateAllCounts, 100);

});
