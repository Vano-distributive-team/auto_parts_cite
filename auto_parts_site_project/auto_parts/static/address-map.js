document.addEventListener('DOMContentLoaded', function() {
    // Координаты магазина (Архангельск, ул. Ильича, 52)
    const shopCoordinates = [64.541753, 40.575387];

    // Функция инициализации карты
    function init() {
        const map = new ymaps.Map('map', {
            center: shopCoordinates,
            zoom: 16,
            controls: ['zoomControl', 'fullscreenControl']
        });

        // Создаем метку на карте
        const placemark = new ymaps.Placemark(shopCoordinates, {
            balloonContent: 'Motuz Motors<br>ул. Ильича, 52',
            hintContent: 'Motuz Motors'
        }, {
            preset: 'islands#redAutoIcon'
        });

        // Добавляем метку на карту
        map.geoObjects.add(placemark);

        // Открываем балун при загрузке карты
        placemark.balloon.open();
    }

    // Инициализируем карту
    ymaps.ready(init);
});
