// Log a message to the console
console.log("Main JS loaded successfully!");

// Simple interactive example
document.addEventListener('DOMContentLoaded', function() {
    const heading = document.querySelector('h1');
    if (heading) {
        heading.addEventListener('click', function() {
            alert("You clicked the heading!");
        });
    }
});
