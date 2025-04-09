// Функция для работы с корзиной
class Cart {
    constructor() {
        this.items = JSON.parse(localStorage.getItem('cart')) || [];
        this.updateCartDisplay();
        this.updateCartCounter();
        this.initEventListeners();
    }

    // Добавление товара в корзину
    addItem(id, name, price) {
        const existingItem = this.items.find(item => item.id === id);
        
        if (existingItem) {
            existingItem.quantity += 1;
        } else {
            this.items.push({
                id: id,
                name: name,
                price: parseFloat(price),
                quantity: 1
            });
        }
        
        this.saveCart();
        this.updateCartDisplay();
        this.updateCartCounter();
        this.showNotification('Товар добавлен в корзину');
    }

    // Удаление товара из корзины
    removeItem(id) {
        this.items = this.items.filter(item => item.id !== id);
        this.saveCart();
        this.updateCartDisplay();
        this.updateCartCounter();
    }

    // Обновление количества товара
    updateQuantity(id, quantity) {
        const item = this.items.find(item => item.id === id);
        if (item) {
            item.quantity = parseInt(quantity);
            if (item.quantity <= 0) {
                this.removeItem(id);
            } else {
                this.saveCart();
                this.updateCartDisplay();
                this.updateCartCounter();
            }
        }
    }

    // Обновление счетчика корзины
    updateCartCounter() {
        const counter = document.getElementById('cart-counter');
        if (counter) {
            const totalItems = this.items.reduce((sum, item) => sum + item.quantity, 0);
            counter.textContent = totalItems;
            counter.style.display = totalItems > 0 ? 'inline-block' : 'none';
        }
    }

    // Сохранение корзины в localStorage
    saveCart() {
        localStorage.setItem('cart', JSON.stringify(this.items));
    }

    // Подсчет общей суммы
    calculateTotal() {
        return this.items.reduce((total, item) => total + (item.price * item.quantity), 0);
    }

    // Показ уведомления
    showNotification(message) {
        const notification = document.createElement('div');
        notification.className = 'notification';
        notification.textContent = message;
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.remove();
        }, 3000);
    }

    // Обновление отображения корзины
    updateCartDisplay() {
        const cartItems = document.getElementById('cart-items');
        const totalPrice = document.getElementById('total-price');
        
        if (cartItems) {
            cartItems.innerHTML = '';
            
            if (this.items.length === 0) {
                cartItems.innerHTML = '<p class="empty-cart">Ваша корзина пуста</p>';
                if (document.getElementById('show-checkout-btn')) {
                    document.getElementById('show-checkout-btn').style.display = 'none';
                }
            } else {
                this.items.forEach(item => {
                    const itemElement = document.createElement('div');
                    itemElement.className = 'cart-item';
                    itemElement.innerHTML = `
                        <div class="cart-item-info">
                            <h3>${item.name}</h3>
                            <p>Цена: ${item.price} руб.</p>
                        </div>
                        <div class="cart-item-controls">
                            <input type="number" class="quantity-input" value="${item.quantity}" min="1" 
                                data-id="${item.id}">
                            <button class="remove-btn" data-id="${item.id}">Удалить</button>
                        </div>
                    `;
                    cartItems.appendChild(itemElement);
                });

                if (document.getElementById('show-checkout-btn')) {
                    document.getElementById('show-checkout-btn').style.display = 'block';
                }
            }

            if (totalPrice) {
                totalPrice.textContent = this.calculateTotal().toFixed(2);
            }
        }
    }

    // Обработка оформления заказа
    handleCheckout() {
        const orderForm = document.getElementById('order-form');
        if (!orderForm) return;

        orderForm.addEventListener('submit', (e) => {
            e.preventDefault();
            
            const formData = new FormData(orderForm);
            const orderData = {
                customerInfo: {
                    fullname: formData.get('fullname'),
                    phone: formData.get('phone'),
                    address: formData.get('address'),
                    postalCode: formData.get('postal_code'),
                    paymentMethod: formData.get('payment')
                },
                items: this.items,
                total: this.calculateTotal()
            };

            // Здесь можно добавить отправку заказа на сервер
            console.log('Заказ оформлен:', orderData);
            
            // Очищаем корзину
            this.items = [];
            this.saveCart();
            this.updateCartDisplay();
            this.updateCartCounter();
            
            // Скрываем форму и показываем сообщение об успехе
            document.getElementById('checkout-form').style.display = 'none';
            this.showNotification('Заказ успешно оформлен!');
        });
    }

    // Инициализация обработчиков событий
    initEventListeners() {
        // Обработчик для кнопки "Добавить в корзину"
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('add-to-cart-btn')) {
                const id = e.target.dataset.partId;
                const name = e.target.dataset.partName;
                const price = e.target.dataset.partPrice;
                this.addItem(id, name, price);
            }
        });

        // Обработчики для страницы корзины
        const cartItems = document.getElementById('cart-items');
        if (cartItems) {
            cartItems.addEventListener('click', (e) => {
                if (e.target.classList.contains('remove-btn')) {
                    const id = e.target.dataset.id;
                    this.removeItem(id);
                }
            });

            cartItems.addEventListener('change', (e) => {
                if (e.target.classList.contains('quantity-input')) {
                    const id = e.target.dataset.id;
                    const quantity = e.target.value;
                    this.updateQuantity(id, quantity);
                }
            });
        }

        // Обработчики для формы оформления заказа
        const showCheckoutBtn = document.getElementById('show-checkout-btn');
        const checkoutForm = document.getElementById('checkout-form');
        const cancelOrderBtn = document.querySelector('.cancel-order');

        if (showCheckoutBtn && checkoutForm) {
            showCheckoutBtn.addEventListener('click', () => {
                checkoutForm.style.display = 'block';
            });
        }

        if (cancelOrderBtn) {
            cancelOrderBtn.addEventListener('click', () => {
                checkoutForm.style.display = 'none';
            });
        }

        // Инициализация обработчика формы заказа
        this.handleCheckout();
    }
}

// Инициализация корзины при загрузке страницы
document.addEventListener('DOMContentLoaded', () => {
    window.cart = new Cart();
});