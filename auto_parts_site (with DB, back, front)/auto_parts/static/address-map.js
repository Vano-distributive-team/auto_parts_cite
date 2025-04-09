let myMap;
let suggestView;
let marker;

// Инициализация карты при загрузке страницы
ymaps.ready(init);

function init() {
    // Создаем карту с центром в примерном центре России
    myMap = new ymaps.Map('map', {
        center: [55.76, 37.64],
        zoom: 10,
        controls: ['zoomControl', 'searchControl']
    });

    // Создаем элемент управления поиском
    let searchControl = new ymaps.control.SearchControl({
        options: {
            float: 'right',
            floatIndex: 100,
            noPlacemark: true
        }
    });
    myMap.controls.add(searchControl);

    // Инициализируем поисковые подсказки
    suggestView = new ymaps.SuggestView('address-search');
    
    // Обработчик выбора адреса из подсказок
    suggestView.events.add('select', function (e) {
        let selectedItem = e.get('item');
        geocodeAddress(selectedItem.value);
    });

    // Обработчик клика по карте
    myMap.events.add('click', function (e) {
        let coords = e.get('coords');
        reverseGeocode(coords);
    });
}

// Функция для геокодирования адреса
function geocodeAddress(address) {
    ymaps.geocode(address).then(function (res) {
        let firstGeoObject = res.geoObjects.get(0);
        
        if (firstGeoObject) {
            let coords = firstGeoObject.geometry.getCoordinates();
            updateMapAndAddress(firstGeoObject, coords);
        }
    });
}

// Функция для обратного геокодирования (координаты в адрес)
function reverseGeocode(coords) {
    ymaps.geocode(coords).then(function (res) {
        let firstGeoObject = res.geoObjects.get(0);
        
        if (firstGeoObject) {
            updateMapAndAddress(firstGeoObject, coords);
        }
    });
}

// Обновление карты и полей адреса
function updateMapAndAddress(geoObject, coords) {
    // Обновляем метку на карте
    if (marker) {
        myMap.geoObjects.remove(marker);
    }
    
    marker = new ymaps.Placemark(coords, {
        iconCaption: geoObject.getAddressLine()
    }, {
        preset: 'islands#redDotIconWithCaption',
        draggable: true
    });
    
    myMap.geoObjects.add(marker);
    myMap.setCenter(coords);
    
    // Получаем компоненты адреса
    let addressComponents = {
        country: geoObject.getCountry(),
        adminArea: geoObject.getAdministrativeAreas().join(', '),
        locality: geoObject.getLocalities().join(', '),
        thoroughfare: geoObject.getThoroughfare(),
        premise: geoObject.getPremise(),
        postalCode: geoObject.getPostalCode()
    };
    
    // Заполняем поля формы
    document.getElementById('address').value = [
        addressComponents.country,
        addressComponents.adminArea,
        addressComponents.locality,
        addressComponents.thoroughfare,
        addressComponents.premise
    ].filter(Boolean).join(', ');
    
    document.getElementById('postal_code').value = addressComponents.postalCode || '';

    // Обработчик перетаскивания метки
    marker.events.add('dragend', function (e) {
        let coords = marker.geometry.getCoordinates();
        reverseGeocode(coords);
    });
}

// Добавляем обработчик поиска адреса
document.getElementById('address-search').addEventListener('input', function(e) {
    let query = e.target.value;
    if (query.length > 3) {
        ymaps.geocode(query).then(function (res) {
            let firstGeoObject = res.geoObjects.get(0);
            if (firstGeoObject) {
                let coords = firstGeoObject.geometry.getCoordinates();
                updateMapAndAddress(firstGeoObject, coords);
            }
        });
    }
});