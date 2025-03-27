document.addEventListener('DOMContentLoaded', () => {
    let cart = JSON.parse(localStorage.getItem('cart')) || [];

    // Функция обновления корзины
    function updateCartDisplay() {
        const cartContent = document.getElementById('cart-content');
        const totalSumElement = document.getElementById('total-sum');
        let total = 0;

        cartContent.innerHTML = '';
        
        cart.forEach((item, index) => {
            total += item.price * item.quantity;
            
            const itemElement = document.createElement('div');
            itemElement.className = 'cart-item';
            itemElement.innerHTML = `
                <div>
                    <h4>${item.name}</h4>
                    <p>Цена: ${item.price} ₽</p>
                </div>
                <div>
                    <input type="number" 
                           value="${item.quantity}" 
                           min="1" 
                           class="quantity-input"
                           data-index="${index}">
                    <button class="btn remove-btn" data-index="${index}">Удалить</button>
                </div>
            `;
            cartContent.appendChild(itemElement);
        });

        totalSumElement.textContent = total;
    }

    // Обработчики событий
    document.querySelectorAll('.add-to-cart').forEach(button => {
        button.addEventListener('click', () => {
            const item = {
                id: button.dataset.id,
                name: button.dataset.name,
                price: parseInt(button.dataset.price),
                quantity: 1
            };
            
            const existingItem = cart.find(i => i.id === item.id);
            if (existingItem) {
                existingItem.quantity++;
            } else {
                cart.push(item);
            }
            
            localStorage.setItem('cart', JSON.stringify(cart));
            updateCartDisplay();
        });
    });

    document.addEventListener('click', (e) => {
        if (e.target.classList.contains('remove-btn')) {
            const index = e.target.dataset.index;
            cart.splice(index, 1);
            localStorage.setItem('cart', JSON.stringify(cart));
            updateCartDisplay();
        }
    });

    document.addEventListener('change', (e) => {
        if (e.target.classList.contains('quantity-input')) {
            const index = e.target.dataset.index;
            cart[index].quantity = parseInt(e.target.value);
            localStorage.setItem('cart', JSON.stringify(cart));
            updateCartDisplay();
        }
    });

    // Инициализация корзины
    updateCartDisplay();
});

//нужно еще ебануть обработчики событий для добавления, 
//удаления и изменения количества товаров, 
//а также обновление отображения корзины и общей суммы
//ну и еще всякой хуйни
//если мы js вообще будем подключат
//да - да, я пишу это тут и базово в 4 ночи, а закоммитить эту хуйню как еби коран читай баран мне запретили :))
//Я вообще не про js, слава богам за стаковер