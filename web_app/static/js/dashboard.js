async function renderDashboard() {
    const heatmapGrid = document.getElementById('heatmapGrid');
    const chartCanvas = document.getElementById('occupancyChart');

    try {
        const response = await fetch('http://localhost:8000/api/dashboard/');
        if (!response.ok) throw new Error('API indisponível');
        const data = await response.json();

        const heatmapData = data.heatmap || [];
        heatmapGrid.innerHTML = heatmapData.map(item => `
            <div class="heatmap-cell">
                <div class="heatmap-value" style="color: ${item.intensidade > 50 ? '#ffd700' : '#00d4ff'};">${item.intensidade}</div>
                <strong>${item.label}</strong>
            </div>
        `).join('');

        const labels = heatmapData.map(item => item.label);
        const values = heatmapData.map(item => item.intensidade);
        createBarChart(chartCanvas, labels, values, 'Ocupação', 'rgba(0, 212, 255, 0.75)');
    } catch (error) {
        heatmapGrid.innerHTML = '<div class="text-white">Erro ao carregar heatmap.</div>';
        showToast('API indisponível', 'warning');
    }
}

renderDashboard();
