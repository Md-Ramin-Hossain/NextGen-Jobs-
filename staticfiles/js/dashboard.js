document.addEventListener('DOMContentLoaded', function () {

    /* =====================================
       NUMBER COUNT-UP ANIMATION
    ===================================== */

    const counters = document.querySelectorAll('.dashboard-counter');

    counters.forEach(function (counter) {

        const target = Number(counter.dataset.target) || 0;
        const duration = 1200;
        const startTime = performance.now();

        function updateCounter(currentTime) {

            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);

            const currentValue = Math.floor(target * progress);

            counter.textContent = currentValue.toLocaleString();

            if (progress < 1) {
                requestAnimationFrame(updateCounter);
            } else {
                counter.textContent = target.toLocaleString();
            }
        }

        requestAnimationFrame(updateCounter);

    });


    /* =====================================
       PROFILE COMPLETION ANIMATION
    ===================================== */

    const profileProgress = document.getElementById('profileProgress');

    if (profileProgress) {

        const progressValue = Number(profileProgress.dataset.progress) || 0;

        const finalProgress = Math.min(
            Math.max(progressValue, 0),
            100
        );

        profileProgress.style.width = '0%';

        requestAnimationFrame(function () {

            profileProgress.style.width = finalProgress + '%';

        });

    }


    /* =====================================
       CHART DEFAULT CONFIGURATION
    ===================================== */

    if (typeof Chart !== 'undefined') {

        Chart.defaults.font.family = 'Inter, Arial, sans-serif';

        Chart.defaults.plugins.legend.labels.usePointStyle = true;

    }


    /* =====================================
       APPLICATION STATUS DOUGHNUT CHART
       SEEKER DASHBOARD
    ===================================== */

    const statusCanvas = document.getElementById(
        'applicationStatusChart'
    );

    const statusDataContainer = document.getElementById(
        'applicationStatusData'
    );

    if (
        statusCanvas &&
        statusDataContainer &&
        typeof Chart !== 'undefined'
    ) {

        const statusItems = statusDataContainer.querySelectorAll('span');

        const statusLabels = [];
        const statusValues = [];

        statusItems.forEach(function (item) {

            statusLabels.push(item.dataset.label || 'Unknown');

            statusValues.push(
                Math.max(Number(item.dataset.value) || 0, 0)
            );

        });

        const totalApplications = statusValues.reduce(
            function (total, value) {
                return total + value;
            },
            0
        );

        if (statusLabels.length > 0) {

            new Chart(statusCanvas, {

                type: 'doughnut',

                data: {

                    labels: statusLabels,

                    datasets: [{

                        label: 'Applications',

                        data: statusValues,

                        backgroundColor: [
                            '#f59e0b',
                            '#2563eb',
                            '#9333ea',
                            '#dc2626',
                            '#16a36a'
                        ],

                        borderWidth: 3,

                        borderColor: '#ffffff',

                        hoverOffset: 10

                    }]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    cutout: '65%',

                    plugins: {

                        legend: {

                            position: 'bottom',

                            labels: {

                                padding: 18,

                                usePointStyle: true

                            }

                        },

                        tooltip: {

                            callbacks: {

                                label: function (context) {

                                    return context.label + ': ' +
                                        context.parsed +
                                        ' Applications';

                                }

                            }

                        }

                    }

                }

            });

        }

    }


    /* =====================================
       JOB-WISE APPLICANT BAR CHART
       RECRUITER DASHBOARD
    ===================================== */

    const applicantCanvas = document.getElementById(
        'applicantChart'
    );

    const jobDataContainer = document.getElementById(
        'jobChartData'
    );

    if (
        applicantCanvas &&
        jobDataContainer &&
        typeof Chart !== 'undefined'
    ) {

        const jobItems = jobDataContainer.querySelectorAll('span');

        const jobLabels = [];
        const applicantValues = [];

        jobItems.forEach(function (item) {

            jobLabels.push(item.dataset.label || 'Untitled Job');

            applicantValues.push(
                Math.max(Number(item.dataset.value) || 0, 0)
            );

        });

        if (jobLabels.length > 0) {

            new Chart(applicantCanvas, {

                type: 'bar',

                data: {

                    labels: jobLabels,

                    datasets: [{

                        label: 'Total Applicants',

                        data: applicantValues,

                        backgroundColor: '#16a36a',

                        borderRadius: 8,

                        maxBarThickness: 45

                    }]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    plugins: {

                        legend: {

                            display: false

                        },

                        tooltip: {

                            callbacks: {

                                label: function (context) {

                                    return 'Applicants: ' +
                                        context.parsed.y;

                                }

                            }

                        }

                    },

                    scales: {

                        y: {

                            beginAtZero: true,

                            ticks: {

                                precision: 0

                            }

                        },

                        x: {

                            grid: {

                                display: false

                            }

                        }

                    }

                }

            });

        }

    }

});
