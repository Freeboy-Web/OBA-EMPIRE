
document.addEventListener("DOMContentLoaded", () => {

    // =====================================
    // VIDEO VIEWER
    // =====================================

    const viewer = document.getElementById("journalViewer");
    const video = document.getElementById("journalVideo");
    const closeButton = document.getElementById("journalViewerClose");

    const videoCards = document.querySelectorAll(".journal-card-image");

    const title = document.getElementById("viewerTitle");
    const category = document.getElementById("viewerCategory");
    const role = document.getElementById("viewerRole");
    const year = document.getElementById("viewerYear");

    function openViewer(card) {

        const source = card.dataset.video;

        if (!viewer || !video || !source) {
            console.error("Video viewer, video element or video source is missing.");
            return;
        }

        video.pause();
        video.src = source;
        video.load();

        title.textContent = card.dataset.title || "Selected Work";
        category.textContent = card.dataset.category || "OBA EMPIRE";
        role.textContent = card.dataset.role || "Production";
        year.textContent = card.dataset.year || "";

        viewer.classList.add("active");
        viewer.setAttribute("aria-hidden", "false");

        document.body.style.overflow = "hidden";

        video.play().catch(() => {
            console.warn("Click the video play control to start playback.");
        });
    }

    function closeViewer() {

        if (!viewer || !video) return;

        video.pause();
        video.removeAttribute("src");
        video.load();

        viewer.classList.remove("active");
        viewer.setAttribute("aria-hidden", "true");

        document.body.style.overflow = "";
    }

    videoCards.forEach(card => {
        card.addEventListener("click", () => openViewer(card));
    });

    if (closeButton) {
        closeButton.addEventListener("click", closeViewer);
    }

    if (viewer) {
        viewer.addEventListener("click", event => {
            if (event.target === viewer) closeViewer();
        });
    }

    document.addEventListener("keydown", event => {
        if (event.key === "Escape") closeViewer();
    });


    // =====================================
    // CATEGORY FILTERS
    // =====================================

    const filters = document.querySelectorAll(".journal-filter");
    const items = document.querySelectorAll(".journal-item");

    filters.forEach(filter => {

        filter.addEventListener("click", () => {

            const selected = filter.dataset.filter;

            filters.forEach(button => {
                button.classList.remove("active");
            });

            filter.classList.add("active");

            items.forEach(item => {

                const itemCategory = item.dataset.category;

                const shouldShow =
                    selected === "all" ||
                    itemCategory === selected;

                item.classList.toggle("hidden", !shouldShow);

            });

        });

    });

});
