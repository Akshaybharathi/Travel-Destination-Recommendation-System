document.getElementById('recommendationForm').addEventListener('submit', function(e) {
    const button = this.querySelector('button[type="submit"]');
    button.innerHTML = '🔍 Finding destinations...';
    button.disabled = true;
});