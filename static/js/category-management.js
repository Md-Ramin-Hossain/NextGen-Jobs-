
document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("categorySearch");
    const clearButton = document.getElementById("clearCategorySearch");
    const tableBody = document.getElementById("categoryTableBody");
    const sortSelect = document.getElementById("categorySort");

    if (!tableBody) {
        return;
    }

    const rows = Array.from(
        tableBody.querySelectorAll(".category-row")
    );

    const emptyState = document.getElementById("categoryEmptyState");


    // =====================================
    // SEARCH AND FILTER
    // =====================================

    function filterCategories() {

        const searchValue = searchInput
            ? searchInput.value.trim().toLowerCase()
            : "";

        let visibleCount = 0;

        rows.forEach(function (row) {

            const categoryName = row
                .querySelector("td:nth-child(2)")
                ?.textContent.trim().toLowerCase() || "";

            const matched = categoryName.includes(searchValue);

            row.style.display = matched ? "" : "none";

            if (matched) {
                visibleCount++;
            }

        });


        // EMPTY STATE
        if (emptyState) {

            emptyState.style.display =
                visibleCount === 0 ? "" : "none";

            const emptyMessage = emptyState.querySelector("h6");

            if (emptyMessage) {

                emptyMessage.textContent = searchValue
                    ? "No Matching Categories Found"
                    : "No Categories Found";

            }

        }


        // CLEAR BUTTON
        if (clearButton) {

            clearButton.classList.toggle(
                "show",
                searchValue.length > 0
            );

        }

    }


    // =====================================
    // SORT CATEGORIES
    // =====================================

    function sortCategories() {

        if (!sortSelect) {
            return;
        }

        const sortValue = sortSelect.value;

        const sortedRows = [...rows];

        sortedRows.sort(function (a, b) {

            const nameA = a
                .querySelector("td:nth-child(2)")
                .textContent.trim().toLowerCase();

            const nameB = b
                .querySelector("td:nth-child(2)")
                .textContent.trim().toLowerCase();

            const jobsA = parseInt(
                a.querySelector("td:nth-child(3)").textContent.trim(),
                10
            ) || 0;

            const jobsB = parseInt(
                b.querySelector("td:nth-child(3)").textContent.trim(),
                10
            ) || 0;


            switch (sortValue) {

                case "name_asc":
                    return nameA.localeCompare(nameB);

                case "name_desc":
                    return nameB.localeCompare(nameA);

                case "jobs_desc":
                    return jobsB - jobsA;

                case "jobs_asc":
                    return jobsA - jobsB;

                default:
                    return 0;

            }

        });


        sortedRows.forEach(function (row) {
            tableBody.appendChild(row);
        });


        filterCategories();

    }


    // =====================================
    // EVENT LISTENERS
    // =====================================

    if (searchInput) {

        searchInput.addEventListener(
            "input",
            filterCategories
        );

    }


    if (clearButton) {

        clearButton.addEventListener("click", function () {

            searchInput.value = "";

            filterCategories();

            searchInput.focus();

        });

    }


    if (sortSelect) {

        sortSelect.addEventListener(
            "change",
            sortCategories
        );

    }


});
