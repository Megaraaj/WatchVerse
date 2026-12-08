console.log("WatchVerse JS Loaded");

// Product card click effect
document.addEventListener("DOMContentLoaded", function() {
    let cards = document.querySelectorAll(".card");

    cards.forEach(card => {
        card.addEventListener("click", function() {
            this.style.border = "2px solid orange";
        });
    });
});