
document.addEventListener('DOMContentLoaded', function () {

    const titleInput = document.getElementById('id_title');
    const categoryInput = document.getElementById('id_category');
    const salaryInput = document.getElementById('id_salary');
    const openingsInput = document.getElementById('id_number_of_openings');
    const deadlineInput = document.getElementById('id_deadline');

    const previewTitle = document.getElementById('previewTitle');
    const previewCategory = document.getElementById('previewCategory');
    const previewSalary = document.getElementById('previewSalary');
    const previewOpenings = document.getElementById('previewOpenings');
    const previewDeadline = document.getElementById('previewDeadline');

    // Job Title Preview
    if (titleInput) {
        titleInput.addEventListener('input', function () {
            previewTitle.textContent =
                this.value.trim() || 'Your Job Title';
        });
    }

    // Category Preview
    if (categoryInput) {
        categoryInput.addEventListener('change', function () {
            const selectedOption = this.options[this.selectedIndex];

            previewCategory.textContent =
                selectedOption && selectedOption.value
                    ? selectedOption.text
                    : 'Select a job category';
        });
    }

    // Salary Preview
    if (salaryInput) {
        salaryInput.addEventListener('input', function () {
            const value = this.value.trim();

            previewSalary.textContent = value
                ? '৳ ' + Number(value).toLocaleString('en-US') + ' / month'
                : 'Salary not specified';
        });
    }

    // Openings Preview
    if (openingsInput) {
        openingsInput.addEventListener('input', function () {
            const value = this.value.trim();

            previewOpenings.textContent = value
                ? value + (Number(value) === 1 ? ' Opening' : ' Openings')
                : 'Openings not specified';
        });
    }

    // Deadline Preview
    if (deadlineInput) {
        deadlineInput.addEventListener('change', function () {
            if (this.value) {
                const date = new Date(this.value + 'T00:00:00');

                previewDeadline.textContent =
                    'Deadline: ' + date.toLocaleDateString('en-GB');
            } else {
                previewDeadline.textContent = 'Deadline not specified';
            }
        });
    }

});
