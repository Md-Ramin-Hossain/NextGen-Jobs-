
document.addEventListener("DOMContentLoaded", function () {

    const imageInput = document.querySelector(
        "#id_profile_image, #id_logo"
    );

    const previewImage = document.getElementById("previewImage");
    const previewPlaceholder = document.getElementById("previewPlaceholder");

    if (!imageInput || !previewImage || !previewPlaceholder) {
        return;
    }

    // Show image in preview
    function showPreview(imageUrl) {
        previewImage.src = imageUrl;
        previewImage.hidden = false;
        previewPlaceholder.hidden = true;
    }

    // Show default icon
    function showPlaceholder() {
        previewImage.hidden = true;
        previewImage.removeAttribute("src");
        previewPlaceholder.hidden = false;
    }

    // Find existing uploaded image URL
    const form = document.getElementById("profileUpdateForm");

    const existingImageLink = form.querySelector(
        'a[href*="/media/seeker_image/"], a[href*="/media/company_logo/"]'
    );

    if (existingImageLink) {
        showPreview(existingImageLink.href);
    } else {
        showPlaceholder();
    }

    // Preview newly selected image
    imageInput.addEventListener("change", function () {

        const file = this.files[0];

        if (!file) {
            return;
        }

        if (!file.type.startsWith("image/")) {
            alert("Please select a valid image file.");
            this.value = "";
            showPlaceholder();
            return;
        }

        const imageUrl = URL.createObjectURL(file);
        showPreview(imageUrl);
    });

});
