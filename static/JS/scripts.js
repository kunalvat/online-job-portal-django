document.addEventListener('DOMContentLoaded', () => {
    console.log("Job Portal loaded successfully!");

    // Example: Highlight job cards on hover
    const jobCards = document.querySelectorAll('li');
    jobCards.forEach(card => {
        card.addEventListener('mouseenter', () => {
            card.style.transform = 'scale(1.02)';
            card.style.transition = 'transform 0.2s ease-in-out';
        });
        card.addEventListener('mouseleave', () => {
            card.style.transform = 'scale(1)';
        });
    });
});
