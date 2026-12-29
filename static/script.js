
const titleInput = document.getElementById("title");
const startDate = document.getElementById("start_date");
const endDate = document.getElementById("end_date");

if (titleInput) {
    titleInput.addEventListener("input", function () {
        if (titleInput.value.trim() === "") {
            titleInput.setCustomValidity("Please enter a valid expense title.");
        } else {
            titleInput.setCustomValidity("");
        }
    });
}

function validateDateRange() {
    if (startDate.value && endDate.value &&
        startDate.value > endDate.value) {
        endDate.setCustomValidity("End date cannot be before the start date.");
    } else {
        endDate.setCustomValidity("");
    }
}

if (startDate && endDate) {
    startDate.addEventListener("input", validateDateRange);
    endDate.addEventListener("input", validateDateRange);

    validateDateRange();
}
