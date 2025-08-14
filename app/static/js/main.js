document.addEventListener("DOMContentLoaded", function() {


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