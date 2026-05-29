function createBarChart(context, labels, values, label, color) {
    return new Chart(context, {
        type: 'bar',
        data: {
            labels,
            datasets: [{
                label,
                data: values,
                backgroundColor: color,
                borderRadius: 12,
                borderSkipped: false,
            }],
        },
        options: {
            responsive: true,
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: 'rgba(10,10,15,0.95)',
                    titleColor: '#fff',
                    bodyColor: '#fff',
                },
            },
            scales: {
                x: { grid: { display: false }, ticks: { color: '#f0f0f0' } },
                y: { grid: { color: 'rgba(255,255,255,0.08)' }, ticks: { color: '#f0f0f0' } },
            },
        },
    });
}

function createLineChart(context, labels, values, label, color) {
    return new Chart(context, {
        type: 'line',
        data: {
            labels,
            datasets: [{
                label,
                data: values,
                borderColor: color,
                backgroundColor: 'rgba(0,212,255,0.16)',
                fill: true,
                tension: 0.35,
                pointRadius: 4,
                pointBackgroundColor: '#00d4ff',
            }],
        },
        options: {
            responsive: true,
            plugins: {
                legend: { display: false },
                tooltip: { backgroundColor: 'rgba(10,10,15,0.95)', titleColor: '#fff', bodyColor: '#fff' },
            },
            scales: {
                x: { grid: { display: false }, ticks: { color: '#f0f0f0' } },
                y: { grid: { color: 'rgba(255,255,255,0.08)' }, ticks: { color: '#f0f0f0' } },
            },
        },
    });
}

function createPieChart(context, labels, values, colors) {
    return new Chart(context, {
        type: 'doughnut',
        data: {
            labels,
            datasets: [{ data: values, backgroundColor: colors, hoverOffset: 8 }],
        },
        options: {
            responsive: true,
            plugins: {
                legend: { position: 'bottom', labels: { color: '#f0f0f0' } },
                tooltip: { backgroundColor: 'rgba(10,10,15,0.95)', titleColor: '#fff', bodyColor: '#fff' },
            },
        },
    });
}
