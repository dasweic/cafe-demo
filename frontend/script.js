// =====================================
// MOBILE NAVIGATION
// =====================================

const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");

if (menuToggle && navLinks) {
    menuToggle.addEventListener("click", () => {
        navLinks.classList.toggle("active");
    });
}


// =====================================
// FOOTER YEAR
// =====================================

const currentYear = document.getElementById("currentYear");

if (currentYear) {
    currentYear.textContent = new Date().getFullYear();
}


// =====================================
// FETCH DISHES FROM BACKEND
// =====================================

const menuGrid = document.getElementById("menuGrid");
const loadingMessage = document.getElementById("loadingMessage");
const noResults = document.getElementById("noResults");

if (menuGrid) {

    async function loadDishes() {

        try {

            const response = await fetch(
                "http://127.0.0.1:5000/api/dishes"
            );

            if (!response.ok) {
                throw new Error("Unable to fetch dishes.");
            }

            const data = await response.json();

            if (data.status !== "success") {
                throw new Error("Invalid backend response.");
            }

            // Remove loading message
            if (loadingMessage) {
                loadingMessage.remove();
            }

            // Clear existing content
            menuGrid.innerHTML = "";

            // Create dish cards
            data.dishes.forEach((dish) => {

                const card = document.createElement("div");

                card.className = "menu-card";
                card.dataset.category = dish.category;

                const image = document.createElement("img");

                image.className = "menu-card-image";
                image.src = dish.image;
                image.alt = dish.name;
                image.loading = "lazy";

                const content = document.createElement("div");

                content.className = "menu-card-content";

                const category = document.createElement("span");

                category.className = "category-tag";
                category.textContent = dish.category.replace("-", " ");

                const title = document.createElement("h3");

                title.className = "menu-card-title";
                title.textContent = dish.name;

                const description = document.createElement("p");

                description.textContent = dish.description;

                const price = document.createElement("strong");

                price.textContent = "₹" + dish.price;

                // Add elements to card
                content.appendChild(category);
                content.appendChild(title);
                content.appendChild(description);
                content.appendChild(price);

                card.appendChild(image);
                card.appendChild(content);

                menuGrid.appendChild(card);

            });

            // Enable category filters after loading
            applyFilters();

        } catch (error) {

            console.error("Backend Error:", error);

            if (loadingMessage) {
                loadingMessage.textContent =
                    "Unable to load dishes. Please check if the backend is running.";
            } else {
                menuGrid.textContent =
                    "Unable to load dishes. Please check if the backend is running.";
            }

        }

    }

    loadDishes();

}


// =====================================
// CATEGORY FILTERS
// =====================================

function applyFilters() {

    const filterButtons = document.querySelectorAll(".filter-btn");

    filterButtons.forEach((button) => {

        button.addEventListener("click", () => {

            // Active button
            filterButtons.forEach((btn) => {
                btn.classList.remove("active");
            });

            button.classList.add("active");

            const selectedCategory = button.dataset.filter;

            const cards = document.querySelectorAll(".menu-card");

            let visibleCount = 0;

            cards.forEach((card) => {

                const cardCategory = card.dataset.category;

                if (
                    selectedCategory === "all" ||
                    selectedCategory === cardCategory
                ) {

                    card.classList.remove("hide");
                    visibleCount++;

                } else {

                    card.classList.add("hide");

                }

            });

            // Show message if no dishes match
            if (noResults) {

                noResults.style.display =
                    visibleCount === 0 ? "block" : "none";

            }

        });

    });

}