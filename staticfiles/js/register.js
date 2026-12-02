
document.addEventListener('DOMContentLoaded', function () {

    // =====================================
    // ELEMENTS
    // =====================================

    const accountSelection = document.getElementById(
        'account-selection'
    );

    const registrationForm = document.getElementById(
        'registration-form'
    );

    const backButton = document.getElementById(
        'back-button'
    );

    const subtitle = document.getElementById(
        'register-subtitle'
    );

    const selectedAccountText = document.getElementById(
        'selected-account-text'
    );

    const cards = document.querySelectorAll(
        '.account-card'
    );

    const userTypeSelect = document.querySelector(
        'select[name="user_type"]'
    );


    // =====================================
    // SHOW REGISTRATION FORM
    // =====================================

    function showRegistrationForm(selectedType) {

        // Update selected card
        cards.forEach(function (card) {

            const radio = card.querySelector(
                'input[type="radio"]'
            );

            card.classList.toggle(
                'selected',
                radio.value === selectedType
            );

            radio.checked = radio.value === selectedType;

        });


        // Set Django User Type
        if (userTypeSelect) {
            userTypeSelect.value = selectedType;
        }


        // Update Account Text
        if (selectedType === 'Seeker') {

            selectedAccountText.textContent =
                'You are registering as a Job Seeker.';

        } else {

            selectedAccountText.textContent =
                'You are registering as a Recruiter.';

        }


        // Hide Selection Cards
        accountSelection.style.display = 'none';


        // Show Registration Form
        registrationForm.classList.add('show');


        // Update Subtitle
        subtitle.textContent =
            'Complete your account information';


        // Scroll to Form
        registrationForm.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });

    }


    // =====================================
    // ACCOUNT CARD CLICK
    // =====================================

    cards.forEach(function (card) {

        card.addEventListener('click', function () {

            const radio = card.querySelector(
                'input[type="radio"]'
            );

            const selectedType = radio.value;

            showRegistrationForm(selectedType);

        });

    });


    // =====================================
    // BACK BUTTON
    // =====================================

    backButton.addEventListener('click', function () {

        // Hide Registration Form
        registrationForm.classList.remove('show');


        // Show Account Selection
        accountSelection.style.display = 'block';


        // Reset Cards
        cards.forEach(function (card) {

            card.classList.remove('selected');

            const radio = card.querySelector(
                'input[type="radio"]'
            );

            radio.checked = false;

        });


        // Reset Django User Type
        if (userTypeSelect) {
            userTypeSelect.value = '';
        }


        // Reset Subtitle
        subtitle.textContent =
            'Join NextGen Jobs and take the next step in your career.';


        // Scroll to Selection
        accountSelection.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });

    });


    // =====================================
    // FORM VALIDATION ERROR HANDLING
    // =====================================

    const formHasErrors =
        document.querySelector(
            '.professional-form .invalid-feedback, ' +
            '.professional-form .alert-danger, ' +
            '.professional-form .errorlist'
        );

    if (formHasErrors && userTypeSelect && userTypeSelect.value) {

        showRegistrationForm(userTypeSelect.value);

    }

});
