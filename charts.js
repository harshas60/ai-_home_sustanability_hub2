// charts.js
// -----------------------------
// Render Energy & Water Trend Charts
// -----------------------------

document.addEventListener("DOMContentLoaded", function () {
    // Helper to create chart
    function createLineChart(ctxId, labels, dataSets, title) {
        const ctx = document.getElementById(ctxId).getContext("2d");
        new Chart(ctx, {
            type: "line",
            data: {
                labels: labels,
                datasets: dataSets
            },
            options: {
                responsive: true,
                plugins: {
                    title: {
                        display: true,
                        text: title,
                        font: { size: 18 }
                    },
                    legend: {
                        position: "top"
                    }
                },
                scales: {
                    x: {
                        title: { display: true, text: "Date" }
                    },
                    y: {
                        title: { display: true, text: "Usage" }
                    }
                }
            }
        });
    }

    // Example Data: replace with AJAX/fetch from API
    const energyLabels = ["2025-10-20", "2025-10-21", "2025-10-22"];
    const energyData = [
        {
            label: "Actual Usage",
            data: [5, 6, 4.5],
            borderColor: "rgba(75, 192, 192, 1)",
            backgroundColor: "rgba(75, 192, 192, 0.2)",
            fill: false
        },
        {
            label: "Predicted Usage",
            data: [5.2, 5.5, 4.8],
            borderColor: "rgba(255, 99, 132, 1)",
            backgroundColor: "rgba(255, 99, 132, 0.2)",
            fill: false
        }
    ];

    const waterLabels = ["2025-10-20", "2025-10-21", "2025-10-22"];
    const waterData = [
        {
            label: "Actual Usage",
            data: [300, 400, 350],
            borderColor: "rgba(54, 162, 235, 1)",
            backgroundColor: "rgba(54, 162, 235, 0.2)",
            fill: false
        },
        {
            label: "Predicted Usage",
            data: [320, 380, 360],
            borderColor: "rgba(255, 206, 86, 1)",
            backgroundColor: "rgba(255, 206, 86, 0.2)",
            fill: false
        }
    ];

    // Create charts
    createLineChart("energyChart", energyLabels, energyData, "Energy Usage Trends");
    createLineChart("waterChart", waterLabels, waterData, "Water Usage Trends");
});
