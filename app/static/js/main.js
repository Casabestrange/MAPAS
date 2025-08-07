document.addEventListener("DOMContentLoaded", function() {

    const sections = document.querySelectorAll('.fade-in-section');

    const options = {
        root: null,
        rootMargin: '0px',
        threshold: 0.1 
    };

    // El observador 
    const observer = new IntersectionObserver(function(entries, observer) {
        entries.forEach(entry => {
            // Si la sección está entrando en la pantalla...
            if (entry.isIntersecting) {
                // Añade la clase para activar la animación
                entry.target.classList.add('is-visible');
            } else {
                // Si la sección está saliendo de la pantalla, quita la clase
                // para que pueda volver a animarse la próxima vez.
                entry.target.classList.remove('is-visible');
            }
        });
    }, options);

    sections.forEach(section => {
        observer.observe(section);
    });

});