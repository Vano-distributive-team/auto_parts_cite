document.addEventListener('DOMContentLoaded', function() {
    const profileButton = document.getElementById('profileButton');
    const profileDropdown = document.getElementById('profileDropdown');
    let isOpen = false;

    // Обработчик клика по кнопке профиля
    if (profileButton && profileDropdown) {
        profileButton.addEventListener('click', (e) => {
            e.stopPropagation(); // Предотвращаем всплытие события
            isOpen = !isOpen;
            
            if (isOpen) {
                profileDropdown.style.display = 'block';
                setTimeout(() => {
                    profileDropdown.style.opacity = '1';
                    profileDropdown.style.visibility = 'visible';
                }, 0);
            } else {
                profileDropdown.style.opacity = '0';
                profileDropdown.style.visibility = 'hidden';
                setTimeout(() => {
                    profileDropdown.style.display = 'none';
                }, 300);
            }
        });

        // Закрываем меню при клике вне его
        document.addEventListener('click', (e) => {
            if (!profileButton.contains(e.target) && !profileDropdown.contains(e.target) && isOpen) {
                isOpen = false;
                profileDropdown.style.opacity = '0';
                profileDropdown.style.visibility = 'hidden';
                setTimeout(() => {
                    profileDropdown.style.display = 'none';
                }, 300);
            }
        });
    }
});
