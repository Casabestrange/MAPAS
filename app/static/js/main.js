document.addEventListener("DOMContentLoaded", function() {

    // --- CÓDIGO PARA LA ANIMACIÓN DE SCROLL ---
    const animatedSections = document.querySelectorAll('.slide-in-left, .slide-in-right');

    // Solo ejecuta el código de animación si hay secciones que animar
    if (animatedSections.length > 0) {
        const options = {
            root: null,
            rootMargin: '0px',
            threshold: 0.1
        };

        const observer = new IntersectionObserver(function(entries, observer) {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('is-visible');
                } else {
                    entry.target.classList.remove('is-visible');
                }
            });
        }, options);

        animatedSections.forEach(section => {
            observer.observe(section);
        });
    }


/// --- CÓDIGO JAVASCRIPT FINAL CON AUTOPLAY ---
const swiper = new Swiper('.testimonial-slider', {
    // Opciones que ya teníamos
    autoHeight: true,
    spaceBetween: 30,
    slidesPerView: 1,

    // Reactivamos el loop para que el autoplay sea infinito
    loop: true,

    // --- ¡AQUÍ ESTÁ LA MAGIA! ---
    // Añadimos el objeto de configuración para el autoplay
    autoplay: {
        delay: 3000, // Tiempo en milisegundos entre cada slide (3 segundos)
        disableOnInteraction: false, // El autoplay no se detiene si el usuario interactúa manualmente
    },

    // Paginación y breakpoints (sin cambios)
    pagination: {
        el: '.swiper-pagination',
        clickable: true,
    },
    breakpoints: {
        768: {
            slidesPerView: 2,
        },
        992: {
            slidesPerView: 3,
        },
    },
});
});