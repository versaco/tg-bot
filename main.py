import urllib.request
import urllib.parse
import json
import time
import sqlite3
import datetime
import random
import string
import os
import csv

# ========== БАЗОВАЯ СТРУКТУРА БОТА ==========
# ========== КОНСТАНТЫ СТАТУСОВ И НАСТРОЕК ==========

# 🔥 Статусы товаров
AVAILABLE = "🟢 В НАЛИЧИИ"
SOLD_OUT = "🔴 НЕТ В НАЛИЧИИ"
LIMITED = "🟡 МАЛО ОСТАЛОСЬ"
PREORDER = "🔵 ПРЕДЗАКАЗ"

STATUS_CHOICES = {
    'available': AVAILABLE,
    'sold_out': SOLD_OUT,
    'limited': LIMITED,
    'preorder': PREORDER
}
# ========== СИСТЕМА ЯЗЫКОВ ==========

LANGUAGES = {
    'ru': {'flag': '🇷🇺', 'name': 'Русский', 'code': 'ru'},
    'en': {'flag': '🇺🇸', 'name': 'English', 'code': 'en'},
    'es': {'flag': '🇪🇸', 'name': 'Español', 'code': 'es'},
    'de': {'flag': '🇩🇪', 'name': 'Deutsch', 'code': 'de'},
    'fr': {'flag': '🇫🇷', 'name': 'Français', 'code': 'fr'},
    'zh': {'flag': '🇨🇳', 'name': '中文', 'code': 'zh'},
    'ar': {'flag': '🇸🇦', 'name': 'العربية', 'code': 'ar'}
}

DEFAULT_LANGUAGE = 'ru'

# Тексты на разных языках
TEXTS = {
    'ru': {
        'main_menu': '🎮 <b>МАГАЗИН ЦИФРОВЫХ ТОВАРОВ</b>\n\nГлавное меню',
        'catalog': '🏪 <b>КАТАЛОГ ТОВАРОВ</b>',
        'balance': '💰 <b>ВАШ БАЛАНС</b>',
        'personal_account': '👤 <b>ЛИЧНЫЙ КАБИНЕТ</b>',
        'my_orders': '📦 <b>МОИ ЗАКАЗЫ</b>',
        'favorites': '⭐ <b>ИЗБРАННОЕ</b>',
        'referrals': '👥 <b>РЕФЕРАЛЬНАЯ СИСТЕМА</b>',
        'support': '👨‍💻 <b>ПОДДЕРЖКА</b>',
        'language': '🌐 <b>ВЫБОР ЯЗЫКА</b>',
        'back': '« Назад',
        'continue_shopping': '🛍️ Продолжить покупки',
        'add_to_cart': '🛒 В корзину',
        'buy_now': '💳 Купить сейчас',
        'add_to_favorites': '⭐ В избранное',
        'remove_from_favorites': '❌ Удалить из избранного',
        'currency': '💱 Валюта',
        'language_changed': '✅ Язык изменен на Русский'
    },
    'en': {
        'main_menu': '🎮 <b>DIGITAL GOODS STORE</b>\n\nMain menu',
        'catalog': '🏪 <b>PRODUCT CATALOG</b>',
        'balance': '💰 <b>YOUR BALANCE</b>',
        'personal_account': '👤 <b>PERSONAL ACCOUNT</b>',
        'my_orders': '📦 <b>MY ORDERS</b>',
        'favorites': '⭐ <b>FAVORITES</b>',
        'referrals': '👥 <b>REFERRAL SYSTEM</b>',
        'support': '👨‍💻 <b>SUPPORT</b>',
        'language': '🌐 <b>LANGUAGE SELECTION</b>',
        'back': '« Back',
        'continue_shopping': '🛍️ Continue shopping',
        'add_to_cart': '🛒 Add to cart',
        'buy_now': '💳 Buy now',
        'add_to_favorites': '⭐ Add to favorites',
        'remove_from_favorites': '❌ Remove from favorites',
        'currency': '💱 Currency',
        'language_changed': '✅ Language changed to English'
    },
    'es': {
        'main_menu': '🎮 <b>TIENDA DE PRODUCTOS DIGITALES</b>\n\nMenú principal',
        'catalog': '🏪 <b>CATÁLOGO DE PRODUCTOS</b>',
        'balance': '💰 <b>SALDO</b>',
        'personal_account': '👤 <b>CUENTA PERSONAL</b>',
        'my_orders': '📦 <b>MIS PEDIDOS</b>',
        'favorites': '⭐ <b>FAVORITOS</b>',
        'referrals': '👥 <b>SISTEMA DE REFERIDOS</b>',
        'support': '👨‍💻 <b>SOPORTE</b>',
        'language': '🌐 <b>SELECCIÓN DE IDIOMA</b>',
        'back': '« Atrás',
        'continue_shopping': '🛍️ Continuar comprando',
        'add_to_cart': '🛒 Añadir al carrito',
        'buy_now': '💳 Comprar ahora',
        'add_to_favorites': '⭐ Añadir a favoritos',
        'remove_from_favorites': '❌ Eliminar de favoritos',
        'currency': '💱 Moneda',
        'language_changed': '✅ Idioma cambiado a Español'
    }
    # Добавьте другие языки по необходимости
}
# 💎 Преимущества магазина
BENEFITS = [
    "⚡️ МГНОВЕННАЯ ДОСТАВКА",
    "🔒 БЕЗОПАСНАЯ ОПЛАТА",
    "🛡 ГАРАНТИЯ КАЧЕСТВА",
    "👨‍💻 ПОДДЕРЖКА 24/7",
    "✅ ОФИЦИАЛЬНЫЙ ТОВАР",
    "💰 ЛУЧШАЯ ЦЕНА"
]

# ⭐️ Рейтинги
RATINGS = {
    "excellent": "⭐️⭐️⭐️⭐️⭐️ (4.9/5)",
    "good": "⭐️⭐️⭐️⭐️☆ (4.5/5)",
    "average": "⭐️⭐️⭐️☆☆ (3.8/5)"
}

# 📦 Статистика магазина
ORDERS_COUNT = "📦 1500+ завершенных заказов"
HAPPY_CLIENTS = "😊 1200+ довольных клиентов"
SUCCESS_RATE = "🎯 99% успешных сделок"

# 🏪 Категории товаров
CATEGORIES = {
    'steam': '💰 Steam',
    'games': '🎮 Игры',
    'cards': '💳 Подарочные карты',
    'subscriptions': '📱 Подписки'
}

# 💱 СИСТЕМА ВАЛЮТ
CURRENCIES = {
    'RUB': {'symbol': '₽', 'name': 'Рубли', 'rate': 1.0},
    'USD': {'symbol': '$', 'name': 'Доллары', 'rate': 0.011},
    'EUR': {'symbol': '€', 'name': 'Евро', 'rate': 0.010},
    'KZT': {'symbol': '₸', 'name': 'Тенге', 'rate': 5.0}
}

DEFAULT_CURRENCY = 'RUB'


class TelegramBot:
    def __init__(self, token):
        self.token = token
        self.base_url = f"https://api.telegram.org/bot{token}/"
        self.last_update_id = 0
        self.user_states = {}
        self.last_start_time = {}

    def make_request(self, method, data=None):
        url = self.base_url + method
        headers = {'Content-Type': 'application/json'}
        try:
            if data:
                # Для методов, которые требуют POST-запрос
                request_data = json.dumps(data).encode('utf-8')
                request = urllib.request.Request(url, data=request_data, headers=headers, method='POST')
            else:
                # Для методов с GET-запросом
                request = urllib.request.Request(url)

            with urllib.request.urlopen(request, timeout=60) as response:
                result = json.loads(response.read().decode())
                if not result.get('ok'):
                    print(f"API Error: {result}")
                return result
        except urllib.error.HTTPError as e:
            error_body = e.read().decode()
            print(f"HTTP Error {e.code}: {error_body}")
            return None
        except Exception as e:
            print(f"Ошибка запроса: {e}")
            return None

    def get_updates(self):
        params = {"offset": self.last_update_id + 1, "timeout": 30}
        result = self.make_request("getUpdates", params)
        return result.get("result", []) if result else []

    def send_message(self, chat_id, text, reply_markup=None):
        # Очищаем текст
        text = self.clean_text(text)
        data = {
            "chat_id": chat_id,
            "text": text,
            "parse_mode": "HTML"
        }
        if reply_markup:
            data["reply_markup"] = reply_markup
        return self.make_request("sendMessage", data)

    def edit_message_text(self, chat_id, message_id, text, reply_markup=None):
        # Очищаем текст от лишних пробелов и переносов
        text = self.clean_text(text)

        data = {
            "chat_id": chat_id,
            "message_id": message_id,
            "text": text,
            "parse_mode": "HTML"
        }
        if reply_markup:
            data["reply_markup"] = reply_markup
        return self.make_request("editMessageText", data)

    def answer_callback_query(self, callback_query_id, text=None, show_alert=False):
        data = {
            "callback_query_id": callback_query_id,
            "show_alert": show_alert
        }
        if text:
            data["text"] = text
        return self.make_request("answerCallbackQuery", data)

    def clean_text(self, text):
        """Очищает текст от лишних пробелов и форматирует для URL"""
        if not text:
            return ""
        # Заменяем множественные переносы на одинарные
        text = text.replace('\n\n\n', '\n\n')
        # Убираем лишние пробелы в начале строк
        lines = [line.strip() for line in text.split('\n')]
        # Убираем пустые строки в начале и конце
        while lines and not lines[0].strip():
            lines.pop(0)
        while lines and not lines[-1].strip():
            lines.pop()
        return '\n'.join(lines)




# ========== СИСТЕМА БАЗЫ ДАННЫХ С ВАЛЮТОЙ ==========

class DatabaseManager:
    def __init__(self):
        self.conn = sqlite3.connect('shop_bot.db', check_same_thread=False)
        self.create_tables()
        self.upgrade_database()

    def upgrade_database(self):
        """Добавляет недостающие колонки в существующие таблицы"""
        try:
            # Проверяем есть ли колонка steam_id в payments
            cursor = self.conn.execute("PRAGMA table_info(payments)")
            columns = [column[1] for column in cursor.fetchall()]

            if 'steam_id' not in columns:
                print("🔄 Добавляем колонку steam_id в таблицу payments...")
                self.conn.execute('ALTER TABLE payments ADD COLUMN steam_id TEXT')

            if 'is_deposit' not in columns:
                print("🔄 Добавляем колонку is_deposit в таблицу payments...")
                self.conn.execute('ALTER TABLE payments ADD COLUMN is_deposit BOOLEAN DEFAULT 0')

            # Добавляем колонку валюты для пользователей
            cursor = self.conn.execute("PRAGMA table_info(users)")
            user_columns = [column[1] for column in cursor.fetchall()]

            if 'currency' not in user_columns:
                print("🔄 Добавляем колонку currency в таблицу users...")
                self.conn.execute('ALTER TABLE users ADD COLUMN currency TEXT DEFAULT "RUB"')

            self.conn.commit()
            print("✅ База данных обновена")

        except Exception as e:
            print(f"❌ Ошибка обновления базы: {e}")
            # Добавляем колонку языка для пользователей
            cursor = self.conn.execute("PRAGMA table_info(users)")
            user_columns = [column[1] for column in cursor.fetchall()]

            if 'language' not in user_columns:
                print("🔄 Добавляем колонку language в таблицу users...")
                self.conn.execute('ALTER TABLE users ADD COLUMN language TEXT DEFAULT "ru"')

            self.conn.commit()
            print("✅ База данных обновена")

    def update_user_language(self, user_id, language):
        """Обновляет язык пользователя"""
        try:
            self.conn.execute(
                'UPDATE users SET language = ? WHERE user_id = ?',
                (language, user_id)
            )
            self.conn.commit()
            print(f"✅ Язык пользователя {user_id} обновлен на: {language}")
            return True
        except Exception as e:
            print(f"❌ Ошибка обновления языка: {e}")
            return False

    def get_user_language(self, user_id):
        """Получает язык пользователя"""
        cursor = self.conn.execute('SELECT language FROM users WHERE user_id = ?', (user_id,))
        result = cursor.fetchone()
        return result[0] if result else DEFAULT_LANGUAGE


    def update_user_currency(self, user_id, currency):
        """Обновляет валюту пользователя"""
        try:
            self.conn.execute(
                'UPDATE users SET currency = ? WHERE user_id = ?',
                (currency, user_id)
            )
            self.conn.commit()
            print(f"✅ Валюта пользователя {user_id} обновлена на: {currency}")
            return True
        except Exception as e:
            print(f"❌ Ошибка обновления валюты: {e}")
            return False

    def get_user_currency(self, user_id):
        """Получает валюту пользователя"""
        cursor = self.conn.execute('SELECT currency FROM users WHERE user_id = ?', (user_id,))
        result = cursor.fetchone()
        return result[0] if result else DEFAULT_CURRENCY

    def update_product_status(self, product_id, status):
        """Обновляет статус товара"""
        try:
            self.conn.execute(
                'UPDATE products SET status = ?, updated_at = ? WHERE product_id = ?',
                (status, datetime.datetime.now().isoformat(), product_id)
            )
            self.conn.commit()
            print(f"✅ Статус товара {product_id} обновлен на: {status}")
            return True
        except Exception as e:
            print(f"❌ Ошибка обновления статуса товара: {e}")
            return False

    def update_product_name(self, product_id, name):
        """Обновляет название товара"""
        try:
            self.conn.execute(
                'UPDATE products SET name = ?, updated_at = ? WHERE product_id = ?',
                (name, datetime.datetime.now().isoformat(), product_id)
            )
            self.conn.commit()
            return True
        except Exception as e:
            print(f"❌ Ошибка обновления названия товара: {e}")
            return False

    def update_product_price(self, product_id, price):
        """Обновляет цену товара"""
        try:
            self.conn.execute(
                'UPDATE products SET price = ?, updated_at = ? WHERE product_id = ?',
                (price, datetime.datetime.now().isoformat(), product_id)
            )
            self.conn.commit()
            return True
        except Exception as e:
            print(f"❌ Ошибка обновления цены товара: {e}")
            return False

    def update_product_description(self, product_id, description):
        """Обновляет описание товара"""
        try:
            self.conn.execute(
                'UPDATE products SET description = ?, updated_at = ? WHERE product_id = ?',
                (description, datetime.datetime.now().isoformat(), product_id)
            )
            self.conn.commit()
            return True
        except Exception as e:
            print(f"❌ Ошибка обновления описания товара: {e}")
            return False

    def update_product_stock(self, product_id, stock):
        """Обновляет количество товара"""
        try:
            # Автоматически обновляем статус в зависимости от количества
            status = AVAILABLE
            if stock == 0:
                status = SOLD_OUT
            elif stock <= 5:
                status = LIMITED

            self.conn.execute(
                'UPDATE products SET stock = ?, status = ?, updated_at = ? WHERE product_id = ?',
                (stock, status, datetime.datetime.now().isoformat(), product_id)
            )
            self.conn.commit()
            print(f"✅ Количество товара {product_id} обновлено на: {stock}")
            return True
        except Exception as e:
            print(f"❌ Ошибка обновления количества товара: {e}")
            return False

    def get_all_products_for_admin(self):
        """Получает все товары для админ-панели"""
        cursor = self.conn.execute('SELECT * FROM products ORDER BY category, name')
        return cursor.fetchall()

    def create_tables(self):
        # Пользователи
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                balance INTEGER DEFAULT 0,
                total_spent INTEGER DEFAULT 0,
                ref_code TEXT UNIQUE,
                referred_by INTEGER,
                registration_date TEXT,
                language TEXT DEFAULT 'ru',
                loyalty_points INTEGER DEFAULT 0,
                currency TEXT DEFAULT 'RUB'
            )
        ''')

        # Товары
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS products (
                product_id TEXT PRIMARY KEY,
                name TEXT,
                description TEXT,
                price INTEGER,
                category TEXT,
                status TEXT DEFAULT '🟢 В НАЛИЧИИ',
                stock INTEGER,
                delivery_time TEXT,
                is_active BOOLEAN DEFAULT 1,
                rating TEXT DEFAULT '⭐️⭐️⭐️⭐️⭐️ (4.9/5)',
                created_at TEXT,
                updated_at TEXT
            )
        ''')

        # Заказы
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                order_id TEXT PRIMARY KEY,
                user_id INTEGER,
                total_amount INTEGER,
                status TEXT DEFAULT 'pending',
                created_at TEXT,
                completed_at TEXT
            )
        ''')

        # Элементы заказа
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS order_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id TEXT,
                product_id TEXT,
                quantity INTEGER,
                price INTEGER
            )
        ''')

        # Корзина
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS cart (
                user_id INTEGER,
                product_id TEXT,
                quantity INTEGER,
                added_at TEXT,
                PRIMARY KEY (user_id, product_id)
            )
        ''')

        # Платежи
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS payments (
                payment_id TEXT PRIMARY KEY,
                user_id INTEGER,
                order_id TEXT,
                amount INTEGER,
                method TEXT,
                status TEXT DEFAULT 'pending',
                steam_id TEXT,
                created_at TEXT,
                completed_at TEXT,
                is_deposit BOOLEAN DEFAULT 0
            )
        ''')

        # Выданные товары
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS delivered_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id TEXT,
                product_id TEXT,
                delivery_data TEXT,
                delivered_at TEXT
            )
        ''')

        # Администраторы
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS admins (
                user_id INTEGER PRIMARY KEY
            )
        ''')

        # Избранное
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS favorites (
                user_id INTEGER,
                product_id TEXT,
                added_at TEXT,
                PRIMARY KEY (user_id, product_id)
            )
        ''')

        # Промо-коды и подарки
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS promo_codes (
                code TEXT PRIMARY KEY,
                gift_type TEXT, -- 'balance', 'product', 'discount'
                gift_value INTEGER, -- сумма баланса или product_id
                discount_percent INTEGER, -- процент скидки
                usage_limit INTEGER, -- лимит использований
                used_count INTEGER DEFAULT 0, -- сколько раз использован
                expires_at TEXT, -- дата истечения
                created_by INTEGER, -- кто создал
                created_at TEXT,
                is_active BOOLEAN DEFAULT 1
            )
        ''')

        # Использованные промо-коды
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS used_promo_codes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                promo_code TEXT,
                used_at TEXT,
                gift_received TEXT -- что получил пользователь
            )
        ''')

        self.conn.commit()

    def create_promo_code(self, code, gift_type, gift_value, discount_percent, usage_limit, expires_at, created_by):
        """Создает новый промо-код"""
        try:
            self.conn.execute('''
                INSERT INTO promo_codes 
                (code, gift_type, gift_value, discount_percent, usage_limit, expires_at, created_by, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (code, gift_type, gift_value, discount_percent, usage_limit, expires_at, created_by,
                  datetime.datetime.now().isoformat()))
            self.conn.commit()
            print(f"✅ Промо-код создан: {code}")
            return True
        except Exception as e:
            print(f"❌ Ошибка создания промо-кода: {e}")
            return False

    def get_promo_code(self, code):
        """Получает информацию о промо-коде"""
        cursor = self.conn.execute('SELECT * FROM promo_codes WHERE code = ? AND is_active = 1', (code,))
        row = cursor.fetchone()
        if row:
            return {
                'code': row[0],
                'gift_type': row[1],
                'gift_value': row[2],
                'discount_percent': row[3],
                'usage_limit': row[4],
                'used_count': row[5],
                'expires_at': row[6],
                'created_by': row[7],
                'created_at': row[8],
                'is_active': row[9]
            }
        return None

    def use_promo_code(self, user_id, code, gift_received):
        """Отмечает промо-код как использованный"""
        try:
            # Добавляем в использованные
            self.conn.execute('''
                INSERT INTO used_promo_codes (user_id, promo_code, used_at, gift_received)
                VALUES (?, ?, ?, ?)
            ''', (user_id, code, datetime.datetime.now().isoformat(), gift_received))

            # Увеличиваем счетчик использований
            self.conn.execute('''
                UPDATE promo_codes SET used_count = used_count + 1 WHERE code = ?
            ''', (code,))

            self.conn.commit()
            return True
        except Exception as e:
            print(f"❌ Ошибка использования промо-кода: {e}")
            return False

    def get_user_used_promo_codes(self, user_id):
        """Получает промо-коды использованные пользователем"""
        cursor = self.conn.execute('''
            SELECT * FROM used_promo_codes WHERE user_id = ? ORDER BY used_at DESC
        ''', (user_id,))
        return cursor.fetchall()

    def get_all_promo_codes(self):
        """Получает все промо-коды для админ-панели"""
        cursor = self.conn.execute('SELECT * FROM promo_codes ORDER BY created_at DESC')
        return cursor.fetchall()

    def deactivate_promo_code(self, code):
        """Деактивирует промо-код"""
        try:
            self.conn.execute('UPDATE promo_codes SET is_active = 0 WHERE code = ?', (code,))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"❌ Ошибка деактивации промо-кода: {e}")
            return False

    def get_user(self, user_id):
        cursor = self.conn.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
        row = cursor.fetchone()
        if row:
            return {
                'user_id': row[0],
                'username': row[1],
                'first_name': row[2],
                'balance': row[3],
                'total_spent': row[4],
                'ref_code': row[5],
                'referred_by': row[6],
                'registration_date': row[7],
                'language': row[8],
                'loyalty_points': row[9],
                'currency': row[10] if len(row) > 10 else DEFAULT_CURRENCY
            }
        return None

    def create_user(self, user_id, username, first_name, referred_by=None):
        ref_code = self.generate_ref_code()

        # Определяем язык по умолчанию на основе имени или других факторов
        default_language = self.detect_user_language(first_name)

        self.conn.execute(
            'INSERT OR IGNORE INTO users (user_id, username, first_name, ref_code, referred_by, registration_date, currency, language) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
            (user_id, username, first_name, ref_code, referred_by, datetime.datetime.now().isoformat(),
             DEFAULT_CURRENCY, default_language)
        )
        self.conn.commit()
        return ref_code

    def detect_user_language(self, first_name):
        """Определяет язык пользователя на основе имени"""
        # Простая эвристика - можно улучшить
        cyrillic_chars = any('\u0400' <= char <= '\u04FF' for char in first_name)
        if cyrillic_chars:
            return 'ru'
        else:
            return 'en'

    def update_balance(self, user_id, amount):
        self.conn.execute(
            'UPDATE users SET balance = balance + ? WHERE user_id = ?',
            (amount, user_id)
        )
        self.conn.commit()

    def get_products(self, category=None):
        if category:
            cursor = self.conn.execute('SELECT * FROM products WHERE category = ? AND is_active = 1', (category,))
        else:
            cursor = self.conn.execute('SELECT * FROM products WHERE is_active = 1')
        return cursor.fetchall()

    def get_product(self, product_id):
        cursor = self.conn.execute('SELECT * FROM products WHERE product_id = ?', (product_id,))
        row = cursor.fetchone()
        if row:
            return {
                'product_id': row[0],
                'name': row[1],
                'description': row[2],
                'price': row[3],
                'category': row[4],
                'status': row[5],
                'stock': row[6],
                'delivery_time': row[7],
                'is_active': row[8],
                'rating': row[9] if len(row) > 9 else '⭐️⭐️⭐️⭐️⭐️ (4.9/5)',
                'created_at': row[10] if len(row) > 10 else None,
                'updated_at': row[11] if len(row) > 11 else None
            }
        return None

    def get_cart(self, user_id):
        cursor = self.conn.execute('''
            SELECT c.product_id, c.quantity, p.name, p.price 
            FROM cart c 
            JOIN products p ON c.product_id = p.product_id 
            WHERE c.user_id = ?
        ''', (user_id,))
        return cursor.fetchall()

    def add_to_cart(self, user_id, product_id, quantity=1):
        self.conn.execute('''
            INSERT OR REPLACE INTO cart (user_id, product_id, quantity, added_at) 
            VALUES (?, ?, ?, ?)
        ''', (user_id, product_id, quantity, datetime.datetime.now().isoformat()))
        self.conn.commit()

    def clear_cart(self, user_id):
        self.conn.execute('DELETE FROM cart WHERE user_id = ?', (user_id,))
        self.conn.commit()

    def create_order(self, user_id, items):
        order_id = f"ORD{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}{random.randint(1000, 9999)}"
        total_amount = sum(item['price'] * item['quantity'] for item in items)

        self.conn.execute('''
            INSERT INTO orders (order_id, user_id, total_amount, status, created_at)
            VALUES (?, ?, ?, ?, ?)
        ''', (order_id, user_id, total_amount, 'pending', datetime.datetime.now().isoformat()))

        for item in items:
            self.conn.execute('''
                INSERT INTO order_items (order_id, product_id, quantity, price)
                VALUES (?, ?, ?, ?)
            ''', (order_id, item['product_id'], item['quantity'], item['price']))

        self.conn.commit()
        return order_id, total_amount

    def get_order(self, order_id):
        cursor = self.conn.execute('SELECT * FROM orders WHERE order_id = ?', (order_id,))
        row = cursor.fetchone()
        if row:
            return {
                'order_id': row[0],
                'user_id': row[1],
                'total_amount': row[2],
                'status': row[3],
                'created_at': row[4],
                'completed_at': row[5]
            }
        return None

    def get_order_items(self, order_id):
        cursor = self.conn.execute('SELECT * FROM order_items WHERE order_id = ?', (order_id,))
        return cursor.fetchall()

    def update_order_status(self, order_id, status):
        completed_at = datetime.datetime.now().isoformat() if status == 'completed' else None
        self.conn.execute(
            'UPDATE orders SET status = ?, completed_at = ? WHERE order_id = ?',
            (status, completed_at, order_id)
        )
        self.conn.commit()

    def get_user_orders(self, user_id):
        cursor = self.conn.execute('''
            SELECT * FROM orders WHERE user_id = ? ORDER BY created_at DESC LIMIT 10
        ''', (user_id,))
        return cursor.fetchall()

    def create_payment(self, payment_id, user_id, order_id, amount, method, steam_id=None):
        try:
            self.conn.execute('''
                INSERT INTO payments (payment_id, user_id, order_id, amount, method, status, steam_id, created_at, is_deposit)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (payment_id, user_id, order_id, amount, method, 'pending', steam_id,
                  datetime.datetime.now().isoformat(), 0))
            self.conn.commit()
            print(f"✅ Платеж создан: {payment_id}")
        except Exception as e:
            print(f"❌ Ошибка создания платежа: {e}")
            raise

    def create_deposit_payment(self, payment_id, user_id, amount, method):
        """Создает платеж для пополнения баланса"""
        try:
            self.conn.execute('''
                INSERT INTO payments (payment_id, user_id, amount, method, status, created_at, is_deposit, order_id)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (payment_id, user_id, amount, method, 'pending', datetime.datetime.now().isoformat(), 1, 'DEPOSIT'))
            self.conn.commit()
            print(f"✅ Платеж пополнения создан: {payment_id}")
        except Exception as e:
            print(f"❌ Ошибка создания платежа пополнения: {e}")
            raise

    def get_pending_payments(self):
        cursor = self.conn.execute('SELECT * FROM payments WHERE status = "pending"')
        return cursor.fetchall()

    def update_payment_status(self, payment_id, status):
        try:
            completed_at = datetime.datetime.now().isoformat() if status == 'completed' else None
            self.conn.execute(
                'UPDATE payments SET status = ?, completed_at = ? WHERE payment_id = ?',
                (status, completed_at, payment_id)
            )
            self.conn.commit()
            print(f"✅ Статус платежа {payment_id} обновлен на: {status}")
        except Exception as e:
            print(f"❌ Ошибка обновления статуса платежа: {e}")

    def update_payment_steam_id(self, payment_id, steam_id):
        self.conn.execute(
            'UPDATE payments SET steam_id = ? WHERE payment_id = ?',
            (steam_id, payment_id)
        )
        self.conn.commit()

    def get_payment_by_id(self, payment_id):
        cursor = self.conn.execute('SELECT * FROM payments WHERE payment_id = ?', (payment_id,))
        result = cursor.fetchone()
        if result:
            # Возвращаем платеж в виде словаря для удобства
            return {
                'payment_id': result[0],
                'user_id': result[1],
                'order_id': result[2],
                'amount': result[3],
                'method': result[4],
                'status': result[5],
                'steam_id': result[6],
                'created_at': result[7],
                'completed_at': result[8],
                'is_deposit': result[9]
            }
        return None

    def save_delivery_data(self, order_id, product_id, delivery_data):
        delivery_json = json.dumps(delivery_data)
        self.conn.execute('''
            INSERT INTO delivered_items (order_id, product_id, delivery_data, delivered_at)
            VALUES (?, ?, ?, ?)
        ''', (order_id, product_id, delivery_json, datetime.datetime.now().isoformat()))
        self.conn.commit()

    def get_delivery_data(self, order_id):
        cursor = self.conn.execute('SELECT * FROM delivered_items WHERE order_id = ?', (order_id,))
        results = cursor.fetchall()
        delivery_data = []
        for result in results:
            delivery_data.append({
                'product_id': result[2],
                'delivery_codes': json.loads(result[3])
            })
        return delivery_data

    def add_to_favorites(self, user_id, product_id):
        """Добавляет товар в избранное"""
        try:
            self.conn.execute('''
                INSERT OR IGNORE INTO favorites (user_id, product_id, added_at)
                VALUES (?, ?, ?)
            ''', (user_id, product_id, datetime.datetime.now().isoformat()))
            self.conn.commit()
        except Exception as e:
            print(f"❌ Ошибка добавления в избранное: {e}")
            raise

    def remove_from_favorites(self, user_id, product_id):
        self.conn.execute('DELETE FROM favorites WHERE user_id = ? AND product_id = ?', (user_id, product_id))
        self.conn.commit()

    def get_favorites(self, user_id):
        cursor = self.conn.execute('''
            SELECT p.* FROM favorites f
            JOIN products p ON f.product_id = p.product_id
            WHERE f.user_id = ?
        ''', (user_id,))
        return cursor.fetchall()

    def generate_ref_code(self):
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

    def is_admin(self, user_id):
        cursor = self.conn.execute('SELECT 1 FROM admins WHERE user_id = ?', (user_id,))
        return cursor.fetchone() is not None

    def get_user_by_ref_code(self, ref_code):
        cursor = self.conn.execute('SELECT user_id FROM users WHERE ref_code = ?', (ref_code,))
        result = cursor.fetchone()
        return result[0] if result else None

    def get_ref_stats(self, user_id):
        cursor = self.conn.execute('SELECT COUNT(*) FROM users WHERE referred_by = ?', (user_id,))
        ref_count = cursor.fetchone()[0]

        cursor = self.conn.execute(
            'SELECT SUM(total_amount) FROM orders WHERE user_id IN (SELECT user_id FROM users WHERE referred_by = ?)',
            (user_id,))
        ref_revenue = cursor.fetchone()[0] or 0

        return ref_count, ref_revenue

    def get_stats(self):
        cursor = self.conn.execute('SELECT COUNT(*) FROM users')
        total_users = cursor.fetchone()[0]

        cursor = self.conn.execute('SELECT COUNT(*) FROM orders WHERE date(created_at) = date("now")')
        orders_today = cursor.fetchone()[0]

        cursor = self.conn.execute('SELECT SUM(total_amount) FROM orders WHERE date(created_at) = date("now")')
        revenue_today = cursor.fetchone()[0] or 0

        return {
            "total_users": total_users,
            "orders_today": orders_today,
            "revenue_today": revenue_today
        }


# ========== СИСТЕМА КОРЗИНЫ ==========

class CartSystem:
    def __init__(self, db):
        self.db = db

    def get_cart_total(self, user_id):
        cart_items = self.db.get_cart(user_id)
        total = 0
        for item in cart_items:
            total += item[3] * item[1]  # price * quantity
        return total

    def get_cart_count(self, user_id):
        cart_items = self.db.get_cart(user_id)
        return len(cart_items)

    def clear_cart(self, user_id):
        self.db.clear_cart(user_id)


# ========== СИСТЕМА БАЛАНСА ==========

class BalanceSystem:
    def __init__(self, db):
        self.db = db

    def get_balance(self, user_id):
        user = self.db.get_user(user_id)
        return user['balance'] if user else 0

    def add_balance(self, user_id, amount):
        self.db.update_balance(user_id, amount)

    def deduct_balance(self, user_id, amount):
        self.db.update_balance(user_id, -amount)

    def can_afford(self, user_id, amount):
        return self.get_balance(user_id) >= amount


# ========== СИСТЕМА ОПЛАТЫ ==========

class PaymentSystem:
    def __init__(self, db, bot):
        self.db = db
        self.bot = bot
        self.payment_methods = {
            'card': '💳 Банковская карта',
            'sbp': '📱 СБП (Сбер)',
            'yoomoney': '👛 ЮMoney',
            'balance': '💰 Баланс бота'
        }

    def create_payment(self, user_id, amount, method, order_id, steam_id=None):
        payment_id = f"PAY{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}{random.randint(1000, 9999)}"
        print(f"🔹 Создание платежа: user_id={user_id}, amount={amount}, method={method}, order_id={order_id}")

        if method == 'balance':
            return self._process_balance_payment(user_id, amount, payment_id, order_id)
        else:
            # Создаем платеж в базе данных
            self.db.create_payment(payment_id, user_id, order_id, amount, method, steam_id)
            return self._create_external_payment(payment_id, amount, method)

    def _process_balance_payment(self, user_id, amount, payment_id, order_id):
        """Обработка оплаты с баланса"""
        print(f"🔹 Обработка оплаты с баланса: user_id={user_id}, amount={amount}")

        balance_system = BalanceSystem(self.db)
        if balance_system.can_afford(user_id, amount):
            balance_system.deduct_balance(user_id, amount)
            self.db.create_payment(payment_id, user_id, order_id, amount, 'balance')
            self.db.update_payment_status(payment_id, 'completed')
            return {
                'type': 'balance',
                'status': 'completed',
                'message': '✅ Оплата прошла успешно с баланса!'
            }
        else:
            return {
                'type': 'balance',
                'status': 'failed',
                'message': '❌ Недостаточно средств на балансе'
            }

    def _create_external_payment(self, payment_id, amount, method):
        """Создание внешнего платежа"""
        print(f"🔹 Создание внешнего платежа: payment_id={payment_id}, amount={amount}, method={method}")

        if method == 'card':
            return self._create_card_payment(payment_id, amount)
        elif method == 'sbp':
            return self._create_sbp_payment(payment_id, amount)
        elif method == 'yoomoney':
            return self._create_yoomoney_payment(payment_id, amount)
        else:
            return {
                'type': 'unknown',
                'status': 'failed',
                'message': '❌ Неизвестный метод оплаты'
            }

    def _create_card_payment(self, payment_id, amount):
        """Генерация реквизитов карты"""
        card_number = "2200 1234 5678 9012"

        return {
            'type': 'card',
            'status': 'pending',
            'payment_id': payment_id,
            'details': f"""
💳 <b>ОПЛАТА КАРТОЙ</b>

📦 <b>Для оплаты:</b>
1. Переведите <b>{amount} руб.</b> на карту
2. Номер карты: <code>{card_number}</code>
3. В комментарии укажите: <code>{payment_id}</code>

💡 <b>Важно:</b>
• Оплата обрабатывается автоматически
• При проблемах - свяжитесь с поддержкой
• Комментарий обязателен!

🆔 <b>ID платежа:</b> <code>{payment_id}</code>

👇 <b>После оплаты нажмите кнопку "✅ Я ОПЛАТИЛ"</b>
            """
        }

    def _create_sbp_payment(self, payment_id, amount):
        """Генерация платежа СБП"""
        sbp_phone = "+79998887766"

        return {
            'type': 'sbp',
            'status': 'pending',
            'payment_id': payment_id,
            'details': f"""
📱 <b>ОПЛАТА СБП (Сбер)</b>

📦 <b>Для оплаты:</b>
1. Переведите <b>{amount} руб.</b> по СБП
2. Телефон: <code>{sbp_phone}</code>
3. В комментарии укажите: <code>{payment_id}</code>

💡 <b>Важно:</b>
• Оплата обрабатывается автоматически
• При проблемах - свяжитесь с поддержкой
• Комментарий обязателен!

🆔 <b>ID платежа:</b> <code>{payment_id}</code>

👇 <b>После оплаты нажмите кнопку "✅ Я ОПЛАТИЛ"</b>
            """
        }

    def _create_yoomoney_payment(self, payment_id, amount):
        """Генерация платежа ЮMoney"""
        yoomoney_wallet = "410011234567890"

        return {
            'type': 'yoomoney',
            'status': 'pending',
            'payment_id': payment_id,
            'details': f"""
👛 <b>ОПЛАТА ЮMoney</b>

📦 <b>Для оплаты:</b>
1. Переведите <b>{amount} руб.</b> на ЮMoney
2. Кошелек: <code>{yoomoney_wallet}</code>
3. В комментарии укажите: <code>{payment_id}</code>

💡 <b>Важно:</b>
• Оплата обрабатывается автоматически
• При проблемах - свяжитесь с поддержкой
• Комментарий обязателен!

🆔 <b>ID платежа:</b> <code>{payment_id}</code>

👇 <b>После оплаты нажмите кнопку "✅ Я ОПЛАТИЛ"</b>
            """
        }


# ========== СИСТЕМА ПРОВЕРКИ ПЛАТЕЖЕЙ ==========

class PaymentChecker:
    def __init__(self, db, bot):
        self.db = db
        self.bot = bot
        self.confirmed_payments = set()
        self.notified_payments = set()
        self.pending_notifications = set()
        self.last_notification_time = {}
        self.completed_notifications = set()

    def check_payments(self):
        """Проверяет pending платежи с защитой от спама"""
        try:
            pending_payments = self.db.get_pending_payments()
            print(f"🔍 Проверяем платежи... Найдено: {len(pending_payments)}")

            current_time = time.time()

            for payment in pending_payments:
                payment_id = payment[0]

                # Проверяем, не уведомляли ли уже об этом платеже
                if payment_id in self.notified_payments:
                    continue

                # Проверяем таймаут между уведомлениями для этого платежа
                last_time = self.last_notification_time.get(payment_id, 0)
                if current_time - last_time < 300:  # 5 минут между уведомлениями
                    continue

                print(f"🔍 Проверяем платеж: {payment_id}")

                # Уведомляем админов о новом платеже
                self._notify_admins_new_payment(payment)

                # Помечаем как уведомленный и обновляем время
                self.notified_payments.add(payment_id)
                self.last_notification_time[payment_id] = current_time

                if self._verify_payment(payment_id):
                    print(f"✅ Платеж подтвержден: {payment_id}")
                    self._process_successful_payment(payment)
                else:
                    self._check_payment_timeout(payment)

        except Exception as e:
            print(f"❌ Ошибка в check_payments: {e}")

    def _verify_payment(self, payment_id):
        """Проверяет, подтвержден ли платеж"""
        return payment_id in self.confirmed_payments

    def _process_successful_payment(self, payment):
        """Обрабатывает успешный платеж"""
        try:
            user_id = payment[1]  # user_id
            order_id = payment[2]  # order_id
            payment_id = payment[0]  # payment_id
            steam_id = payment[6]  # steam_id

            print(f"💰 Обрабатываем успешный платеж: {payment_id}")

            # Обновляем статус платежа
            self.db.update_payment_status(payment_id, 'completed')

            # Выдаем товары
            self._deliver_products(user_id, order_id, steam_id)

            # Уведомляем пользователя
            self._send_success_notification(user_id, order_id, payment_id)

            # Уведомляем админов об успешной оплате
            self._notify_admins_payment_completed(payment_id, user_id, order_id)

        except Exception as e:
            print(f"❌ Ошибка в _process_successful_payment: {e}")

    def _check_payment_timeout(self, payment):
        """Проверяет таймаут платежа"""
        try:
            payment_time = datetime.datetime.fromisoformat(payment[7])
            time_diff = (datetime.datetime.now() - payment_time).total_seconds()

            # Если платеж висит больше 1 часа, помечаем как просроченный
            if time_diff > 3600:
                self.db.update_payment_status(payment[0], 'cancelled')
                print(f"⏰ Платеж {payment[0]} отменен по таймауту")
        except Exception as e:
            print(f"❌ Ошибка проверки таймаута платежа: {e}")

    def _notify_admins_new_payment(self, payment):
        """Уведомляет админов о новом платеже с защитой от дублирования"""
        try:
            payment_id = payment[0]
            user_id = payment[1]
            order_id = payment[2]
            amount = payment[3]
            method = payment[4]
            created_at = payment[7]

            # Дополнительная проверка - не уведомляли ли уже
            if payment_id in self.pending_notifications:
                return

            self.pending_notifications.add(payment_id)

            # Получаем информацию о пользователе
            user = self.db.get_user(user_id)
            if not user:
                return

            # Получаем список админов
            cursor = self.db.conn.execute('SELECT user_id FROM admins')
            admins = cursor.fetchall()

            text = f"""💰 <b>НОВЫЙ ПЛАТЕЖ ОЖИДАЕТ ПРОВЕРКИ</b>

🆔 <b>Платеж:</b> <code>{payment_id}</code>
👤 <b>Пользователь:</b> {user['first_name']} (@{user['username'] or 'нет'})
💵 <b>Сумма:</b> {amount} руб.
💳 <b>Метод:</b> {method}
📦 <b>Заказ:</b> #{order_id}
🕐 <b>Время:</b> {created_at[:16]}

⚠️ <b>Требуется проверка!</b>"""

            buttons = [
                [
                    {"text": "✅ Подтвердить", "callback_data": f"confirm_payment_{payment_id}"},
                    {"text": "❌ Отклонить", "callback_data": f"reject_payment_{payment_id}"}
                ],
                [
                    {"text": "📋 Детали платежа", "callback_data": f"payment_details_{payment_id}"},
                    {"text": "👤 Профиль пользователя", "callback_data": f"user_profile_{user_id}"}
                ]
            ]

            print(f"📢 Отправляем уведомление о новом платеже {len(admins)} админам")

            successful_notifications = 0
            for admin in admins:
                try:
                    result = self.bot.send_message(admin[0], text, {"inline_keyboard": buttons})
                    if result and result.get('ok'):
                        successful_notifications += 1
                        print(f"✅ Уведомление отправлено админу {admin[0]}")
                    else:
                        print(f"⚠️ Не удалось отправить уведомление админу {admin[0]}")
                except Exception as e:
                    print(f"❌ Ошибка отправки уведомления админу {admin[0]}: {e}")

            print(f"📊 Уведомления отправлены: {successful_notifications}/{len(admins)} админам")

        except Exception as e:
            print(f"❌ Ошибка в _notify_admins_new_payment: {e}")

    def _deliver_products(self, user_id, order_id, steam_id):
        """Выдает товары пользователю"""
        try:
            order_items = self.db.get_order_items(order_id)
            delivery_text = """✅ <b>ЗАКАЗ ВЫПОЛНЕН!</b>

📦 <b>Заказ:</b> #{order_id}
🎮 <b>Steam ID:</b> {steam_id or 'Не указан'}

🎁 <b>Ваши товары:</b>\n"""

            for item in order_items:
                product = self.db.get_product(item[2])
                if product:
                    # Генерируем тестовые коды доставки
                    delivery_codes = []
                    for i in range(item[3]):  # quantity
                        code = f"{product['product_id']}-{random.randint(1000, 9999)}-{random.randint(1000, 9999)}"
                        delivery_codes.append({
                            'code': code,
                            'product': product['name'],
                            'steam_id': steam_id
                        })

                    # Сохраняем данные выдачи
                    self.db.save_delivery_data(order_id, product['product_id'], delivery_codes)

                    delivery_text += f"\n🎮 <b>{product['name']}</b>\n"
                    for delivery in delivery_codes:
                        delivery_text += f"• Код: <code>{delivery['code']}</code>\n"

            delivery_text += "\n💬 <b>Поддержка:</b> @your_manager"

            self.bot.send_message(user_id, delivery_text)
            self.db.update_order_status(order_id, 'completed')

        except Exception as e:
            print(f"❌ Ошибка в _deliver_products: {e}")

    def _send_success_notification(self, user_id, order_id, payment_id):
        """Отправляет уведомление об успешной оплате"""
        try:
            self.bot.send_message(user_id, f"""
✅ <b>ОПЛАТА ПРОШЛА УСПЕШНО!</b>

🆔 <b>Платеж:</b> {payment_id}
📦 <b>Заказ:</b> #{order_id}

🎁 <b>Товары выданы автоматически!</b>
Проверьте раздел "📦 Мои заказы"
            """)
        except Exception as e:
            print(f"❌ Ошибка отправки уведомления пользователю: {e}")

    def _notify_admins_payment_completed(self, payment_id, user_id, order_id):
        """Уведомляет админов об успешной оплате с защитой от дублирования"""
        try:
            # Проверяем, не уведомляли ли уже об этом успешном платеже
            if payment_id in self.completed_notifications:
                print(f"🔔 Уведомление о завершении платежа {payment_id} уже отправлено, пропускаем")
                return

            self.completed_notifications.add(payment_id)

            cursor = self.db.conn.execute('SELECT user_id FROM admins')
            admins = cursor.fetchall()

            payment = self.db.get_payment_by_id(payment_id)
            user = self.db.get_user(user_id)
            order = self.db.get_order(order_id)

            if not payment or not user or not order:
                return

            text = f"""✅ <b>ПЛАТЕЖ ПОДТВЕРЖДЕН И ОБРАБОТАН</b>

🆔 <b>Платеж:</b> {payment_id}
👤 <b>Пользователь:</b> {user['first_name']} (@{user['username'] or 'нет'})
📦 <b>Заказ:</b> #{order_id}
💵 <b>Сумма:</b> {payment['amount']} руб.
💳 <b>Метод:</b> {payment['method']}
🎮 <b>Steam ID:</b> {payment['steam_id'] or 'Не указан'}

🎁 <b>Товары выданы автоматически</b>"""

            notification_count = 0
            for admin in admins:
                try:
                    self.bot.send_message(admin[0], text)
                    notification_count += 1
                    print(f"✅ Уведомление об успешной оплате отправлено админу {admin[0]}")
                except Exception as e:
                    print(f"❌ Не удалось отправить уведомление админу {admin[0]}: {e}")

            print(f"📨 Уведомления об успешной оплате отправлены: {notification_count}/{len(admins)} админам")

        except Exception as e:
            print(f"❌ Ошибка в _notify_admins_payment_completed: {e}")

    def cleanup_old_notifications(self):
        """Очищает старые уведомления чтобы предотвратить накопление"""
        try:
            current_time = time.time()
            old_notifications = []

            # Очищаем уведомления старше 24 часов
            for payment_id, notify_time in self.last_notification_time.items():
                if current_time - notify_time > 86400:  # 24 часа
                    old_notifications.append(payment_id)

            # Очищаем из всех списков
            for payment_id in old_notifications:
                if payment_id in self.last_notification_time:
                    del self.last_notification_time[payment_id]
                if payment_id in self.notified_payments:
                    self.notified_payments.remove(payment_id)
                if payment_id in self.pending_notifications:
                    self.pending_notifications.remove(payment_id)
                if payment_id in self.completed_notifications:
                    self.completed_notifications.remove(payment_id)

            if old_notifications:
                print(f"🧹 Очищено {len(old_notifications)} старых уведомлений")
            else:
                print("🔍 Старых уведомлений для очистки не найдено")

        except Exception as e:
            print(f"❌ Ошибка очистки уведомлений: {e}")

    def add_confirmed_payment(self, payment_id):
        """Добавляет платеж в подтвержденные"""
        self.confirmed_payments.add(payment_id)

# ========== РЕФЕРАЛЬНАЯ СИСТЕМА ==========

class ReferralSystem:
    def __init__(self, db, bot):
        self.db = db
        self.bot = bot
        self.ref_bonus_percent = 10

    def get_referral_stats(self, user_id):
        ref_count, ref_revenue = self.db.get_ref_stats(user_id)
        user = self.db.get_user(user_id)
        ref_code = user['ref_code'] if user else ""

        bonus_earned = int(ref_revenue * self.ref_bonus_percent / 100)

        # 🔥 ИСПРАВЛЕННАЯ ССЫЛКА - получаем username бота правильно
        try:
            # Получаем информацию о боте
            bot_info = self.bot.make_request("getMe")
            if bot_info and bot_info.get('ok'):
                bot_username = bot_info['result']['username']
                ref_link = f"https://t.me/{bot_username}?start={ref_code}"
            else:
                # Fallback если не удалось получить username
                ref_link = f"https://t.me/your_bot_username?start={ref_code}"
        except:
            ref_link = f"https://t.me/your_bot_username?start={ref_code}"

        return {
            "ref_code": ref_code,
            "ref_count": ref_count,
            "ref_revenue": ref_revenue,
            "bonus_earned": bonus_earned,
            "ref_link": ref_link
        }
    def process_referral(self, new_user_id, referrer_code):
        """Обрабатывает реферальную ссылку с улучшенной логикой"""
        if not referrer_code:
            return False

        try:
            referrer_id = self.db.get_user_by_ref_code(referrer_code)
            print(f"🔍 Поиск реферера по коду {referrer_code}: найден {referrer_id}")

            if referrer_id and referrer_id != new_user_id:
                # Обновляем referred_by для нового пользователя
                self.db.conn.execute(
                    'UPDATE users SET referred_by = ? WHERE user_id = ?',
                    (referrer_id, new_user_id)
                )
                self.db.conn.commit()
                print(f"✅ Реферал обработан: {new_user_id} приглашен {referrer_id}")

                # Начисляем бонус рефереру
                bonus_amount = 50  # Стартовый бонус за приглашение
                self.db.update_balance(referrer_id, bonus_amount)

                # Уведомляем реферера
                try:
                    new_user = self.db.get_user(new_user_id)
                    if new_user:
                        bonus_text = f"➕ {bonus_amount} руб. бонус за регистрацию"

                        self.bot.send_message(referrer_id, f"""
    👤 <b>НОВЫЙ РЕФЕРАЛ!</b>

    🎉 По вашей ссылке зарегистрировался новый пользователь:
    • Имя: {new_user['first_name']}
    • Юзернейм: @{new_user['username'] or 'Не указан'}

    💰 <b>{bonus_text}</b>
    💵 Теперь вы будете получать {self.ref_bonus_percent}% с его покупок!

    🔗 Ваша ссылка работает отлично! Продолжайте приглашать друзей.
                        """)

                        # Уведомляем нового пользователя о бонусе
                        self.bot.send_message(new_user_id, f"""
    🎁 <b>ВЫ ЗАРЕГИСТРИРОВАЛИСЬ ПО РЕФЕРАЛЬНОЙ ССЫЛКЕ!</b>

    💎 Ваш друг получил бонус за вашу регистрацию!
    💡 Теперь вы можете создать свою реферальную ссылку и тоже получать бонусы.

    📊 Перейдите в раздел "👥 Рефералы" чтобы узнать больше.
                        """)
                except Exception as e:
                    print(f"⚠️ Не удалось уведомить о реферале: {e}")

                return True

            return False

        except Exception as e:
            print(f"❌ Ошибка обработки реферала: {e}")
            return False


# ========== СИСТЕМА ВАЛЮТ ==========

class CurrencySystem:
    def __init__(self, db):
        self.db = db
        self.currencies = CURRENCIES
        self.bot = None

    def set_bot(self, bot):
        """Устанавливает бота для отправки сообщений"""
        self.bot = bot

    def get_user_currency(self, user_id):
        """Получает валюту пользователя"""
        return self.db.get_user_currency(user_id)

    def set_user_currency(self, user_id, currency):
        """Устанавливает валюту пользователя"""
        if currency in self.currencies:
            return self.db.update_user_currency(user_id, currency)
        return False

    def convert_price(self, price_rub, target_currency):
        """Конвертирует цену из рублей в целевую валюту"""
        if target_currency not in self.currencies:
            return price_rub

        rate = self.currencies[target_currency]['rate']
        converted = price_rub * rate
        return round(converted, 2)

    def format_price(self, price_rub, currency_code):
        """Форматирует цену с символом валюты"""
        if currency_code not in self.currencies:
            return f"{price_rub}₽"

        converted_price = self.convert_price(price_rub, currency_code)
        symbol = self.currencies[currency_code]['symbol']
        return f"{converted_price}{symbol}"

    def get_currency_display(self, currency_code):
        """Получает отображаемое название валюты"""
        if currency_code in self.currencies:
            currency = self.currencies[currency_code]
            return f"{currency['symbol']} {currency['name']}"
        return "₽ Рубли"

    def show_currency_selection(self, chat_id, user_id, message_id=None):
        """Показывает выбор валюты"""
        if not self.bot:
            return

        current_currency = self.get_user_currency(user_id)

        text = f"""💱 <b>ВЫБОР ВАЛЮТЫ</b>

Текущая валюта: {self.get_currency_display(current_currency)}

👇 Выберите валюту для отображения цен:"""

        buttons = []
        for currency_code, currency_info in self.currencies.items():
            is_current = "✅" if currency_code == current_currency else ""
            buttons.append({
                "text": f"{is_current} {currency_info['symbol']} {currency_info['name']}",
                "callback_data": f"set_currency_{currency_code}"
            })

        buttons.append({"text": "« Назад", "callback_data": "back_main"})

        keyboard = {"inline_keyboard": [buttons[i:i + 2] for i in range(0, len(buttons), 2)]}

        if message_id:
            self.bot.edit_message_text(chat_id, message_id, text, keyboard)
        else:
            self.bot.send_message(chat_id, text, keyboard)


# ========== ОСНОВНОЙ КЛАСС БОТА С ВАЛЮТОЙ ==========

class ShopBot:
    def __init__(self, token):
        self.bot = TelegramBot(token)
        self.db = DatabaseManager()
        self.cart_system = CartSystem(self.db)
        self.balance_system = BalanceSystem(self.db)
        self.payment_system = PaymentSystem(self.db, self.bot)
        self.payment_checker = PaymentChecker(self.db, self.bot)
        self.ref_system = ReferralSystem(self.db, self.bot)
        self.currency_system = CurrencySystem(self.db)
        self.language_system = LanguageSystem(self.db)  # ★ НОВЫЙ КЛАСС ★
        self.gift_system = GiftSystem(self.db, self.bot, self.balance_system)

        self.currency_system.set_bot(self.bot)
        self.language_system.set_bot(self.bot)  # ★ УСТАНАВЛИВАЕМ БОТА ★
        self.user_states = {}
        self.initialize_sample_data()

    def get_text(self, user_id, text_key):
        """Получает текст на языке пользователя"""
        return self.language_system.get_text(user_id, text_key)

    def get_main_menu(self, user_id):
        cart_count = self.cart_system.get_cart_count(user_id)
        balance = self.balance_system.get_balance(user_id)
        user_currency = self.currency_system.get_user_currency(user_id)

        cart_badge = f" ({cart_count})" if cart_count > 0 else ""
        balance_badge = f" {self.format_price_for_user(user_id, balance)}" if balance > 0 else ""

        buttons = [
            {"text": f"🛍️ {self.get_text(user_id, 'catalog')}{cart_badge}", "callback_data": "catalog"},
            {"text": f"💰 {self.get_text(user_id, 'balance')}{balance_badge}", "callback_data": "balance"},
            {"text": f"👤 {self.get_text(user_id, 'personal_account')}", "callback_data": "personal_account"},
            {"text": f"📦 {self.get_text(user_id, 'my_orders')}", "callback_data": "my_orders"},
            {"text": f"⭐ {self.get_text(user_id, 'favorites')}", "callback_data": "favorites"},
            {"text": f"🎁 {self.get_text(user_id, 'gifts')}", "callback_data": "gift_menu"},
            {"text": f"👥 {self.get_text(user_id, 'referrals')}", "callback_data": "referrals"},
            {"text": f"🌐 Язык / Language", "callback_data": "change_language"},
            {"text": f"💱 {self.get_text(user_id, 'currency')}", "callback_data": "change_currency"},
            {"text": f"👨‍💻 {self.get_text(user_id, 'support')}", "callback_data": "support"},
        ]

        if self.db.is_admin(user_id):
            buttons.append({"text": "⚙️ Админ / Admin", "callback_data": "admin_panel"})

        return self.create_keyboard(buttons, 2)

    def show_main_menu(self, chat_id, user_id, message_id=None):
        """Показывает главное меню на языке пользователя"""
        welcome_text = self.get_text(user_id, 'main_menu')
        keyboard = self.get_main_menu(user_id)

        if message_id:
            self.bot.edit_message_text(chat_id, message_id, welcome_text, keyboard)
        else:
            self.bot.send_message(chat_id, welcome_text, keyboard)

    def format_price_for_user(self, user_id, price_rub):
        """Форматирует цену для пользователя в его валюте"""
        user_currency = self.currency_system.get_user_currency(user_id)
        return self.currency_system.format_price(price_rub, user_currency)

    def create_keyboard(self, buttons, columns=2):
        """Упрощенный метод создания клавиатуры"""
        inline_keyboard = []

        # Если buttons уже содержит готовые строки
        if buttons and isinstance(buttons[0], list):
            return {"inline_keyboard": buttons}

        # Если buttons - список отдельных кнопок
        row = []
        for i, button in enumerate(buttons):
            row.append(button)
            if len(row) == columns or i == len(buttons) - 1:
                inline_keyboard.append(row)
                row = []


        return {"inline_keyboard": inline_keyboard}

    def get_main_menu(self, user_id):
        cart_count = self.cart_system.get_cart_count(user_id)
        balance = self.balance_system.get_balance(user_id)
        user_currency = self.currency_system.get_user_currency(user_id)

        cart_badge = f" ({cart_count})" if cart_count > 0 else ""
        balance_badge = f" {self.format_price_for_user(user_id, balance)}" if balance > 0 else ""

        buttons = [
            {"text": f"🛍️ Каталог{cart_badge}", "callback_data": "catalog"},
            {"text": f"💰 Баланс{balance_badge}", "callback_data": "balance"},
            {"text": "👤 Личный кабинет", "callback_data": "personal_account"},  # ★ НОВАЯ КНОПКА ★
            {"text": "📦 Мои заказы", "callback_data": "my_orders"},
            {"text": "⭐ Избранное", "callback_data": "favorites"},
            {"text": "🎁 Подарки", "callback_data": "gift_menu"},
            {"text": "👥 Рефералы", "callback_data": "referrals"},
            {"text": "💱 Валюта", "callback_data": "change_currency"},
            {"text": "👨‍💻 Поддержка", "callback_data": "support"},
        ]

        if self.db.is_admin(user_id):
            buttons.append({"text": "⚙️ Админ", "callback_data": "admin_panel"})

        return self.create_keyboard(buttons, 2)

    # ВАЛЮТНЫЕ ФУНКЦИИ
    def show_balance_command(self, chat_id, user_id):
        """Показывает баланс по команде /balance с учетом валюты"""
        balance_rub = self.balance_system.get_balance(user_id)
        user = self.db.get_user(user_id)
        ref_code = user['ref_code'] if user else "Ошибка"
        user_currency = self.currency_system.get_user_currency(user_id)

        balance_formatted = self.format_price_for_user(user_id, balance_rub)

        text = f"""💰 <b>ВАШ БАЛАНС</b>

💵 <b>Текущий баланс:</b> {balance_formatted}
💱 <b>Валюта:</b> {self.currency_system.get_currency_display(user_currency)}
🔗 <b>Реферальный код:</b> <code>{ref_code}</code>

💸 <b>Пополнить баланс:</b>
Переведите сумму на карту:
<code>2200 1234 5678 9012</code>

После оплаты отправьте скриншот в поддержку."""

        buttons = [
            {"text": "💳 Пополнить", "callback_data": "add_balance"},
            {"text": "💱 Сменить валюту", "callback_data": "change_currency"},
            {"text": "🔗 Рефералы", "callback_data": "referrals"},
            {"text": "« Назад", "callback_data": "back_main"}
        ]

        keyboard = self.debug_keyboard(buttons)
        self.bot.send_message(chat_id, text, keyboard)

    def show_categories_command(self, chat_id, user_id):
        """Показывает категории по команде /catalog с ценами в валюте пользователя"""
        try:
            user_currency = self.currency_system.get_user_currency(user_id)
            currency_display = self.currency_system.get_currency_display(user_currency)

            text = f"""🏪 <b>КАТАЛОГ ТОВАРОВ</b>

💱 <b>Валюта:</b> {currency_display}

Выберите категорию:
• 💰 <b>Steam кошелек</b> - Пополнение баланса
• 🎮 <b>Игры Steam</b> - Ключи активации  
• 💳 <b>Подарочные карты</b> - Универсальные карты

👇 <b>ВЫБЕРИТЕ КАТЕГОРИЮ:</b>"""

            buttons = [
                {"text": "💰 Steam", "callback_data": "category_steam"},
                {"text": "🎮 Игры", "callback_data": "category_games"},
                {"text": "💳 Карты", "callback_data": "category_cards"},
                {"text": "💱 Сменить валюту", "callback_data": "change_currency"},
                {"text": "« Назад", "callback_data": "back_main"}
            ]

            self.bot.send_message(chat_id, text, self.create_keyboard(buttons, 2))
        except Exception as e:
            print(f"❌ Ошибка в show_categories_command: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки категорий")

    def show_products(self, chat_id, message_id, user_id, category):
        """Показывает товары в выбранной валюте"""
        products = self.db.get_products(category)
        user_currency = self.currency_system.get_user_currency(user_id)

        if not products:
            text = f"❌ В категории '{category}' пока нет товаров"
            buttons = [{"text": "« Назад", "callback_data": "catalog"}]
        else:
            category_name = CATEGORIES.get(category, category)
            text = f"<b>📦 ТОВАРЫ ({category_name})</b>\n\n"
            text += f"💱 <b>Валюта:</b> {self.currency_system.get_currency_display(user_currency)}\n\n"

            buttons = []

            for product in products:
                price_rub = product[3]
                price_formatted = self.format_price_for_user(user_id, price_rub)
                buttons.append({
                    "text": f"{product[5]} {product[1]} - {price_formatted}",
                    "callback_data": f"product_{product[0]}"
                })

            buttons.append({"text": "💱 Сменить валюту", "callback_data": "change_currency"})
            buttons.append({"text": "« Назад", "callback_data": "catalog"})

        self.bot.edit_message_text(chat_id, message_id, text, self.create_keyboard(buttons, 1))

    def show_product_detail(self, chat_id, message_id, user_id, product_id):
        """Показывает детали товара с ценами в валюте пользователя и учетом скидки"""
        try:
            product = self.db.get_product(product_id)
            if not product:
                self.bot.edit_message_text(chat_id, message_id, "❌ Товар не найден")
                return

            user_currency = self.currency_system.get_user_currency(user_id)
            price_rub = product['price']

            # Проверяем скидку
            discount = self.gift_system.get_active_discount(user_id)
            discount_text = ""
            final_price = price_rub

            if discount:
                discount_amount = price_rub * discount['percent'] / 100
                final_price = price_rub - discount_amount
                discount_text = f"\n💎 <b>Со скидкой {discount['percent']}%:</b> <b>{self.format_price_for_user(user_id, final_price)}</b>"

            price_formatted = self.format_price_for_user(user_id, price_rub)

            # Конвертируем цену для отображения в выбранной валюте
            converted_price = self.currency_system.convert_price(price_rub, user_currency)

            # Проверяем, есть ли товар в избранном
            is_in_favorites = self.is_product_in_favorites(user_id, product_id)

            text = f"""🎮 <b>{product['name']}</b>

    📝 <b>Описание:</b>
    {product['description']}

    🏷️ <b>Статус:</b> {product['status']}
    📦 <b>Наличие:</b> {product['stock']} шт.
    🚚 <b>Доставка:</b> {product['delivery_time']}
    ⭐️ <b>Рейтинг:</b> {product.get('rating', '⭐️⭐️⭐️⭐️⭐️ (4.9/5)')}
    💵 <b>Цена:</b> <b>{price_formatted}</b>{discount_text}"""

            # Показываем оригинальную цену в рублях если валюта не RUB
            if user_currency != 'RUB':
                original_price = f"{price_rub}₽"
                text += f"\n💎 <b>Оригинальная цена:</b> {original_price}"

            text += f"\n\n💎 <b>Наши преимущества:</b>"

            # Добавляем преимущества магазина
            for benefit in BENEFITS[:3]:
                text += f"\n• {benefit}"

            # Добавляем статистику магазина
            text += f"\n\n📊 <b>Статистика магазина:</b>"
            text += f"\n• {ORDERS_COUNT}"
            text += f"\n• {HAPPY_CLIENTS}"
            text += f"\n• {SUCCESS_RATE}"

            buttons = [
                {"text": "🛒 В корзину", "callback_data": f"add_to_cart_{product_id}"},
                {"text": "💳 Купить сейчас", "callback_data": f"buy_{product_id}"},
            ]

            # Динамическая кнопка для избранного
            if is_in_favorites:
                buttons.append({"text": "❌ Удалить из избранного", "callback_data": f"remove_favorite_{product_id}"})
            else:
                buttons.append({"text": "⭐ В избранное", "callback_data": f"add_favorite_{product_id}"})

            buttons.append({"text": "💱 Сменить валюту", "callback_data": "change_currency"})
            buttons.append({"text": "« Назад", "callback_data": f"category_{product['category']}"})

            self.bot.edit_message_text(chat_id, message_id, text, self.create_keyboard(buttons, 2))

        except Exception as e:
            print(f"❌ Ошибка в show_product_detail: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки товара")

    def show_cart_command(self, chat_id, user_id):
        """Показывает корзину с ценами в валюте пользователя с учетом скидки"""
        try:
            cart_items = self.db.get_cart(user_id)
            user_currency = self.currency_system.get_user_currency(user_id)

            if not cart_items:
                text = """🛒 <b>ВАША КОРЗИНА</b>

    Корзина пуста.

    🛍️ <b>Добавьте товары из каталога!</b>"""
                buttons = [
                    {"text": "🛍️ В каталог", "callback_data": "catalog"},
                    {"text": "« Назад", "callback_data": "back_main"}
                ]
            else:
                text = f"🛒 <b>ВАША КОРЗИНА</b>\n\n"
                text += f"💱 <b>Валюта:</b> {self.currency_system.get_currency_display(user_currency)}\n\n"

                total_rub = 0

                for item in cart_items:
                    product_id, quantity, name, price_rub = item
                    item_total_rub = price_rub * quantity
                    total_rub += item_total_rub

                    price_formatted = self.format_price_for_user(user_id, price_rub)
                    item_total_formatted = self.format_price_for_user(user_id, item_total_rub)

                    text += f"🎮 {name}\n"
                    text += f"   💰 {price_formatted} × {quantity} = {item_total_formatted}\n\n"

                # Проверяем активную скидку
                discount = self.gift_system.get_active_discount(user_id)
                discount_text = ""
                final_total = total_rub

                if discount:
                    discount_amount = total_rub * discount['percent'] / 100
                    final_total = total_rub - discount_amount
                    discount_text = f"\n💎 <b>Скидка {discount['percent']}%:</b> -{self.format_price_for_user(user_id, discount_amount)}"

                total_formatted = self.format_price_for_user(user_id, total_rub)
                final_total_formatted = self.format_price_for_user(user_id, final_total)

                text += f"💵 <b>Итого: {total_formatted}</b>"
                text += discount_text
                text += f"\n💳 <b>К оплате: {final_total_formatted}</b>"

                buttons = [
                    [{"text": "💳 Оформить заказ", "callback_data": "checkout_cart"}],
                    [{"text": "🗑️ Очистить корзину", "callback_data": "clear_cart"}],
                ]

                # Добавляем информацию о скидке если есть
                if discount:
                    buttons.insert(0, [{"text": f"💎 Скидка {discount['percent']}% активна",
                                        "callback_data": "discount_info"}])

                buttons.extend([
                    [{"text": "💱 Сменить валюту", "callback_data": "change_currency"}],
                    [{"text": "🛍️ Продолжить покупки", "callback_data": "catalog"}],
                    [{"text": "« Назад", "callback_data": "back_main"}]
                ])

            self.bot.send_message(chat_id, text, self.create_keyboard(buttons, 2))

        except Exception as e:
            print(f"❌ Ошибка в show_cart_command: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки корзины")

    def show_payment_methods(self, chat_id, user_id, order_id, total_amount, steam_id=None):
        """Показывает методы оплаты с суммой в валюте пользователя"""
        user_currency = self.currency_system.get_user_currency(user_id)
        total_formatted = self.format_price_for_user(user_id, total_amount)

        text = f"""💳 <b>ВЫБОР СПОСОБА ОПЛАТА</b>

📦 <b>Заказ:</b> #{order_id}
💵 <b>Сумма к оплате:</b> {total_formatted}"""

        if user_currency != 'RUB':
            original_amount = f"{total_amount}₽"
            text += f"\n💎 <b>Оригинальная сумма:</b> {original_amount}"

        if steam_id:
            text += f"\n🎮 <b>Steam ID:</b> <code>{steam_id}</code>"

        text += "\n\n👇 <b>Выберите способ оплаты:</b>"

        buttons = []
        for method_key, method_name in self.payment_system.payment_methods.items():
            buttons.append({
                "text": method_name,
                "callback_data": f"pay_{method_key}_{order_id}"
            })

        # Сохраняем steam_id для использования при оплате
        if steam_id:
            self.user_states[f'{user_id}_steam_id'] = steam_id

        buttons.append({"text": "💱 Сменить валюту", "callback_data": "change_currency"})
        buttons.append({"text": "« Назад", "callback_data": "catalog"})

        self.bot.send_message(chat_id, text, self.create_keyboard(buttons, 2))

    # СТАРЫЕ ФУНКЦИИ (без изменений)
    def initialize_sample_data(self):
        # Добавляем админов
        try:
            self.db.conn.execute('INSERT OR IGNORE INTO admins (user_id) VALUES (?)', (7147234776,))
            self.db.conn.execute('INSERT OR IGNORE INTO admins (user_id) VALUES (?)', (1009948575,))
            print(f"✅ Администраторы добавлены")
        except Exception as e:
            print(f"❌ Ошибка добавления админа: {e}")

        self.db.conn.commit()

        # Добавляем тестовые товары с новыми статусами
        sample_products = [
            ('steam_100', '💰 Steam 100 руб', 'Пополнение кошелька Steam', 100, 'steam', AVAILABLE, 100,
             '⚡ МГНОВЕННАЯ ДОСТАВКА', 1, '⭐️⭐️⭐️⭐️⭐️ (4.9/5)'),
            ('steam_500', '💰 Steam 500 руб', 'Пополнение кошелька Steam', 500, 'steam', LIMITED, 5,
             '⚡ МГНОВЕННАЯ ДОСТАВКА', 1, '⭐️⭐️⭐️⭐️⭐️ (4.9/5)'),
            ('game_cyberpunk', '🎮 Cyberpunk 2077', 'Ключ активации для Steam', 1999, 'games', AVAILABLE, 10,
             '⚡ МГНОВЕННАЯ ДОСТАВКА', 1, '⭐️⭐️⭐️⭐️☆ (4.5/5)'),
            ('steam_1000', '💰 Steam 1000 руб', 'Пополнение кошелька Steam', 1000, 'steam', SOLD_OUT, 0,
             '⚡ МГНОВЕННАЯ ДОСТАВКА', 1, '⭐️⭐️⭐️⭐️⭐️ (4.9/5)'),
            ('game_gta5', '🎮 GTA V Premium', 'Ключ активации для Steam', 1499, 'games', PREORDER, 15,
             '⏰ ДОСТАВКА 1-2 ЧАСА', 1, '⭐️⭐️⭐️⭐️⭐️ (4.9/5)'),
        ]

        for product in sample_products:
            try:
                self.db.conn.execute('''
                    INSERT OR IGNORE INTO products 
                    (product_id, name, description, price, category, status, stock, delivery_time, is_active, rating)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', product)
            except Exception as e:
                print(f"❌ Ошибка добавления товара {product[0]}: {e}")

        self.db.conn.commit()

    def show_categories(self, chat_id, message_id, user_id):
        try:
            user_currency = self.currency_system.get_user_currency(user_id)
            currency_display = self.currency_system.get_currency_display(user_currency)

            text = f"""🏪 <b>{self.get_text(user_id, 'catalog')}</b>

    💱 <b>{self.get_text(user_id, 'currency')}:</b> {currency_display}

    Select category / Выберите категорию / Seleccione categoría:
    • 💰 <b>Steam wallet</b> - Balance top-up / Пополнение баланса / Recarga de saldo
    • 🎮 <b>Steam games</b> - Activation keys / Ключи активации / Claves de activación  
    • 💳 <b>Gift cards</b> - Universal cards / Универсальные карты / Tarjetas universales

    👇 <b>SELECT CATEGORY / ВЫБЕРИТЕ КАТЕГОРИЮ / SELECCIONE CATEGORÍA:</b>"""

            buttons = [
                {"text": "💰 Steam", "callback_data": "category_steam"},
                {"text": "🎮 Games / Игры / Juegos", "callback_data": "category_games"},
                {"text": "💳 Cards / Карты / Tarjetas", "callback_data": "category_cards"},
                {"text": "🌐 Language / Язык / Idioma", "callback_data": "change_language"},
                {"text": "💱 Currency / Валюта / Moneda", "callback_data": "change_currency"},
                {"text": f"« {self.get_text(user_id, 'back')}", "callback_data": "back_main"}
            ]

            if message_id:
                self.bot.edit_message_text(chat_id, message_id, text, self.create_keyboard(buttons, 2))
            else:
                self.bot.send_message(chat_id, text, self.create_keyboard(buttons, 2))
        except Exception as e:
            print(f"❌ Ошибка в show_categories: {e}")
            self.bot.send_message(chat_id, "❌ Error loading categories / Ошибка загрузки категорий")

    def is_product_in_favorites(self, user_id, product_id):
        """Проверяет, есть ли товар в избранном у пользователя"""
        try:
            cursor = self.db.conn.execute(
                'SELECT 1 FROM favorites WHERE user_id = ? AND product_id = ?',
                (user_id, product_id)
            )
            return cursor.fetchone() is not None
        except Exception as e:
            print(f"❌ Ошибка проверки избранного: {e}")
            return False

    def add_to_cart(self, chat_id, user_id, product_id):
        self.db.add_to_cart(user_id, product_id)
        cart_count = self.cart_system.get_cart_count(user_id)
        self.bot.send_message(chat_id, f"✅ Товар добавлен в корзину! 📦 ({cart_count})")

    def add_to_favorites(self, chat_id, user_id, product_id):
        try:
            self.db.add_to_favorites(user_id, product_id)
            self.bot.send_message(chat_id, "⭐ Товар добавлен в избранное!")
        except Exception as e:
            print(f"❌ Ошибка добавления в избранное: {e}")
            self.bot.send_message(chat_id, "❌ Не удалось добавить товар в избранное")

    def remove_from_favorites(self, chat_id, user_id, product_id):
        try:
            self.db.remove_from_favorites(user_id, product_id)
            self.bot.send_message(chat_id, "🗑️ Товар удален из избранного")
        except Exception as e:
            print(f"❌ Ошибка удаления из избранного: {e}")
            self.bot.send_message(chat_id, "❌ Не удалось удалить товар из избранного")

    def buy_product_directly(self, chat_id, user_id, product_id, callback_query_id):
        """Покупка товара напрямую (без корзины)"""
        product = self.db.get_product(product_id)
        if not product:
            self.bot.answer_callback_query(callback_query_id, "❌ Товар не найден", show_alert=True)
            return

        # Создаем заказ с одним товаром
        items = [{
            'product_id': product_id,
            'quantity': 1,
            'price': product['price']
        }]

        order_id, total_amount = self.db.create_order(user_id, items)
        self.ask_steam_id(chat_id, user_id, order_id, total_amount)
        self.bot.answer_callback_query(callback_query_id, "🆔 Введите Steam ID")

    def ask_steam_id(self, chat_id, user_id, order_id, total_amount):
        """Запрашивает Steam ID у пользователя"""
        self.user_states[user_id] = 'waiting_steam_id'
        self.user_states[f'{user_id}_order'] = order_id
        self.user_states[f'{user_id}_amount'] = total_amount

        text = f"""🎮 <b>ДОБАВЛЕНИЕ STEAM ID</b>

📦 <b>Заказ:</b> #{order_id}
💵 <b>Сумма:</b> {self.format_price_for_user(user_id, total_amount)}

🔢 <b>Пожалуйста, введите ваш Steam ID:</b>
• Откройте Steam
• Перейдите в профиль
• Скопируйте цифры из ссылки профиля
• Пример: <code>76561197960287930</code>

💡 <b>Это нужно для доставки товара!</b>"""

        self.bot.send_message(chat_id, text)

    def process_steam_id(self, chat_id, user_id, steam_id):
        """Обрабатывает введенный Steam ID"""
        if user_id not in self.user_states or self.user_states[user_id] != 'waiting_steam_id':
            return

        order_id = self.user_states.get(f'{user_id}_order')
        total_amount = self.user_states.get(f'{user_id}_amount')

        # Очищаем состояние
        del self.user_states[user_id]
        del self.user_states[f'{user_id}_order']
        del self.user_states[f'{user_id}_amount']

        if order_id and total_amount:
            self.show_payment_methods(chat_id, user_id, order_id, total_amount, steam_id)

    def process_payment_selection(self, chat_id, user_id, method, order_id, callback_query_id):
        """Обрабатывает выбор способа оплаты с учетом скидки"""
        print(f"🔹 Обработка выбора оплаты: method={method}, order_id={order_id}")

        order = self.db.get_order(order_id)
        if not order:
            self.bot.answer_callback_query(callback_query_id, "❌ Заказ не найден", show_alert=True)
            return

        # Получаем steam_id если есть
        steam_id = self.user_states.get(f'{user_id}_steam_id')
        if f'{user_id}_steam_id' in self.user_states:
            del self.user_states[f'{user_id}_steam_id']

        # Создаем платеж
        try:
            payment_result = self.payment_system.create_payment(user_id, order['total_amount'], method, order_id,
                                                                steam_id)
            print(f"🔹 Результат создания платежа: {payment_result}")

            if payment_result['status'] == 'completed':
                # Мгновенная выдача для баланса
                self.bot.send_message(chat_id, payment_result['message'])
                self._complete_order_instantly(user_id, order_id, steam_id)
            elif payment_result['status'] == 'failed':
                self.bot.send_message(chat_id, payment_result['message'])
            else:
                # Внешний платеж
                payment_id = payment_result['payment_id']
                text = payment_result['details']

                # Добавляем информацию о скидке если есть
                original_order = self.db.get_order(order_id)
                if original_order and 'original_amount' in original_order:
                    text += f"\n\n💎 <b>Скидка применена!</b>"
                    text += f"\n💰 Исходная сумма: {self.format_price_for_user(user_id, original_order['original_amount'])}"
                    text += f"\n💳 Со скидкой: {self.format_price_for_user(user_id, order['total_amount'])}"

                # Добавляем кнопки для подтверждения оплаты
                buttons = [
                    [{"text": "✅ Я ОПЛАТИЛ", "callback_data": f"confirm_payment_{payment_id}"}],
                    [{"text": "🛍️ В каталог", "callback_data": "catalog"}],
                    [{"text": "📦 Мои заказы", "callback_data": "my_orders"}]
                ]

                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})
                self.bot.answer_callback_query(callback_query_id, "✅ Инструкции по оплате отправлены")

        except Exception as e:
            print(f"❌ Ошибка при создании платежа: {e}")
            self.bot.answer_callback_query(callback_query_id, "❌ Ошибка при создании платежа", show_alert=True)
            self.bot.send_message(chat_id, "❌ Произошла ошибка при создании платежа")

    def _complete_order_instantly(self, user_id, order_id, steam_id=None):
        """Мгновенное выполнение заказа (для баланса)"""
        print(f"🔹 Мгновенное выполнение заказа: order_id={order_id}")

        try:
            order_items = self.db.get_order_items(order_id)

            delivery_text = """✅ <b>ЗАКАЗ ВЫПОЛНЕН!</b>

📦 <b>Заказ:</b> #{order_id}
💵 <b>Оплачено с баланса</b>

🎁 <b>Ваши товары:</b>\n"""

            for item in order_items:
                product = self.db.get_product(item[2])
                if product:
                    delivery_data = self.payment_checker._generate_delivery_data(product, item[3], steam_id)

                    # Сохраняем данные выдачи
                    self.db.save_delivery_data(order_id, product['product_id'], delivery_data)

                    delivery_text += f"\n🎮 <b>{product['name']}</b>\n"
                    for delivery in delivery_data:
                        delivery_text += f"• Код: <code>{delivery['code']}</code>\n"
                        if delivery['steam_id']:
                            delivery_text += f"• Steam ID: <code>{delivery['steam_id']}</code>\n"

            delivery_text += "\n💬 <b>Поддержка:</b> @your_manager"

            self.bot.send_message(user_id, delivery_text)
            self.db.update_order_status(order_id, 'completed')
            self.db.clear_cart(user_id)

            # Уведомляем админов о успешной оплате с баланса
            self._notify_admins_balance_payment(user_id, order_id)

        except Exception as e:
            print(f"❌ Ошибка в мгновенном выполнении заказа: {e}")

    def _notify_admins_balance_payment(self, user_id, order_id):
        """Уведомляет админов об оплате с баланса"""
        try:
            cursor = self.db.conn.execute('SELECT user_id FROM admins')
            admins = cursor.fetchall()

            user = self.db.get_user(user_id)
            order = self.db.get_order(order_id)

            if not user or not order:
                return

            text = f"""💰 <b>НОВАЯ ОПЛАТА С БАЛАНСА</b>

👤 <b>Пользователь:</b> {user['first_name']} (@{user['username'] or 'нет'})
📦 <b>Заказ:</b> #{order_id}
💵 <b>Сумма:</b> {order['total_amount']} руб.

✅ <b>Статус:</b> Оплачено с баланса"""

            for admin in admins:
                try:
                    self.bot.send_message(admin[0], text)
                except:
                    pass

        except Exception as e:
            print(f"❌ Ошибка уведомления админов: {e}")

    def show_balance(self, chat_id, message_id, user_id):
        balance_rub = self.balance_system.get_balance(user_id)
        user = self.db.get_user(user_id)
        ref_code = user['ref_code'] if user else "Ошибка"
        user_currency = self.currency_system.get_user_currency(user_id)

        balance_formatted = self.format_price_for_user(user_id, balance_rub)

        text = f"""💰 <b>ВАШ БАЛАНС</b>

💵 <b>Текущий баланс:</b> {balance_formatted}
💱 <b>Валюта:</b> {self.currency_system.get_currency_display(user_currency)}
🔗 <b>Реферальный код:</b> <code>{ref_code}</code>

💸 <b>Пополнить баланс:</b>
Переведите сумму на карту:
<code>2200 1234 5678 9012</code>

После оплаты отправьте скриншот в поддержку."""

        buttons = [
            {"text": "💳 Пополнить", "callback_data": "add_balance"},
            {"text": "💱 Сменить валюту", "callback_data": "change_currency"},
            {"text": "🔗 Рефералы", "callback_data": "referrals"},
            {"text": "« Назад", "callback_data": "back_main"}
        ]

        self.bot.edit_message_text(chat_id, message_id, text, self.create_keyboard(buttons, 2))

    def show_my_orders(self, chat_id, message_id, user_id):
        orders = self.db.get_user_orders(user_id)

        if not orders:
            text = """📦 <b>ИСТОРИЯ ЗАКАЗОВ</b>

У вас еще нет завершенных заказов.

🛍️ <b>Сделайте свой первый заказ!</b>"""
            buttons = [{"text": "🛍️ В каталог", "callback_data": "catalog"}]
        else:
            text = "<b>📦 ВАШИ ЗАКАЗЫ</b>\n\n"

            for order in orders:
                status_icons = {"pending": "⏳", "completed": "✅", "cancelled": "❌"}
                text += f"{status_icons.get(order[3], '📦')} <b>Заказ #{order[0]}</b>\n"
                text += f"💵 Сумма: {self.format_price_for_user(user_id, order[2])}\n"
                text += f"🔄 Статус: {order[3]}\n"
                text += f"📅 Дата: {order[4][:10]}\n\n"

            buttons = [
                {"text": "🔄 Обновить", "callback_data": "my_orders"},
                {"text": "« Назад", "callback_data": "back_main"}
            ]

        self.bot.edit_message_text(chat_id, message_id, text, self.create_keyboard(buttons, 2))

    def show_my_orders_command(self, chat_id, user_id):
        """Показывает заказы по команде /orders"""
        orders = self.db.get_user_orders(user_id)

        if not orders:
            text = """📦 <b>ИСТОРИЯ ЗАКАЗОВ</b>

У вас еще нет завершенных заказов.

🛍️ <b>Сделайте свой первый заказ!</b>"""
            buttons = [{"text": "🛍️ В каталог", "callback_data": "catalog"}]
        else:
            text = "<b>📦 ВАШИ ЗАКАЗЫ</b>\n\n"

            for order in orders:
                status_icons = {"pending": "⏳", "completed": "✅", "cancelled": "❌"}
                text += f"{status_icons.get(order[3], '📦')} <b>Заказ #{order[0]}</b>\n"
                text += f"💵 Сумма: {self.format_price_for_user(user_id, order[2])}\n"
                text += f"🔄 Статус: {order[3]}\n"
                text += f"📅 Дата: {order[4][:10]}\n\n"

            buttons = [
                {"text": "🔄 Обновить", "callback_data": "my_orders"},
                {"text": "« Назад", "callback_data": "back_main"}
            ]

        self.bot.send_message(chat_id, text, self.create_keyboard(buttons, 2))

    def show_favorites(self, chat_id, message_id, user_id):
        """Показывает избранные товары с кнопками удаления"""
        try:
            print(f"🔹 Загрузка избранного для пользователя {user_id}")
            favorites = self.db.get_favorites(user_id)
            print(f"🔹 Найдено избранных товаров: {len(favorites)}")

            if not favorites:
                text = """⭐ <b>ИЗБРАННЫЕ ТОВАРЫ</b>

У вас пока нет избранных товаров.

💡 <b>Добавляйте товары в избранное</b> 
чтобы не потерять и получать уведомления о скидках!"""
                buttons = [[{"text": "🛍️ В каталог", "callback_data": "catalog"}]]
            else:
                text = "⭐ <b>ВАШИ ИЗБРАННЫЕ ТОВАРЫ</b>\n\n"
                buttons = []

                for product in favorites:
                    # product - это кортеж, используем индексы
                    # [0] - product_id, [1] - name, [3] - price
                    price_formatted = self.format_price_for_user(user_id, product[3])
                    buttons.append([
                        {
                            "text": f"🎮 {product[1]} - {price_formatted}",
                            "callback_data": f"product_{product[0]}"
                        }
                    ])
                    buttons.append([
                        {
                            "text": "❌ Удалить из избранного",
                            "callback_data": f"remove_favorite_{product[0]}"
                        }
                    ])

                # Кнопка для очистки всех избранных
                buttons.append([{"text": "🗑️ Очистить все избранное", "callback_data": "clear_all_favorites"}])
                buttons.append([{"text": "« Назад", "callback_data": "back_main"}])

            keyboard = {"inline_keyboard": buttons}
            self.bot.edit_message_text(chat_id, message_id, text, keyboard)

        except Exception as e:
            print(f"❌ Ошибка в show_favorites: {e}")
            import traceback
            traceback.print_exc()
            self.bot.send_message(chat_id, "❌ Ошибка загрузки избранного")

    def show_favorites_command(self, chat_id, user_id):
            """Показывает избранное по команде /favorites"""
            try:
                favorites = self.db.get_favorites(user_id)

                if not favorites:
                    text = """⭐ <b>ИЗБРАННЫЕ ТОВАРЫ</b>

У вас пока нет избранных товаров.

💡 <b>Добавляйте товары в избранное</b> 
чтобы не потерять и получать уведомления о скидках!"""
                    buttons = [[{"text": "🛍️ В каталог", "callback_data": "catalog"}]]
                else:
                    text = "⭐ <b>ВАШИ ИЗБРАННЫЕ ТОВАРЫ</b>\n\n"
                    buttons = []

                    for product in favorites:
                        price_formatted = self.format_price_for_user(user_id, product[3])
                        buttons.append([
                            {
                                "text": f"🎮 {product[1]} - {price_formatted}",
                                "callback_data": f"product_{product[0]}"
                            }
                        ])
                        buttons.append([
                            {
                                "text": "❌ Удалить из избранного",
                                "callback_data": f"remove_favorite_{product[0]}"
                            }
                        ])

                    buttons.append([{"text": "🗑️ Очистить все избранное", "callback_data": "clear_all_favorites"}])
                    buttons.append([{"text": "« Назад", "callback_data": "back_main"}])

                keyboard = {"inline_keyboard": buttons}
                self.bot.send_message(chat_id, text, keyboard)

            except Exception as e:
                print(f"❌ Ошибка в show_favorites_command: {e}")
                self.bot.send_message(chat_id, "❌ Ошибка загрузки избранного")

    def checkout_cart(self, chat_id, user_id):
        """Оформление заказа из корзины с применением скидки"""
        cart_items = self.db.get_cart(user_id)

        if not cart_items:
            self.bot.send_message(chat_id, "❌ Корзина пуста!")
            return

        # Создаем заказ из корзины
        items = []
        total_amount = 0

        for item in cart_items:
            product_id, quantity, name, price = item
            items.append({
                'product_id': product_id,
                'quantity': quantity,
                'price': price
            })
            total_amount += price * quantity

        # Применяем скидку если есть
        discount = self.gift_system.get_active_discount(user_id)
        discount_amount = 0
        final_amount = total_amount

        if discount:
            discount_amount = total_amount * discount['percent'] / 100
            final_amount = total_amount - discount_amount

            # Уведомляем о применении скидки
            self.bot.send_message(chat_id,
                                  f"💎 <b>СКИДКА ПРИМЕНЕНА!</b>\n\n"
                                  f"💰 Сумма до скидки: {self.format_price_for_user(user_id, total_amount)}\n"
                                  f"🎁 Скидка {discount['percent']}%: -{self.format_price_for_user(user_id, discount_amount)}\n"
                                  f"💳 Итоговая сумма: {self.format_price_for_user(user_id, final_amount)}"
                                  )

        order_id, order_total = self.db.create_order(user_id, items)

        # Обновляем сумму заказа если была скидка
        if discount:
            self.db.conn.execute(
                'UPDATE orders SET total_amount = ? WHERE order_id = ?',
                (final_amount, order_id)
            )
            self.db.conn.commit()

        # Удаляем скидку после использования
        if discount:
            self.gift_system.remove_discount(user_id)
            self.bot.send_message(chat_id,
                                  f"✅ <b>Скидка использована!</b>\n\n"
                                  f"🎫 Промо-код: <code>{discount['code']}</code>\n"
                                  f"💎 Экономия: {self.format_price_for_user(user_id, discount_amount)}"
                                  )

        self.ask_steam_id(chat_id, user_id, order_id, final_amount)

    def clear_cart(self, chat_id, user_id):
            """Очистка корзины"""
            self.db.clear_cart(user_id)
            self.bot.send_message(chat_id, "🗑️ Корзина очищена!")

    def clear_all_favorites(self, chat_id, user_id):
            """Очищает все избранные товары"""
            try:
                favorites = self.db.get_favorites(user_id)
                if not favorites:
                    self.bot.send_message(chat_id, "⭐ В избранном и так пусто!")
                    return

                # Удаляем все избранные товары пользователя
                self.db.conn.execute('DELETE FROM favorites WHERE user_id = ?', (user_id,))
                self.db.conn.commit()

                self.bot.send_message(chat_id, "🗑️ Все товары удалены из избранного!")

            except Exception as e:
                print(f"❌ Ошибка очистки избранного: {e}")
                self.bot.send_message(chat_id, "❌ Не удалось очистить избранное")

    def share_referral_link(self, chat_id, user_id):
        """Поделиться реферальной ссылкой с готовым сообщением"""
        stats = self.ref_system.get_referral_stats(user_id)

        share_text = f"""🎮 <b>ПРИВЕТ! ДРУГ</b> 🎮

    Присоединяйся к крутому магазину игр и цифровых товаров! 

    🎁 <b>ПО МОЕЙ ССЫЛКЕ ТЫ ПОЛУЧИШЬ:</b>
    • Лучшие цены на игры и Steam-кошельки
    • Мгновенную доставку
    • Надежную поддержку 24/7
    • Бонус при регистрации!

    🔗 <b>Моя реферальная ссылка:</b>
    {stats['ref_link']}

    💎 Регистрируйся и получай крутые бонусы! 🚀"""

        # Кнопка для быстрой регистрации
        buttons = [[{"text": "🎮 ПЕРЕЙТИ В МАГАЗИН", "url": stats['ref_link']}]]

        self.bot.send_message(chat_id, share_text, {"inline_keyboard": buttons})

        # Подтверждение отправки
        self.bot.send_message(chat_id,
                              "✅ <b>Сообщение готово к отправке!</b>\n\n"
                              "📤 Просто скопируйте текст выше и отправьте друзьям в:\n"
                              "• Telegram\n• WhatsApp\n• VK\n• или другие мессенджеры\n\n"
                              "🔗 <b>Или нажмите кнопку выше для быстрого перехода</b>")

    def show_referrals(self, chat_id, message_id, user_id):
        stats = self.ref_system.get_referral_stats(user_id)

        text = f"""👥 <b>РЕФЕРАЛЬНАЯ СИСТЕМА</b>

    💼 <b>Ваша статистика:</b>
    • 👤 Приглашено пользователей: <b>{stats['ref_count']}</b>
    • 💰 Заработано с рефералов: <b>{self.format_price_for_user(user_id, stats['bonus_earned'])}</b>
    • 🔗 Ваш код: <code>{stats['ref_code']}</code>

    🎁 <b>Как это работает:</b>
    1. 🔗 Делитесь вашей реферальной ссылкой
    2. 👤 Друг регистрируется по вашей ссылке
    3. 💰 Вы получаете <b>50 руб.</b> сразу за регистрацию
    4. 💵 + <b>{self.ref_system.ref_bonus_percent}%</b> с каждой покупки реферала
    5. 📈 Бонусы начисляются автоматически

    🔗 <b>Ваша реферальная ссылка:</b>
    <code>{stats['ref_link']}</code>

    💡 <b>Просто отправьте эту ссылку друзьям!</b>"""

        buttons = [
            [{"text": "📤 Поделиться ссылкой", "callback_data": "share_ref"}],
            [{"text": "🧪 Протестировать ссылку", "callback_data": "test_ref_link"}],  # НОВАЯ КНОПКА
            [{"text": "📋 Мои рефералы", "callback_data": "my_referrals_list"}],
            [{"text": "💰 Мой баланс", "callback_data": "balance"}],
            [{"text": "💬 Как приглашать?", "callback_data": "ref_help"}],
            [{"text": "« Назад", "callback_data": "back_main"}]
        ]

        keyboard = {"inline_keyboard": buttons}
        self.bot.edit_message_text(chat_id, message_id, text, keyboard)

    def show_referrals_command(self, chat_id, user_id):
            """Показывает реферальную систему по команде /referrals"""
            stats = self.ref_system.get_referral_stats(user_id)

            text = f"""👥 <b>РЕФЕРАЛЬНАЯ СИСТЕМА</b>

💼 <b>Ваша статистика:</b>
• 👤 Приглашено пользователей: {stats['ref_count']}
• 💰 Заработано с рефералов: {self.format_price_for_user(user_id, stats['bonus_earned'])}
• 🔗 Ваш код: <code>{stats['ref_code']}</code>

🎁 <b>Как это работает:</b>
• Приглашайте друзей по вашей ссылке
• Получайте 10% от их первой покупки
• Бонусы начисляются на баланс мгновенно

🔗 <b>Ваша реферальная ссылка:</b>
<code>{stats['ref_link']}</code>"""

            buttons = [
                {"text": "📤 Поделиться", "callback_data": "share_ref"},
                {"text": "💰 Мой баланс", "callback_data": "balance"},
                {"text": "« Назад", "callback_data": "back_main"}
            ]

            self.bot.send_message(chat_id, text, self.create_keyboard(buttons, 2))

    def show_support(self, chat_id, message_id, user_id):
            text = """👨‍💻 <b>СЛУЖБА ПОДДЕРЖКИ</b>

По всем вопросам обращайтесь к @your_manager

⏰ <b>Время работы:</b> круглосуточно
🎯 <b>Время ответа:</b> 2-5 минут

<b>МЫ ПОМОЖЕМ С:</b>
• Выбором товара
• Оплатой и доставкой
• Решением проблем
• Возвратами и гарантией"""

            buttons = [
                {"text": "« Назад", "callback_data": "back_main"},
                {"text": "💬 Написать в поддержку", "url": "https://t.me/your_manager"}
            ]

            self.bot.edit_message_text(chat_id, message_id, text, self.create_keyboard(buttons, 2))

    def show_support_command(self, chat_id, user_id):
            """Показывает поддержку по команде /support"""
            text = """👨‍💻 <b>СЛУЖБА ПОДДЕРЖКИ</b>

По всем вопросам обращайтесь к @your_manager

⏰ <b>Время работы:</b> круглосуточно
🎯 <b>Время ответа:</b> 2-5 минут

<b>МЫ ПОМОЖЕМ С:</b>
• Выбором товара
• Оплатой и доставкой
• Решением проблем
• Возвратами и гарантией"""

            buttons = [
                {"text": "« Назад", "callback_data": "back_main"},
                {"text": "💬 Написать в поддержку", "url": "https://t.me/your_manager"}
            ]

            self.bot.send_message(chat_id, text, self.create_keyboard(buttons, 2))

    def show_check_payments_command(self, chat_id, user_id):
            """Показывает историю платежей по команде /check_payments"""
            try:
                # Получаем платежи пользователя
                cursor = self.db.conn.execute(
                    'SELECT * FROM payments WHERE user_id = ? ORDER BY created_at DESC LIMIT 10',
                    (user_id,)
                )
                payments = cursor.fetchall()

                if not payments:
                    text = """💳 <b>ИСТОРИЯ ПЛАТЕЖЕЙ</b>

У вас еще не было платежей.

💸 <b>Совершите первую покупку!</b>"""
                    buttons = [{"text": "🛍️ В каталог", "callback_data": "catalog"}]
                else:
                    text = "💳 <b>ВАШИ ПЛАТЕЖИ</b>\n\n"

                    for payment in payments:
                        status_icons = {
                            'pending': '⏳',
                            'completed': '✅',
                            'rejected': '❌',
                            'cancelled': '🚫'
                        }
                        status = payment[5]  # status
                        amount = payment[3]  # amount
                        method = payment[4]  # method
                        payment_id = payment[0]  # payment_id
                        created_at = payment[7]  # created_at

                        text += f"{status_icons.get(status, '📄')} <b>Платеж {payment_id[-8:]}</b>\n"
                        text += f"💵 Сумма: {self.format_price_for_user(user_id, amount)}\n"
                        text += f"💳 Метод: {method}\n"
                        text += f"🔄 Статус: {status}\n"
                        text += f"📅 Дата: {created_at[:16]}\n\n"

                    buttons = [
                        {"text": "🔄 Обновить", "callback_data": "check_payments"},
                        {"text": "« Назад", "callback_data": "back_main"}
                    ]

                self.bot.send_message(chat_id, text, self.create_keyboard(buttons, 2))

            except Exception as e:
                print(f"❌ Ошибка в show_check_payments_command: {e}")
                self.bot.send_message(chat_id, "❌ Ошибка загрузки истории платежей")

    def show_admin_panel(self, chat_id, user_id):
        if not self.db.is_admin(user_id):
            self.bot.send_message(chat_id, "❌ Доступ запрещен")
            return

        stats = self.db.get_stats()
        pending_payments = self.db.get_pending_payments()

        text = f"""⚙️ <b>АДМИН-ПАНЕЛЬ</b>

    📊 <b>СТАТИСТИКА:</b>
    • 👥 Всего пользователей: {stats['total_users']}
    • 📦 Заказов сегодня: {stats['orders_today']}
    • 💰 Выручка сегодня: {stats['revenue_today']} руб.
    • ⏳ Ожидающих платежей: {len(pending_payments)}

    🛠️ <b>ДОСТУПНЫЕ ДЕЙСТВИЯ:</b>"""

        buttons = [
            [{"text": "📊 Подробная статистика", "callback_data": "admin_stats"}],
            [{"text": "👥 Управление пользователями", "callback_data": "admin_users"}],
            [{"text": "👨‍💼 Администраторы", "callback_data": "admin_list"}],
            [{"text": "🛍️ Управление товарами", "callback_data": "admin_products"}],
            [{"text": "💳 Платежи", "callback_data": "admin_payments"}],
            [{"text": "💰 Пополнить баланс", "callback_data": "admin_add_balance"}],
            [{"text": "📢 Сделать рассылку", "callback_data": "admin_broadcast"}],
            [{"text": "🎁 Управление подарками", "callback_data": "admin_gifts"}],
            [{"text": "🧹 Очистить уведомления", "callback_data": "admin_clear_notifications"}],  # ★ НОВАЯ КНОПКА ★
            [{"text": "« Назад в меню", "callback_data": "back_main"}]
        ]

        self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

    def ask_balance_gift_details(self, chat_id, user_id):
        """Запрашивает детали для создания подарка баланса"""
        if not self.db.is_admin(user_id):
            return

        self.user_states[user_id] = 'waiting_balance_gift'
        self.bot.send_message(chat_id,
                              "💰 <b>СОЗДАНИЕ ПОДАРКА БАЛАНСА</b>\n\n"
                              "Введите данные в формате:\n"
                              "<code>СУММА ЛИМИТ_ИСПОЛЬЗОВАНИЙ ДНИ_ДЕЙСТВИЯ</code>\n\n"
                              "💡 <b>Пример:</b>\n"
                              "<code>100 5 30</code>\n\n"
                              "📝 <b>Расшифровка:</b>\n"
                              "• 100 - сумма пополнения (руб)\n"
                              "• 5 - лимит использований (0 = без лимита)\n"
                              "• 30 - срок действия (дней)")

    def ask_discount_gift_details(self, chat_id, user_id):
        """Запрашивает детали для создания подарка скидки"""
        if not self.db.is_admin(user_id):
            return

        self.user_states[user_id] = 'waiting_discount_gift'
        self.bot.send_message(chat_id,
                              "💎 <b>СОЗДАНИЕ ПОДАРКА СКИДКИ</b>\n\n"
                              "Введите данные в формате:\n"
                              "<code>ПРОЦЕНТ ЛИМИТ_ИСПОЛЬЗОВАНИЙ ДНИ_ДЕЙСТВИЯ</code>\n\n"
                              "💡 <b>Пример:</b>\n"
                              "<code>15 10 7</code>\n\n"
                              "📝 <b>Расшифровка:</b>\n"
                              "• 15 - процент скидки\n"
                              "• 10 - лимит использований (0 = без лимита)\n"
                              "• 7 - срок действия (дней)")

    def debug_keyboard(self, buttons_description):
        """Простая клавиатура для отладки"""
        print(f"🔧 DEBUG: Creating keyboard with {len(buttons_description)} rows")

        keyboard = {"inline_keyboard": []}
        for row in buttons_description:
            if isinstance(row, list):
                keyboard["inline_keyboard"].append(row)
            else:
                print(f"⚠️ Invalid row format: {row}")

        print(f"🔧 DEBUG: Final keyboard: {keyboard}")
        return keyboard

    def show_admin_gifts(self, chat_id, user_id):
        """Показывает админ-панель управления подарками"""
        if not self.db.is_admin(user_id):
            return

        # Статистика промо-кодов
        all_codes = self.db.get_all_promo_codes()
        active_codes = [code for code in all_codes if code[9] == 1]  # is_active
        used_codes = sum(code[5] for code in all_codes)  # used_count

        text = f"""🎁 <b>УПРАВЛЕНИЕ ПОДАРКАМИ</b>

    📊 <b>Статистика:</b>
    • 🎫 Всего кодов: {len(all_codes)}
    • ✅ Активных: {len(active_codes)}
    • 📈 Использовано: {used_codes} раз

    🛠️ <b>Доступные действия:</b>"""

        buttons = [
            [{"text": "📋 Список промо-кодов", "callback_data": "admin_promo_list"}],
            [{"text": "💰 Создать подарок баланса", "callback_data": "create_balance_gift"}],
            [{"text": "💎 Создать подарок скидки", "callback_data": "create_discount_gift"}],
            [{"text": "📊 Статистика подарков", "callback_data": "gifts_stats"}],
            [{"text": "« Назад в админ-панель", "callback_data": "admin_panel"}]
        ]

        self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

    def show_admin_promo_list(self, chat_id, user_id):
        """Показывает список всех промо-кодов"""
        if not self.db.is_admin(user_id):
            return

        try:
            promo_codes = self.db.get_all_promo_codes()

            if not promo_codes:
                text = "📋 <b>СПИСОК ПРОМО-КОДОВ</b>\n\nПромо-кодов пока нет."
            else:
                text = "📋 <b>СПИСОК ПРОМО-КОДОВ</b>\n\n"

                for code in promo_codes[:10]:  # Показываем первые 10
                    status = "✅" if code[9] else "❌"  # is_active
                    gift_type = "💰 Баланс" if code[1] == 'balance' else "💎 Скидка"
                    gift_value = f"{code[2]} руб." if code[1] == 'balance' else f"{code[3]}%"

                    text += f"{status} <code>{code[0]}</code> - {gift_type} {gift_value}\n"
                    text += f"   📊 Использован: {code[5]}/{code[4] if code[4] > 0 else '∞'} раз\n"
                    text += f"   📅 Создан: {code[8][:10]}\n\n"

            buttons = [
                [{"text": "💰 Создать подарок баланса", "callback_data": "create_balance_gift"}],
                [{"text": "💎 Создать подарок скидки", "callback_data": "create_discount_gift"}],
                [{"text": "« Назад", "callback_data": "admin_gifts"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

        except Exception as e:
            print(f"❌ Ошибка показа списка промо-кодов: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки списка промо-кодов")

    def show_gifts_stats(self, chat_id, user_id):
        """Показывает статистику подарков"""
        if not self.db.is_admin(user_id):
            return

        try:
            all_codes = self.db.get_all_promo_codes()
            active_codes = [code for code in all_codes if code[9] == 1]
            expired_codes = [code for code in all_codes if
                             code[6] and datetime.datetime.fromisoformat(code[6]) < datetime.datetime.now()]

            total_used = sum(code[5] for code in all_codes)
            balance_gifts = [code for code in all_codes if code[1] == 'balance']
            discount_gifts = [code for code in all_codes if code[1] == 'discount']

            text = f"""📊 <b>СТАТИСТИКА ПОДАРКОВ</b>

    🎫 <b>Общая статистика:</b>
    • Всего промо-кодов: {len(all_codes)}
    • Активных: {len(active_codes)}
    • Истекших: {len(expired_codes)}
    • Всего использований: {total_used}

    🎁 <b>По типам подарков:</b>
    • 💰 Подарки баланса: {len(balance_gifts)}
    • 💎 Подарки скидки: {len(discount_gifts)}

    💰 <b>Суммарная ценность:</b>
    • Выдано баланса: {sum(code[2] for code in balance_gifts)} руб.
    • Средняя скидка: {sum(code[3] for code in discount_gifts) / len(discount_gifts) if discount_gifts else 0:.1f}%"""

            buttons = [
                [{"text": "📋 Список кодов", "callback_data": "admin_promo_list"}],
                [{"text": "« Назад", "callback_data": "admin_gifts"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

        except Exception as e:
            print(f"❌ Ошибка показа статистики подарков: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки статистики")

    def show_admin_promo_list(self, chat_id, user_id):
        """Показывает список всех промо-кодов"""
        if not self.db.is_admin(user_id):
            return

        try:
            promo_codes = self.db.get_all_promo_codes()

            if not promo_codes:
                text = "📋 <b>СПИСОК ПРОМО-КОДОВ</b>\n\nПромо-кодов пока нет."
            else:
                text = "📋 <b>СПИСОК ПРОМО-КОДОВ</b>\n\n"

                for code in promo_codes[:10]:  # Показываем первые 10
                    status = "✅" if code[9] else "❌"  # is_active
                    gift_type = "💰 Баланс" if code[1] == 'balance' else "💎 Скидка"
                    gift_value = f"{code[2]} руб." if code[1] == 'balance' else f"{code[3]}%"

                    text += f"{status} <code>{code[0]}</code> - {gift_type} {gift_value}\n"
                    text += f"   📊 Использован: {code[5]}/{code[4] if code[4] > 0 else '∞'} раз\n"
                    text += f"   📅 Создан: {code[8][:10]}\n\n"

            buttons = [
                [{"text": "💰 Создать подарок баланса", "callback_data": "create_balance_gift"}],
                [{"text": "💎 Создать подарок скидки", "callback_data": "create_discount_gift"}],
                [{"text": "« Назад", "callback_data": "admin_gifts"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

        except Exception as e:
            print(f"❌ Ошибка показа списка промо-кодов: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки списка промо-кодов")

    def show_admin_stats(self, chat_id, user_id):
            """Показывает подробную статистику"""
            if not self.db.is_admin(user_id):
                return

            try:
                stats = self.db.get_stats()

                # Дополнительная статистика
                cursor = self.db.conn.execute('SELECT COUNT(*) FROM orders WHERE status = "completed"')
                completed_orders = cursor.fetchone()[0]

                cursor = self.db.conn.execute('SELECT SUM(total_amount) FROM orders WHERE status = "completed"')
                total_revenue = cursor.fetchone()[0] or 0

                cursor = self.db.conn.execute('SELECT COUNT(*) FROM payments WHERE status = "pending"')
                pending_payments = cursor.fetchone()[0]

                text = f"""📊 <b>ПОДРОБНАЯ СТАТИСТИКА</b>

👥 <b>Пользователи:</b>
• Всего пользователей: {stats['total_users']}
• Новых сегодня: {stats['orders_today']}

📦 <b>Заказы:</b>
• Всего завершено: {completed_orders}
• Сегодня: {stats['orders_today']} заказов

💰 <b>Финансы:</b>
• Выручка сегодня: {stats['revenue_today']} руб.
• Общая выручка: {total_revenue} руб.
• Ожидающих платежей: {pending_payments}

🔄 <b>Последнее обновление:</b> {datetime.datetime.now().strftime('%H:%M:%S')}"""

                buttons = [
                    [{"text": "🔄 Обновить", "callback_data": "admin_stats"}],
                    [{"text": "« Назад в админ-панель", "callback_data": "admin_panel"}]
                ]

                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

            except Exception as e:
                print(f"❌ Ошибка показа статистики: {e}")
                self.bot.send_message(chat_id, "❌ Ошибка загрузки статистики")

    def show_admin_users(self, chat_id, user_id):
            """Показывает меню управления пользователями"""
            if not self.db.is_admin(user_id):
                return

            text = """👥 <b>УПРАВЛЕНИЕ ПОЛЬЗОВАТЕЛЯМИ</b>

Выберите действие:"""

            buttons = [
                [{"text": "📋 Последние пользователи", "callback_data": "recent_users"}],
                [{"text": "🔍 Найти по username", "callback_data": "find_user_dialog"}],
                [{"text": "🔍 Найти по ID", "callback_data": "find_id_dialog"}],
                [{"text": "💰 Пополнить баланс", "callback_data": "admin_add_balance"}],
                [{"text": "📊 Общая статистика", "callback_data": "admin_stats"}],
                [{"text": "« Назад в админ-панель", "callback_data": "admin_panel"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

    def show_admin_products(self, chat_id, user_id):
            """Показывает меню управления товарами"""
            if not self.db.is_admin(user_id):
                return

            try:
                # Получаем статистику товаров
                cursor = self.db.conn.execute('SELECT COUNT(*) FROM products WHERE is_active = 1')
                active_products = cursor.fetchone()[0]

                cursor = self.db.conn.execute(
                    'SELECT COUNT(*) FROM products WHERE stock <= 5 AND stock > 0 AND is_active = 1')
                low_stock = cursor.fetchone()[0]

                cursor = self.db.conn.execute('SELECT COUNT(*) FROM products WHERE stock = 0 AND is_active = 1')
                out_of_stock = cursor.fetchone()[0]

                text = f"""🛍️ <b>УПРАВЛЕНИЕ ТОВАРАМИ</b>

📊 <b>Статистика:</b>
• Активных товаров: {active_products}
• 🟡 Мало осталось: {low_stock}
• 🔴 Нет в наличии: {out_of_stock}

💎 <b>Система статусов:</b>
{AVAILABLE} - Товар доступен
{SOLD_OUT} - Товар распродан  
{LIMITED} - Мало осталось
{PREORDER} - Предзаказ

👇 <b>Выберите действие:</b>"""

                buttons = [
                    [{"text": "📋 Список товаров", "callback_data": "admin_products_list"}],
                    [{"text": "🔄 Управление статусами", "callback_data": "product_status_management"}],
                    [{"text": "➕ Добавить товар", "callback_data": "add_product_dialog"}],
                    [{"text": "✏️ Редактировать товар", "callback_data": "edit_product_dialog"}],
                    [{"text": "📊 Статистика", "callback_data": "products_stats"}],
                    [{"text": "« Назад в админ-панель", "callback_data": "admin_panel"}]
                ]

                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

            except Exception as e:
                print(f"❌ Ошибка показа товаров: {e}")
                self.bot.send_message(chat_id, "❌ Ошибка загрузки товаров")

    def show_admin_payments(self, chat_id, user_id):
            """Показывает меню управления платежами"""
            if not self.db.is_admin(user_id):
                return

            try:
                pending_payments = self.db.get_pending_payments()

                # Получаем статистику по всем платежам
                cursor = self.db.conn.execute('SELECT COUNT(*) FROM payments')
                total_payments = cursor.fetchone()[0]

                cursor = self.db.conn.execute('SELECT COUNT(*) FROM payments WHERE status = "completed"')
                completed_payments = cursor.fetchone()[0]

                cursor = self.db.conn.execute('SELECT COUNT(*) FROM payments WHERE status = "rejected"')
                rejected_payments = cursor.fetchone()[0]

                text = f"""💳 <b>УПРАВЛЕНИЕ ПЛАТЕЖАМИ</b>

📊 <b>Статистика:</b>
• Всего платежей: {total_payments}
• ⏳ Ожидающих: {len(pending_payments)}
• ✅ Подтвержденных: {completed_payments}
• ❌ Отклоненных: {rejected_payments}

Выберите действие:"""

                buttons = []

                buttons = []

                # Добавляем кнопки для быстрого управления
                if pending_payments:
                    buttons.append([{"text": f"📋 Список ожидающих ({len(pending_payments)})",
                                     "callback_data": "pending_payments_list"}])

                    # Быстрые действия для первых 3 платежей
                    for payment in pending_payments[:3]:
                        user_info = self.db.get_user(payment[1])
                        username = user_info['username'] if user_info and user_info['username'] else "нет"

                        # КАЖДАЯ СТРОКА - ОТДЕЛЬНЫЙ СПИСОК
                        buttons.append([
                            {"text": f"✅ {payment[3]}р ({username})", "callback_data": f"confirm_payment_{payment[0]}"},
                            {"text": f"❌ Отклонить", "callback_data": f"reject_payment_{payment[0]}"}
                        ])

                # Остальные кнопки тоже в отдельных строках
                buttons.append([{"text": "🔄 Проверить платежи", "callback_data": "check_payments"}])
                buttons.append([{"text": "📊 Общая статистика", "callback_data": "payments_stats"}])
                buttons.append([{"text": "« Назад в админ-панель", "callback_data": "admin_panel"}])

                keyboard = {"inline_keyboard": buttons}
                self.bot.send_message(chat_id, text, keyboard)

            except Exception as e:
                print(f"❌ Ошибка показа платежей: {e}")
                self.bot.send_message(chat_id, "❌ Ошибка загрузки платежей")

            # ОБРАБОТКА CALLBACK ДЛЯ ВАЛЮТЫ И ВСЕХ ФУНКЦИЙ

    def create_safe_keyboard(self, button_rows):
        """Безопасное создание клавиатуры - принимает готовые строки кнопок"""
        return {"inline_keyboard": button_rows}

    def handle_callback(self, chat_id, message_id, user_id, data, callback_query_id):
        try:
            print(f"🔹 CALLBACK: chat_id={chat_id}, user_id={user_id}, data='{data}'")

            self.bot.answer_callback_query(callback_query_id)

            # 🔥 ДОБАВЛЕННЫЕ ОБРАБОТЧИКИ ДЛЯ СИСТЕМЫ ПОДАРКОВ
            if data == "admin_gifts":
                self.show_admin_gifts(chat_id, user_id)
            elif data == "admin_promo_list":
                self.show_admin_promo_list(chat_id, user_id)
            elif data == "create_balance_gift":
                self.ask_balance_gift_details(chat_id, user_id)
            elif data == "create_discount_gift":
                self.ask_discount_gift_details(chat_id, user_id)
            elif data == "gifts_stats":
                self.show_gifts_stats(chat_id, user_id)

            # В handle_callback добавьте:
            elif data == "discount_info":
                discount = self.gift_system.get_active_discount(user_id)
                if discount:
                    self.bot.send_message(chat_id,
                                          f"💎 <b>ВАША АКТИВНАЯ СКИДКА</b>\n\n"
                                          f"🎫 Промо-код: <code>{discount['code']}</code>\n"
                                          f"📊 Размер скидки: <b>{discount['percent']}%</b>\n"
                                          f"🛒 Действует на: <b>следующую покупку</b>\n\n"
                                          f"💰 <b>Скидка автоматически применится при оформлении заказа!</b>"
                                          )
                else:
                    self.bot.send_message(chat_id, "❌ У вас нет активных скидок")

            # Обработка смены валюты
            elif data == "change_currency":
                self.currency_system.show_currency_selection(chat_id, user_id, message_id)
            elif data.startswith("set_currency_"):
                currency_code = data.replace("set_currency_", "")
                if self.currency_system.set_user_currency(user_id, currency_code):
                    self.bot.answer_callback_query(callback_query_id,
                                                   f"✅ Валюта изменена на {self.currency_system.get_currency_display(currency_code)}")
                    # Возвращаемся в предыдущее меню
                    self.show_categories(chat_id, message_id, user_id)
                else:
                    self.bot.answer_callback_query(callback_query_id, "❌ Ошибка смены валюты")

            elif data.startswith("payment_details_"):
                payment_id = data.replace("payment_details_", "")
                self.show_payment_details(chat_id, user_id, payment_id)

            elif data == "detailed_profile":
                self.show_detailed_profile(chat_id, user_id)

            elif data == "test_ref_link":
                self.test_referral_link(chat_id, user_id)

            elif data == "personal_account":
                self.show_personal_account(chat_id, user_id, message_id)

            elif data == "change_language":
                self.language_system.show_language_selection(chat_id, user_id, message_id)

            elif data.startswith("set_language_"):
                language_code = data.replace("set_language_", "")
                if self.language_system.set_user_language(user_id, language_code):
                    language_name = self.language_system.get_language_display(language_code)
                    self.bot.answer_callback_query(callback_query_id, f"✅ Language changed to {language_name}")
                    # Показываем главное меню на новом языке
                    self.show_main_menu(chat_id, user_id, message_id)
                else:
                    self.bot.answer_callback_query(callback_query_id, "❌ Error changing language")

            elif data.startswith("user_profile_"):
                user_id_to_show = data.replace("user_profile_", "")
                self.show_user_profile(chat_id, user_id, user_id_to_show)

            elif data.startswith("order_details_"):
                order_id = data.replace("order_details_", "")
                self.show_order_details(chat_id, user_id, order_id)

            elif data == "my_referrals_list":
                self.show_my_referrals_list(chat_id, user_id, message_id)

            elif data == "ref_help":
                self.show_ref_help(chat_id, user_id, message_id)

            elif data == "admin_clear_notifications":
                self.clear_all_notifications(chat_id, user_id)

            elif data == "gift_menu":
                self.show_gifts_menu(chat_id, user_id)

            elif data == "activate_promo":
                self.ask_promo_code(chat_id, user_id)

            elif data == "my_gifts":
                self.show_my_gifts(chat_id, user_id)

            elif data == "gift_help":
                self.show_gift_help(chat_id, user_id)

            # Обработка основных кнопок меню
            elif data == "catalog":
                self.show_categories(chat_id, message_id, user_id)
            elif data == "add_balance":
                self.show_balance_command(chat_id, user_id)
            elif data == "checkout_cart":
                self.checkout_cart(chat_id, user_id)
            elif data == "clear_cart":
                self.clear_cart(chat_id, user_id)
            elif data == "share_ref":
                self.share_referral_link(chat_id, user_id)
            elif data == "check_payments":
                self.show_check_payments_command(chat_id, user_id)
            elif data == "balance":
                self.show_balance(chat_id, message_id, user_id)
            elif data == "my_orders":
                self.show_my_orders(chat_id, message_id, user_id)
            elif data == "favorites":
                self.show_favorites(chat_id, message_id, user_id)
            elif data == "referrals":
                self.show_referrals(chat_id, message_id, user_id)
            elif data == "support":
                self.show_support(chat_id, message_id, user_id)
            elif data == "back_main":
                welcome_text = "🎮 <b>МАГАЗИН ЦИФРОВЫХ ТОВАРОВ</b>\n\nГлавное меню"
                self.bot.edit_message_text(chat_id, message_id, welcome_text, self.get_main_menu(user_id))

            # Обработка категорий и товаров
            elif data.startswith("category_"):
                category = data.replace("category_", "")
                self.show_products(chat_id, message_id, user_id, category)
            elif data.startswith("product_"):
                product_id = data.replace("product_", "")
                self.show_product_detail(chat_id, message_id, user_id, product_id)
            elif data.startswith("add_to_cart_"):
                product_id = data.replace("add_to_cart_", "")
                self.add_to_cart(chat_id, user_id, product_id)

            # Обработка избранного
            elif data.startswith("add_favorite_"):
                product_id = data.replace("add_favorite_", "")
                self.add_to_favorites(chat_id, user_id, product_id)
                # Обновляем сообщение с товаром
                self.show_product_detail(chat_id, message_id, user_id, product_id)

            elif data.startswith("remove_favorite_"):
                product_id = data.replace("remove_favorite_", "")
                self.remove_from_favorites(chat_id, user_id, product_id)
                # Обновляем сообщение с товаром или списком избранного
                if "favorites" in data:
                    self.show_favorites(chat_id, message_id, user_id)
                else:
                    self.show_product_detail(chat_id, message_id, user_id, product_id)

            elif data == "clear_all_favorites":
                self.clear_all_favorites(chat_id, user_id)
                self.show_favorites(chat_id, message_id, user_id)

            elif data.startswith("buy_"):
                product_id = data.replace("buy_", "")
                self.buy_product_directly(chat_id, user_id, product_id, callback_query_id)

            # Обработка оплаты
            elif data.startswith("pay_"):
                parts = data.split("_")
                if len(parts) >= 3:
                    method = parts[1]
                    order_id = parts[2]
                    self.process_payment_selection(chat_id, user_id, method, order_id, callback_query_id)

            # Обработка подтверждения/отклонения платежей
            elif data.startswith("confirm_payment_"):
                payment_id = data.replace("confirm_payment_", "")
                if self.db.is_admin(user_id):
                    self.confirm_payment_manual(chat_id, user_id, payment_id)
                else:
                    self.process_payment_confirmation(chat_id, user_id, payment_id)

            elif data.startswith("reject_payment_"):
                payment_id = data.replace("reject_payment_", "")
                if self.db.is_admin(user_id):
                    self.reject_payment_manual(chat_id, user_id, payment_id)
                else:
                    self.bot.send_message(chat_id, "❌ Только администратор может отклонять платежи")

            # Обработка админ-панели
            elif data == "admin_panel":
                self.show_admin_panel(chat_id, user_id)
            elif data == "admin_stats":
                self.show_admin_stats(chat_id, user_id)
            elif data == "admin_users":
                self.show_admin_users(chat_id, user_id)
            elif data == "admin_list":
                self.show_admin_list(chat_id, user_id)
            elif data == "admin_products":
                self.show_admin_products(chat_id, user_id)
            elif data == "admin_payments":
                self.show_admin_payments(chat_id, user_id)
            elif data == "admin_add_balance":
                self.ask_user_id_for_balance(chat_id, user_id)
            elif data == "admin_broadcast":
                self.ask_broadcast_message(chat_id, user_id)
            elif data == "recent_users":
                self.show_recent_users(chat_id, user_id)
            elif data == "find_user_dialog":
                self.ask_find_username(chat_id, user_id)
            elif data == "find_id_dialog":
                self.ask_find_user_id(chat_id, user_id)
            elif data == "add_admin_dialog":
                self.ask_admin_id(chat_id, user_id, 'add')
            elif data == "remove_admin_dialog":
                self.ask_admin_id(chat_id, user_id, 'remove')
            elif data == "pending_payments_list":
                self.show_pending_payments_list(chat_id, user_id)
            elif data == "payments_stats":
                self.show_payments_stats(chat_id, user_id)

            # УПРАВЛЕНИЕ СТАТУСАМИ ТОВАРОВ
            elif data == "product_status_management":
                self.show_product_status_management(chat_id, user_id)
            elif data == "admin_products_list":
                self.show_admin_products_list(chat_id, user_id)
            elif data == "products_stats":
                self.show_products_stats(chat_id, user_id)
            elif data == "bulk_status_update":
                self.show_bulk_status_update(chat_id, user_id)

            # ОБРАБОТКА ИЗМЕНЕНИЯ СТАТУСОВ
            elif data.startswith("set_status_"):
                # Новый формат: set_status_{product_id}_{status}
                try:
                    # Разбираем данные: set_status_product_id_status
                    parts = data.split("_")
                    print(f"🔹 DEBUG set_status: parts={parts}")

                    if len(parts) >= 4:
                        # product_id - это все части между set_status и последней частью (status)
                        product_id = "_".join(parts[2:-1])  # Объединяем все части кроме первых двух и последней
                        status_key = parts[-1]  # Последняя часть - это статус

                        print(f"🔹 DEBUG: product_id='{product_id}', status_key='{status_key}'")

                        # Проверяем существование товара
                        product = self.db.get_product(product_id)
                        if not product:
                            self.bot.answer_callback_query(callback_query_id, "❌ Товар не найден")
                            return

                        # Проверяем валидность статуса
                        valid_statuses = ['available', 'sold_out', 'limited', 'preorder']
                        if status_key not in valid_statuses:
                            self.bot.answer_callback_query(callback_query_id, f"❌ Неизвестный статус: {status_key}")
                            return

                        # Обновляем статус товара
                        if self.update_product_status(chat_id, user_id, product_id, status_key):
                            self.bot.answer_callback_query(callback_query_id, f"✅ Статус обновлен на {status_key}")
                        else:
                            self.bot.answer_callback_query(callback_query_id, "❌ Ошибка обновления статуса")
                    else:
                        print(f"❌ Неправильный формат data: {data}")
                        self.bot.answer_callback_query(callback_query_id, "❌ Ошибка формата команды")


                except Exception as e:
                    print(f"❌ Ошибка в обработке set_status: {e}")
                    import traceback
                    traceback.print_exc()
                    self.bot.answer_callback_query(callback_query_id, "❌ Ошибка обработки команды")

            elif data.startswith("set_stock_"):
                product_id = data.replace("set_stock_", "")
                self.ask_product_stock(chat_id, user_id, product_id)

            elif data.startswith("edit_product_"):
                product_id = data.replace("edit_product_", "")
                self.show_edit_product_dialog(chat_id, user_id, product_id)

            elif data.startswith("delete_product_"):
                product_id = data.replace("delete_product_", "")
                self.delete_product_confirmation(chat_id, user_id, product_id)

            elif data.startswith("confirm_delete_"):
                product_id = data.replace("confirm_delete_", "")
                self.delete_product(chat_id, user_id, product_id)

            else:
                print(f"❌ Неизвестный callback data: {data}")
                self.bot.answer_callback_query(callback_query_id, "❌ Неизвестная команда", show_alert=True)

        except Exception as e:
            print(f"❌ Ошибка в callback: {e}")
            import traceback
            traceback.print_exc()
            self.bot.answer_callback_query(callback_query_id, "❌ Ошибка", show_alert=True)

    def show_personal_account(self, chat_id, user_id, message_id=None):
        """Показывает личный кабинет пользователя"""
        try:
            # Получаем данные пользователя
            user = self.db.get_user(user_id)
            if not user:
                self.bot.send_message(chat_id, "❌ Ошибка загрузки данных")
                return

            # Статистика заказов
            cursor = self.db.conn.execute(
                'SELECT COUNT(*), SUM(total_amount) FROM orders WHERE user_id = ? AND status = "completed"',
                (user_id,)
            )
            result = cursor.fetchone()
            orders_count = result[0] or 0
            total_spent = result[1] or 0

            # Статистика рефералов
            ref_stats = self.ref_system.get_referral_stats(user_id)

            # Избранное
            favorites_count = len(self.db.get_favorites(user_id))

            # Платежи
            cursor = self.db.conn.execute(
                'SELECT COUNT(*) FROM payments WHERE user_id = ? AND status = "completed"',
                (user_id,)
            )
            payments_count = cursor.fetchone()[0] or 0

            # Активная скидка
            discount = self.gift_system.get_active_discount(user_id)
            discount_text = f"💎 Активная скидка: {discount['percent']}%" if discount else "💎 Активных скидок нет"

            # Форматируем дату регистрации
            reg_date = user['registration_date']
            if reg_date:
                try:
                    reg_date = datetime.datetime.fromisoformat(reg_date).strftime("%d.%m.%Y %H:%M")
                except:
                    reg_date = "Неизвестно"

            # Создаем текст личного кабинета
            text = f"""👤 <b>ЛИЧНЫЙ КАБИНЕТ</b>

    📊 <b>ОБЩАЯ ИНФОРМАЦИЯ:</b>
    • 🆔 ID: <code>{user_id}</code>
    • 👤 Имя: {user['first_name']}
    • 📱 Username: @{user['username'] or 'не указан'}
    • 💰 Баланс: {self.format_price_for_user(user_id, user['balance'])}
    • 💱 Валюта: {self.currency_system.get_currency_display(user['currency'])}
    • 📅 Регистрация: {reg_date}

    💰 <b>ФИНАНСОВАЯ СТАТИСТИКА:</b>
    • 💳 Всего потрачено: {self.format_price_for_user(user_id, total_spent)}
    • 📦 Заказов: {orders_count}
    • 🎫 Платежей: {payments_count}
    • ⭐ Избранных товаров: {favorites_count}

    👥 <b>РЕФЕРАЛЬНАЯ СИСТЕМА:</b>
    • 👤 Приглашено: {ref_stats['ref_count']} чел.
    • 💰 Заработано: {self.format_price_for_user(user_id, ref_stats['bonus_earned'])}
    • 🔗 Код: <code>{ref_stats['ref_code']}</code>

    🎁 <b>БОНУСЫ И СКИДКИ:</b>
    • {discount_text}
    • 💰 Бонусных баллов: {user.get('loyalty_points', 0)} pts

    📈 <b>СТАТУС ПОКУПАТЕЛЯ:</b>
    {self._get_user_status_level(total_spent)}"""

            buttons = [
                [
                    {"text": "💰 Баланс", "callback_data": "balance"},
                    {"text": "📦 Заказы", "callback_data": "my_orders"}
                ],
                [
                    {"text": "⭐ Избранное", "callback_data": "favorites"},
                    {"text": "🎁 Подарки", "callback_data": "my_gifts"}
                ],
                [
                    {"text": "👥 Рефералы", "callback_data": "referrals"},
                    {"text": "💳 Платежи", "callback_data": "check_payments"}
                ],
                [
                    {"text": "🔄 Обновить", "callback_data": "personal_account"},
                    {"text": "💱 Валюта", "callback_data": "change_currency"}
                ],
                [
                    {"text": "« Назад", "callback_data": "back_main"}
                ]
            ]

            if message_id:
                self.bot.edit_message_text(chat_id, message_id, text, {"inline_keyboard": buttons})
            else:
                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

        except Exception as e:
            print(f"❌ Ошибка показа личного кабинета: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки личного кабинета")

    def _get_user_status_level(self, total_spent):
        """Определяет статус пользователя на основе потраченной суммы"""
        if total_spent >= 10000:
            return "🏆 VIP КЛИЕНТ (10,000+ руб.)\n• Приоритетная поддержка\n• Персональные скидки\n• Ранний доступ к новинкам"
        elif total_spent >= 5000:
            return "⭐️ ПОСТОЯННЫЙ КЛИЕНТ (5,000+ руб.)\n• Дополнительные бонусы\n• Специальные предложения"
        elif total_spent >= 1000:
            return "👍 АКТИВНЫЙ ПОКУПАТЕЛЬ (1,000+ руб.)\n• Надежный клиент\n• Стандартные бонусы"
        else:
            return "👋 НОВЫЙ КЛИЕНТ\n• Добро пожаловать!\n• Получите бонус за первую покупку"

    def ask_promo_code(self, chat_id, user_id):
                """Запрашивает промо-код у пользователя"""
                self.user_states[user_id] = 'waiting_promo_code'
                self.bot.send_message(chat_id,
                                      "🎫 <b>АКТИВАЦИЯ ПРОМО-КОДА</b>\n\n"
                                      "Введите ваш промо-код:\n\n"
                                      "💡 <b>Пример:</b>\n"
                                      "<code>ABCD1234</code>\n\n"
                                      "Или используйте команду:\n"
                                      "<code>/promo ВАШ_КОД</code>")

    def show_gift_help(self, chat_id, user_id):
                """Показывает справку по системе подарков"""
                text = """💎 <b>ПОМОЩЬ ПО СИСТЕМЕ ПОДАРКОВ</b>

            🎫 <b>Как активировать промо-код:</b>
            1. Получите промо-код от друга или администрации
            2. Отправьте: <code>/promo ВАШ_КОД</code>
            3. Получите подарок мгновенно!

            🎁 <b>Какие бывают подарки:</b>
            • 💰 Пополнение баланса
            • 💎 Скидки на покупки
            • 🎮 Бесплатные товары

            📋 <b>Где взять промо-коды:</b>
            • 🎉 Акции и розыгрыши
            • 👥 От друзей по реферальной системе  
            • 💬 От администрации в чатах

            🔗 <b>Ограничения:</b>
            • Один промо-код можно использовать только 1 раз
            • У каждого кода есть срок действия
            • Некоторые коды имеют ограничение по количеству использований

            💡 <b>Следите за новостями чтобы не пропустить подарки!</b>"""

                buttons = [
                    [{"text": "🎫 Активировать промо-код", "callback_data": "activate_promo"}],
                    [{"text": "📋 Мои подарки", "callback_data": "my_gifts"}],
                    [{"text": "« Назад", "callback_data": "gift_menu"}]
                ]

                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

            # ОБРАБОТКА СООБЩЕНИЙ

    def handle_message(self, chat_id, user_id, username, first_name, text):
        """Обработка входящих сообщений"""
        try:
            # Логируем тип сообщения
            if text.startswith('/start'):
                print(f"🔹 /start от user_id={user_id}, username=@{username}")
            else:
                print(f"🔹 СООБЩЕНИЕ: user_id={user_id}, text='{text}'")

            # Проверяем, новый ли это пользователь
            user_exists = self.db.get_user(user_id)

            # Обработка реферальной ссылки в команде /start
            # 🔥 УЛУЧШЕННАЯ ОБРАБОТКА РЕФЕРАЛЬНЫХ ССЫЛОК
            referred_by = None
            if len(text.split()) > 1:
                ref_code = text.split()[1]
                print(f"🔗 Реферальная ссылка: код {ref_code} от пользователя {user_id}")

                # Проверяем код и обрабатываем реферала
                referrer_id = self.db.get_user_by_ref_code(ref_code)
                if referrer_id and referrer_id != user_id:
                    referred_by = referrer_id
                    print(f"✅ Найден реферер: {referrer_id} для пользователя {user_id}")

                    # Обрабатываем реферала
                    success = self.ref_system.process_referral(user_id, ref_code)
                    if success:
                        print(f"🎉 Реферал успешно обработан: {user_id} -> {referrer_id}")
                    else:
                        print(f"⚠️ Реферал не обработан: {user_id}")
                elif ref_code:
                    print(f"❌ Реферальный код не найден или ссылка на себя: {ref_code}")

            # Создаем пользователя если его нет
            ref_code = self.db.create_user(user_id, username, first_name, referred_by)

            # ОБРАБОТКА КОМАНД
            if text.startswith('/start'):
                # Только для новых пользователей показываем полное приветствие
                if not user_exists:
                    welcome_text = f"""🎮 <b>МАГАЗИН ЦИФРОВЫХ ТОВАРОВ</b>

    Добро пожаловать в наш магазин! 🎮

    🔗 <b>Ваш реферальный код:</b> <code>{ref_code}</code>
    💱 <b>Валюта:</b> {self.currency_system.get_currency_display(self.currency_system.get_user_currency(user_id))}

    Приглашайте друзей и получайте бонусы!

    👇 <b>ВЫБЕРИТЕ ДЕЙСТВИЕ:</b>"""

                    self.bot.send_message(chat_id, welcome_text, self.get_main_menu(user_id))

            elif text == "/catalog":
                self.show_categories_command(chat_id, user_id)
            elif text == "/balance":
                self.show_balance_command(chat_id, user_id)
            elif text == "/orders":
                self.show_my_orders_command(chat_id, user_id)
            elif text == "/favorites":
                self.show_favorites_command(chat_id, user_id)
            elif text == "/cart" or text == "/корзина":
                self.show_cart_command(chat_id, user_id)
            elif text == "/referrals":
                self.show_referrals_command(chat_id, user_id)
            elif text == "/currency" or text == "/валюта":
                self.currency_system.show_currency_selection(chat_id, user_id)
            elif text == "/support":
                self.show_support_command(chat_id, user_id)
            elif text == "/check_payments":
                self.show_check_payments_command(chat_id, user_id)
            elif text == "/gift" or text == "🎁 Подарки":
                self.show_gifts_menu(chat_id, user_id)
            elif text == "/language" or text == "/lang" or text == "🌐 Язык" or text.startswith("/setlang"):
                self.language_system.show_language_selection(chat_id, user_id)
            elif text.startswith("/promo "):
                code = text.replace("/promo ", "").strip().upper()
                self.apply_promo_code(chat_id, user_id, code)
            elif text == "/my_gifts":
                self.show_my_gifts(chat_id, user_id)
            elif text == "/admin":
                if self.db.is_admin(user_id):
                    self.show_admin_panel(chat_id, user_id)
                else:
                    self.bot.send_message(chat_id, "❌ Доступ запрещен")
            elif text == "/menu":
                welcome_text = "🎮 <b>МАГАЗИН ЦИФРОВЫХ ТОВАРОВ</b>\n\nГлавное меню"
                self.bot.send_message(chat_id, welcome_text, self.get_main_menu(user_id))

            # Обработка команды /addbalance
            elif text.startswith('/addbalance') and self.db.is_admin(user_id):
                print(f"🔹 АДМИН КОМАНДА: {text}")
                # Формат: /addbalance USERID AMOUNT
                parts = text.split()
                if len(parts) == 3:
                    try:
                        target_user_id = int(parts[1])
                        amount = int(parts[2])
                        self.add_balance_to_user(chat_id, user_id, target_user_id, amount)
                    except ValueError:
                        self.bot.send_message(chat_id, "❌ Неверный формат. Используйте: /addbalance USER_ID AMOUNT")
                else:
                    self.bot.send_message(chat_id, "❌ Неверный формат. Используйте: /addbalance USER_ID AMOUNT")

            # Обработка команды /finduser
            elif text.startswith('/finduser') and self.db.is_admin(user_id):
                # Формат: /finduser @username
                parts = text.split()
                if len(parts) == 2:
                    username = parts[1]
                    self.find_user_by_username(chat_id, user_id, username)
                else:
                    self.bot.send_message(chat_id, "❌ Используйте: /finduser @username")

            # Обработка команды /clear_notifications
            elif text == "/clear_notifications" and self.db.is_admin(user_id):
                self.clear_all_notifications(chat_id, user_id)

            elif text == "/myid":
                self.bot.send_message(chat_id, f"""
    👤 <b>ВАШИ ДАННЫЕ</b>

    🆔 <b>Ваш ID:</b> <code>{user_id}</code>
    👤 <b>Имя:</b> {first_name}
    📱 <b>Username:</b> @{username if username else 'Не указан'}

    💡 <b>Этот ID нужно сообщить администратору</b>
                """)

            # Обработка состояний админ-панели
            elif user_id in self.user_states:
                state = self.user_states[user_id]
                if state == 'waiting_find_username':
                    # Обработка поиска по username
                    if text:
                        self.find_user_by_username(chat_id, user_id, text)
                        del self.user_states[user_id]
                    else:
                        self.bot.send_message(chat_id, "❌ Введите username")

                elif state == 'waiting_find_user_id':
                    # Обработка поиска по ID
                    if text and text.isdigit():
                        target_user_id = int(text)
                        self.find_user_by_id(chat_id, user_id, target_user_id)
                        del self.user_states[user_id]
                    else:
                        self.bot.send_message(chat_id, "❌ Неверный формат ID. Введите только цифры")

                elif state == 'waiting_user_id_for_balance':
                    # Обработка пополнения баланса
                    parts = text.split()
                    if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
                        target_user_id = int(parts[0])
                        amount = int(parts[1])
                        self.add_balance_to_user(chat_id, user_id, target_user_id, amount)
                        del self.user_states[user_id]
                    else:
                        self.bot.send_message(chat_id, "❌ Неверный формат. Используйте: <code>USER_ID СУММА</code>")

                elif state == 'waiting_broadcast_message':
                    # Обработка рассылки
                    if text:
                        self.send_broadcast(chat_id, user_id, text)
                        del self.user_states[user_id]
                    else:
                        self.bot.send_message(chat_id, "❌ Введите сообщение для рассылки")

                elif text == "/profile" or text == "/личныйкабинет" or text == "👤 Личный кабинет":
                    self.show_personal_account_command(chat_id, user_id)

                elif state.startswith('waiting_admin_id_'):
                    # Обработка ввода ID админа
                    action = state.replace('waiting_admin_id_', '')
                    if text.isdigit():
                        target_id = int(text)
                        if action == 'add':
                            self.add_admin(chat_id, user_id, target_id)
                        else:
                            self.remove_admin(chat_id, user_id, target_id)
                        # Очищаем состояние
                        del self.user_states[user_id]
                    else:
                        self.bot.send_message(chat_id, "❌ Неверный формат ID. Введите только цифры")

                elif state == 'waiting_steam_id':
                    # Обработка Steam ID от пользователя
                    if text.isdigit() and len(text) >= 10:
                        self.process_steam_id(chat_id, user_id, text)
                    else:
                        self.bot.send_message(chat_id,
                                              "❌ Неверный формат Steam ID. Пожалуйста, введите только цифры (минимум 10 символов).")

                elif state.startswith('waiting_payment_confirm_'):
                    # Обработка подтверждения платежа пользователем
                    payment_id = state.replace('waiting_payment_confirm_', '')
                    if text.lower() in ['да', 'yes', '✅', 'оплатил', 'я оплатил']:
                        # Просто подтверждаем, что пользователь оплатил
                        self.bot.send_message(chat_id,
                                              "✅ Спасибо! Администратор проверяет ваш платеж. Вы получите уведомление когда платеж будет подтвержден.")
                        del self.user_states[user_id]

                        # Уведомляем админов о том, что пользователь подтвердил оплату
                        self._notify_admins_payment_confirmed(payment_id, user_id)
                    else:
                        self.bot.send_message(chat_id,
                                              "Если вы оплатили, нажмите кнопку '✅ Я ОПЛАТИЛ' или напишите 'оплатил'")

                # ДОБАВЛЕННАЯ ОБРАБОТКА ДЛЯ УПРАВЛЕНИЯ СТАТУСАМИ ТОВАРОВ
                elif state.startswith('waiting_stock_'):
                    # Обработка ввода количества товара
                    product_id = state.replace('waiting_stock_', '')
                    if text.isdigit():
                        stock = int(text)
                        if self.db.update_product_stock(product_id, stock):
                            self.bot.send_message(chat_id, f"✅ Количество товара обновлено: {stock} шт.")
                            # Обновляем список товаров
                            self.show_admin_products_list(chat_id, user_id)
                        else:
                            self.bot.send_message(chat_id, "❌ Ошибка обновления количества")
                        del self.user_states[user_id]
                    else:
                        self.bot.send_message(chat_id, "❌ Введите число")

                elif state.startswith('waiting_product_name_'):
                    # Обработка ввода названия товара
                    product_id = state.replace('waiting_product_name_', '')
                    if text:
                        if self.db.update_product_name(product_id, text):
                            self.bot.send_message(chat_id, f"✅ Название товара обновлено: {text}")
                            self.show_admin_products_list(chat_id, user_id)
                        else:
                            self.bot.send_message(chat_id, "❌ Ошибка обновления названия")
                        del self.user_states[user_id]
                    else:
                        self.bot.send_message(chat_id, "❌ Введите название товара")

                elif state.startswith('waiting_product_price_'):
                    # Обработка ввода цены товара
                    product_id = state.replace('waiting_product_price_', '')
                    if text.isdigit():
                        price = int(text)
                        if self.db.update_product_price(product_id, price):
                            self.bot.send_message(chat_id, f"✅ Цена товара обновлена: {price} руб.")
                            self.show_admin_products_list(chat_id, user_id)
                        else:
                            self.bot.send_message(chat_id, "❌ Ошибка обновления цены")
                        del self.user_states[user_id]
                    else:
                        self.bot.send_message(chat_id, "❌ Введите число (цену в рублях)")

                elif state.startswith('waiting_product_description_'):
                    # Обработка ввода описания товара
                    product_id = state.replace('waiting_product_description_', '')
                    if text:
                        if self.db.update_product_description(product_id, text):
                            self.bot.send_message(chat_id, f"✅ Описание товара обновлено")
                            self.show_admin_products_list(chat_id, user_id)
                        else:
                            self.bot.send_message(chat_id, "❌ Ошибка обновления описания")
                        del self.user_states[user_id]
                    else:
                        self.bot.send_message(chat_id, "❌ Введите описание товара")

                elif state.startswith('waiting_delivery_'):
                    # Обработка ввода времени доставки
                    product_id = state.replace('waiting_delivery_', '')
                    if text:
                        # Обновляем время доставки в базе данных
                        try:
                            self.db.conn.execute(
                                'UPDATE products SET delivery_time = ?, updated_at = ? WHERE product_id = ?',
                                (text, datetime.datetime.now().isoformat(), product_id)
                            )
                            self.db.conn.commit()
                            self.bot.send_message(chat_id, f"✅ Время доставки обновлено: {text}")
                            # Обновляем список товаров
                            self.show_admin_products_list(chat_id, user_id)
                        except Exception as e:
                            print(f"❌ Ошибка обновления времени доставки: {e}")
                            self.bot.send_message(chat_id, "❌ Ошибка обновления времени доставки")
                        del self.user_states[user_id]
                    else:
                        self.bot.send_message(chat_id, "❌ Введите время доставки")

                # ★★★ НОВЫЕ СОСТОЯНИЯ ДЛЯ СИСТЕМЫ ПОДАРКОВ ★★★
                elif state == 'waiting_promo_code':
                    if text:
                        # Убираем команду если есть
                        if text.startswith('/promo '):
                            code = text.replace('/promo ', '').strip().upper()
                        else:
                            code = text.strip().upper()

                        self.apply_promo_code(chat_id, user_id, code)
                        del self.user_states[user_id]
                    else:
                        self.bot.send_message(chat_id, "❌ Введите промо-код")

                elif state == 'waiting_balance_gift':
                    if text:
                        parts = text.split()
                        if len(parts) == 3:
                            try:
                                amount = int(parts[0])
                                usage_limit = int(parts[1])
                                days = int(parts[2])

                                code = self.gift_system.create_gift_balance(
                                    amount=amount,
                                    usage_limit=usage_limit,
                                    expires_days=days,
                                    created_by=user_id
                                )

                                if code:
                                    self.bot.send_message(chat_id,
                                                          f"✅ <b>ПОДАРОК СОЗДАН!</b>\n\n"
                                                          f"💰 Сумма: {amount} руб.\n"
                                                          f"🎫 Промо-код: <code>{code}</code>\n"
                                                          f"📊 Лимит: {usage_limit if usage_limit > 0 else 'безлимит'} использований\n"
                                                          f"📅 Действует: {days} дней\n\n"
                                                          f"🔗 <b>Отправьте этот код друзьям!</b>")
                                else:
                                    self.bot.send_message(chat_id, "❌ Ошибка создания промо-кода")

                            except ValueError:
                                self.bot.send_message(chat_id, "❌ Неверный формат. Используйте только числа")
                        else:
                            self.bot.send_message(chat_id, "❌ Неверный формат. Нужно 3 числа через пробел")

                        del self.user_states[user_id]

                elif state == 'waiting_discount_gift':
                    if text:
                        parts = text.split()
                        if len(parts) == 3:
                            try:
                                percent = int(parts[0])
                                usage_limit = int(parts[1])
                                days = int(parts[2])

                                if percent <= 0 or percent > 100:
                                    self.bot.send_message(chat_id, "❌ Процент скидки должен быть от 1 до 100")
                                    return

                                code = self.gift_system.create_gift_discount(
                                    percent=percent,
                                    usage_limit=usage_limit,
                                    expires_days=days,
                                    created_by=user_id
                                )

                                if code:
                                    self.bot.send_message(chat_id,
                                                          f"✅ <b>ПОДАРОК СОЗДАН!</b>\n\n"
                                                          f"💎 Скидка: {percent}%\n"
                                                          f"🎫 Промо-код: <code>{code}</code>\n"
                                                          f"📊 Лимит: {usage_limit if usage_limit > 0 else 'безлимит'} использований\n"
                                                          f"📅 Действует: {days} дней\n\n"
                                                          f"🔗 <b>Отправьте этот код друзьям!</b>")
                                else:
                                    self.bot.send_message(chat_id, "❌ Ошибка создания промо-кода")

                            except ValueError:
                                self.bot.send_message(chat_id, "❌ Неверный формат. Используйте только числа")
                        else:
                            self.bot.send_message(chat_id, "❌ Неверный формат. Нужно 3 числа через пробел")

                        del self.user_states[user_id]

                else:
                    # Если состояние не распознано, очищаем его
                    del self.user_states[user_id]
                    self.bot.send_message(chat_id, "❌ Неизвестное состояние, очищено")

            else:
                # Если сообщение не распознано, показываем главное меню
                self.bot.send_message(chat_id, "Используйте меню для навигации 🎮", self.get_main_menu(user_id))

        except Exception as e:
            print(f"❌ Ошибка в handle_message: {e}")
            self.bot.send_message(chat_id, "❌ Произошла ошибка при обработке сообщения")

    def test_referral_link(self, chat_id, user_id):
        """Тестирует реферальную ссылку"""
        stats = self.ref_system.get_referral_stats(user_id)

        text = f"""🔗 <b>ТЕСТ РЕФЕРАЛЬНОЙ ССЫЛКИ</b>

    📊 <b>Ваша ссылка:</b>
    <code>{stats['ref_link']}</code>

    ✅ <b>Статус:</b> Ссылка активна и готова к использованию

    🧪 <b>Как проверить:</b>
    1. Откройте ссылку в браузере
    2. Должен открыться Telegram с вашим ботом
    3. В сообщении будет ваш реферальный код

    ⚠️ <b>Если ссылка не работает:</b>
    • Убедитесь что бот имеет username
    • Проверьте правильность ссылки
    • Обратитесь к администратору"""

        # Кнопка для тестирования ссылки
        buttons = [
            [{"text": "🧪 ПРОТЕСТИРОВАТЬ ССЫЛКУ", "url": stats['ref_link']}],
            [{"text": "📤 Поделиться", "callback_data": "share_ref"}],
            [{"text": "« Назад", "callback_data": "referrals"}]
        ]

        self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

    def show_personal_account_command(self, chat_id, user_id):
        """Показывает личный кабинет по команде"""
        self.show_personal_account(chat_id, user_id)

    def show_payments_stats(self, chat_id, user_id):
            """Показывает статистику платежей"""
            if not self.db.is_admin(user_id):
                return

            try:
                # Статистика по статусам
                cursor = self.db.conn.execute('SELECT status, COUNT(*) FROM payments GROUP BY status')
                status_stats = cursor.fetchall()

                # Статистика по методам оплаты
                cursor = self.db.conn.execute('SELECT method, COUNT(*) FROM payments GROUP BY method')
                method_stats = cursor.fetchall()

                # Общая сумма завершенных платежей
                cursor = self.db.conn.execute('SELECT SUM(amount) FROM payments WHERE status = "completed"')
                total_revenue = cursor.fetchone()[0] or 0

                text = f"""📊 <b>СТАТИСТИКА ПЛАТЕЖЕЙ</b>

💰 <b>Общая выручка:</b> {total_revenue} руб.

📈 <b>По статусам:</b>"""

                for status, count in status_stats:
                    status_icon = {
                        'pending': '⏳',
                        'completed': '✅',
                        'rejected': '❌',
                        'cancelled': '🚫'
                    }.get(status, '📄')
                    text += f"\n{status_icon} {status}: {count}"

                text += "\n\n💳 <b>По методам оплаты:</b>"

                for method, count in method_stats:
                    method_name = {
                        'card': '💳 Карта',
                        'sbp': '📱 СБП',
                        'yoomoney': '👛 ЮMoney',
                        'balance': '💰 Баланс'
                    }.get(method, method)
                    text += f"\n{method_name}: {count}"

                buttons = [
                    [{"text": "🔄 Обновить", "callback_data": "payments_stats"}],
                    [{"text": "« Назад к платежам", "callback_data": "admin_payments"}]
                ]

                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

            except Exception as e:
                print(f"❌ Ошибка показа статистики платежей: {e}")
                self.bot.send_message(chat_id, "❌ Ошибка загрузки статистики")

    def show_gifts_menu(self, chat_id, user_id):
        """Показывает меню подарков"""
        text = """🎁 <b>СИСТЕМА ПОДАРКОВ</b>

    💎 <b>Что вы можете сделать:</b>
    • 🎫 Активировать промо-код и получить подарок
    • 📋 Посмотреть свои полученные подарки
    • 🎁 Создать подарок для друга (в разработке)

    ✨ <b>Как активировать промо-код:</b>
    Отправьте команду: <code>/promo КОД</code>

    👇 <b>Выберите действие:</b>"""

        buttons = [
            [{"text": "🎫 Активировать промо-код", "callback_data": "activate_promo"}],
            [{"text": "📋 Мои подарки", "callback_data": "my_gifts"}],
            [{"text": "💬 Помощь", "callback_data": "gift_help"}],
            [{"text": "« Назад", "callback_data": "back_main"}]
        ]

        self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

    def apply_promo_code(self, chat_id, user_id, code):
        """Активирует промо-код"""
        if not code:
            self.bot.send_message(chat_id, "❌ Введите промо-код после команды:\n<code>/promo ВАШ_КОД</code>")
            return

        result = self.gift_system.apply_promo_code(user_id, code)
        self.bot.send_message(chat_id, result["message"])

    def show_my_gifts(self, chat_id, user_id, message_id=None):
        """Показывает полученные пользователем подарки"""
        try:
            used_codes = self.db.get_user_used_promo_codes(user_id)
            user = self.db.get_user(user_id)

            # Активная скидка
            discount = self.gift_system.get_active_discount(user_id)

            if not used_codes:
                text = f"""🎁 <b>МОИ ПОДАРКИ И БОНУСЫ</b>

    💰 <b>Текущий баланс:</b> {self.format_price_for_user(user_id, user['balance'])}
    🎫 <b>Активных промо-кодов:</b> 0
    💎 <b>Бонусных баллов:</b> {user.get('loyalty_points', 0)} pts

    📊 <b>Статистика подарков:</b>
    • Получено подарков: 0
    • Сумма бонусов: 0 руб.
    • Средний бонус: 0 руб.

    🎫 <b>Как получить подарок?</b>
    Активируйте промо-код командой:
    <code>/promo КОД</code>

    💎 Или ждите акций и раздач от администрации!"""
            else:
                total_bonus = 0
                balance_bonus = 0
                discount_count = 0

                for gift in used_codes:
                    if "баланс" in gift[4].lower():  # gift_received
                        amount = int(''.join(filter(str.isdigit, gift[4])))
                        balance_bonus += amount
                    elif "скидка" in gift[4].lower():
                        discount_count += 1
                    total_bonus += 1

                text = f"""🎁 <b>МОИ ПОДАРКИ И БОНУСЫ</b>

    💰 <b>Текущий баланс:</b> {self.format_price_for_user(user_id, user['balance'])}
    🎫 <b>Активных промо-кодов:</b> {1 if discount else 0}
    💎 <b>Бонусных баллов:</b> {user.get('loyalty_points', 0)} pts

    📊 <b>Статистика подарков:</b>
    • Получено подарков: {len(used_codes)}
    • Сумма бонусов: {self.format_price_for_user(user_id, balance_bonus)}
    • Получено скидок: {discount_count}
    • Средний бонус: {self.format_price_for_user(user_id, balance_bonus / len(used_codes) if used_codes else 0)}

    🎫 <b>История подарков:</b>\n"""

                for i, gift in enumerate(used_codes[:5], 1):  # Показываем последние 5
                    promo_code = gift[2]  # promo_code
                    used_at = gift[3]  # used_at
                    gift_received = gift[4]  # gift_received

                    text += f"\n<b>{i}.</b> 🎫 <code>{promo_code}</code>\n"
                    text += f"   🎁 {gift_received}\n"
                    text += f"   📅 {used_at[:16]}\n"

                if len(used_codes) > 5:
                    text += f"\n📖 ... и еще {len(used_codes) - 5} подарков"

            buttons = [
                [{"text": "🎫 Активировать промо-код", "callback_data": "activate_promo"}],
                [{"text": "👤 Личный кабинет", "callback_data": "personal_account"}],
                [{"text": "« Назад к подаркам", "callback_data": "gift_menu"}]
            ]

            if message_id:
                self.bot.edit_message_text(chat_id, message_id, text, {"inline_keyboard": buttons})
            else:
                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

        except Exception as e:
            print(f"❌ Ошибка показа подарков: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки списка подарков")

    def show_detailed_profile(self, chat_id, user_id):
        """Показывает расширенную версию личного кабинета"""
        try:
            user = self.db.get_user(user_id)

            # Получаем последние заказы
            orders = self.db.get_user_orders(user_id)[:3]

            # Получаем последние платежи
            cursor = self.db.conn.execute(
                'SELECT * FROM payments WHERE user_id = ? ORDER BY created_at DESC LIMIT 3',
                (user_id,)
            )
            payments = cursor.fetchall()

            text = f"""👤 <b>ПОДРОБНЫЙ ПРОФИЛЬ</b>

    📋 <b>ОСНОВНАЯ ИНФОРМАЦИЯ:</b>
    • 🆔 ID: <code>{user_id}</code>
    • 👤 Имя: {user['first_name']}
    • 📱 Username: @{user['username'] or 'не указан'}
    • 💰 Баланс: {self.format_price_for_user(user_id, user['balance'])}
    • 💱 Валюта: {self.currency_system.get_currency_display(user['currency'])}
    • 🔗 Реф. код: <code>{user['ref_code']}</code>
    • 📅 Регистрация: {user['registration_date'][:10] if user['registration_date'] else 'Неизвестно'}

    📦 <b>ПОСЛЕДНИЕ ЗАКАЗЫ:</b>\n"""

            if orders:
                for order in orders:
                    status_icon = "✅" if order[3] == "completed" else "⏳"
                    text += f"{status_icon} Заказ #{order[0]} - {self.format_price_for_user(user_id, order[2])}\n"
            else:
                text += "• Заказов пока нет\n"

            text += "\n💳 <b>ПОСЛЕДНИЕ ПЛАТЕЖИ:</b>\n"

            if payments:
                for payment in payments[:3]:
                    status_icon = "✅" if payment[5] == "completed" else "⏳"
                    text += f"{status_icon} {payment[4]} - {self.format_price_for_user(user_id, payment[3])}\n"
            else:
                text += "• Платежей пока нет\n"

            buttons = [
                [{"text": "📦 Все заказы", "callback_data": "my_orders"}],
                [{"text": "💳 История платежей", "callback_data": "check_payments"}],
                [{"text": "👤 Основной профиль", "callback_data": "personal_account"}],
                [{"text": "« Назад", "callback_data": "personal_account"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

        except Exception as e:
            print(f"❌ Ошибка показа подробного профиля: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки профиля")

    def confirm_payment_manual(self, chat_id, admin_id, payment_id):
        """Ручное подтверждение платежа админом с очисткой уведомлений"""
        if not self.db.is_admin(admin_id):
            self.bot.send_message(chat_id, "❌ Доступ запрещен")
            return

        try:
            print(f"🔹 Ручное подтверждение платежа: admin_id={admin_id}, payment_id={payment_id}")

            payment = self.db.get_payment_by_id(payment_id)
            if not payment:
                self.bot.send_message(chat_id, "❌ Платеж не найден")
                return

            if payment['status'] == 'completed':
                self.bot.send_message(chat_id, "✅ Этот платеж уже обработан!")
                # Очищаем из уведомлений
                if payment_id in self.payment_checker.notified_payments:
                    self.payment_checker.notified_payments.remove(payment_id)
                return

            # Добавляем платеж в подтвержденные
            self.payment_checker.add_confirmed_payment(payment_id)

            # Очищаем из списков уведомлений
            if payment_id in self.payment_checker.notified_payments:
                self.payment_checker.notified_payments.remove(payment_id)
            if payment_id in self.payment_checker.pending_notifications:
                self.payment_checker.pending_notifications.remove(payment_id)

            # Принудительно обрабатываем платеж
            pending_payments = self.db.get_pending_payments()
            for payment_data in pending_payments:
                if payment_data[0] == payment_id:
                    self.payment_checker._process_successful_payment(payment_data)
                    break

            self.bot.send_message(chat_id, f"✅ Платеж {payment_id} подтвержден и обработан!")

        except Exception as e:
            print(f"❌ Ошибка ручного подтверждения платежа: {e}")
            self.bot.send_message(chat_id, f"❌ Ошибка: {e}")

    def cleanup_old_notifications(self):
        """Очищает старые уведомления чтобы предотвратить накопление"""
        try:
            current_time = time.time()
            # Очищаем уведомления старше 24 часов
            old_notifications = []
            for payment_id, notify_time in self.last_notification_time.items():
                if current_time - notify_time > 86400:  # 24 часа
                    old_notifications.append(payment_id)

            for payment_id in old_notifications:
                if payment_id in self.last_notification_time:
                    del self.last_notification_time[payment_id]
                if payment_id in self.notified_payments:
                    self.notified_payments.remove(payment_id)
                if payment_id in self.pending_notifications:
                    self.pending_notifications.remove(payment_id)

            if old_notifications:
                print(f"🧹 Очищено {len(old_notifications)} старых уведомлений")

        except Exception as e:
            print(f"❌ Ошибка очистки уведомлений: {e}")

    def reject_payment_manual(self, chat_id, admin_id, payment_id):
            """Ручное отклонение платежа админом"""
            if not self.db.is_admin(admin_id):
                self.bot.send_message(chat_id, "❌ Доступ запрещен")
                return

            try:
                print(f"🔹 Ручное отклонение платежа: admin_id={admin_id}, payment_id={payment_id}")

                payment = self.db.get_payment_by_id(payment_id)
                if not payment:
                    self.bot.send_message(chat_id, "❌ Платеж не найден")
                    return

                if payment['status'] == 'completed':
                    self.bot.send_message(chat_id, "❌ Этот платеж уже обработан!")
                    return

                # Обновляем статус платежа на отклоненный
                self.db.update_payment_status(payment_id, 'rejected')

                self.bot.send_message(chat_id, f"❌ Платеж {payment_id} отклонен!")

                # Уведомляем пользователя
                try:
                    user_id = payment['user_id']
                    self.bot.send_message(user_id, f"""
❌ <b>ПЛАТЕЖ ОТКЛОНЕН</b>

🆔 <b>Платеж:</b> {payment_id}
💵 <b>Сумма:</b> {self.format_price_for_user(user_id, payment['amount'])}

⚠️ <b>Причина:</b> Платеж не был найден или не соответствует требованиям

💬 <b>Что делать:</b>
1. Проверьте правильность перевода
2. Убедитесь что указали правильный комментарий
3. Свяжитесь с поддержкой @your_manager

🔄 Вы можете создать новый заказ
                                """)
                except Exception as e:
                    print(f"⚠️ Не удалось уведомить пользователя: {e}")

            except Exception as e:
                print(f"❌ Ошибка ручного отклонения платежа: {e}")
                self.bot.send_message(chat_id, f"❌ Ошибка: {e}")

    def process_payment_confirmation(self, chat_id, user_id, payment_id):
            """Обрабатывает подтверждение оплаты от пользователя"""
            try:
                print(f"🔹 Подтверждение оплаты: user_id={user_id}, payment_id={payment_id}")

                payment = self.db.get_payment_by_id(payment_id)
                if not payment:
                    self.bot.send_message(chat_id, "❌ Платеж не найден")
                    return

                if payment['status'] == 'completed':
                    self.bot.send_message(chat_id, "✅ Этот платеж уже обработан!")
                    return

                # Устанавливаем состояние ожидания подтверждения
                self.user_states[user_id] = f'waiting_payment_confirm_{payment_id}'

                text = f"""⏳ <b>ПОДТВЕРЖДЕНИЕ ОПЛАТЫ</b>

🆔 <b>ID платежа:</b> {payment_id}
💵 <b>Сумма:</b> {self.format_price_for_user(user_id, payment['amount'])}

📋 <b>Администратор проверяет ваш платеж</b>
Обычно это занимает 1-5 минут.

✅ <b>Как только платеж будет подтвержден, вы получите товар автоматически</b>

💬 Если прошло больше 10 минут - свяжитесь с поддержкой"""

                self.bot.send_message(chat_id, text)

            except Exception as e:
                print(f"❌ Ошибка в process_payment_confirmation: {e}")
                self.bot.send_message(chat_id, "❌ Произошла ошибка при подтверждении платежа")

    def _notify_admins_payment_confirmed(self, payment_id, user_id):
            """Уведомляет админов о том, что пользователь подтвердил оплату"""
            try:
                cursor = self.db.conn.execute('SELECT user_id FROM admins')
                admins = cursor.fetchall()

                user = self.db.get_user(user_id)
                payment = self.db.get_payment_by_id(payment_id)

                if not user or not payment:
                    return

                text = f"""👤 <b>ПОЛЬЗОВАТЕЛЬ ПОДТВЕРДИЛ ОПЛАТУ</b>

🆔 <b>Платеж:</b> {payment_id}
👤 <b>Пользователь:</b> {user['first_name']} (@{user['username'] or 'нет'})
💵 <b>Сумма:</b> {payment['amount']} руб.
💳 <b>Метод:</b> {payment['method']}

⚠️ <b>Требуется проверка платежа!</b>"""

                for admin in admins:
                    try:
                        # Добавляем кнопку для быстрого подтверждения
                        buttons = [[
                            {"text": "✅ Подтвердить платеж", "callback_data": f"confirm_payment_{payment_id}"}
                        ]]
                        self.bot.send_message(admin[0], text, {"inline_keyboard": buttons})
                    except Exception as e:
                        print(f"⚠️ Не удалось уведомить админа {admin[0]}: {e}")

            except Exception as e:
                print(f"❌ Ошибка уведомления админов о подтверждении: {e}")

            # ФУНКЦИИ УПРАВЛЕНИЯ ТОВАРАМИ

    def show_product_status_management(self, chat_id, user_id):
            """Показывает панель управления статусами товаров"""
            if not self.db.is_admin(user_id):
                return

            text = """🔄 <b>УПРАВЛЕНИЕ СТАТУСАМИ ТОВАРОВ</b>

📊 <b>Доступные статусы:</b>
• 🟢 В НАЛИЧИИ - Товар доступен для покупки
• 🔴 НЕТ В НАЛИЧИИ - Товар распродан
• 🟡 МАЛО ОСТАЛОСЬ - Осталось мало товара
• 🔵 ПРЕДЗАКАЗ - Товар доступен для предзаказа

👇 <b>Выберите действие:</b>"""

            buttons = [
                [{"text": "📋 Список товаров", "callback_data": "admin_products_list"}],
                [{"text": "🔄 Массовое обновление", "callback_data": "bulk_status_update"}],
                [{"text": "📊 Статистика товаров", "callback_data": "products_stats"}],
                [{"text": "« Назад к товарам", "callback_data": "admin_products"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

    def show_admin_products_list(self, chat_id, user_id):
            """Показывает список товаров для управления статусами"""
            if not self.db.is_admin(user_id):
                return

            try:
                products = self.db.get_all_products_for_admin()

                if not products:
                    text = "📦 <b>ТОВАРЫ НЕ НАЙДЕНЫ</b>\n\nВ базе данных нет товаров."
                    buttons = [[{"text": "➕ Добавить товар", "callback_data": "add_product_dialog"}]]
                else:
                    text = "📦 <b>СПИСОК ТОВАРОВ ДЛЯ УПРАВЛЕНИЯ</b>\n\n"

                    buttons = []
                    for product in products:
                        product_id = product[0]
                        name = product[1]
                        price = product[3]
                        status = product[5]
                        stock = product[6]
                        category = product[4]

                        # Сокращаем длинное название для отображения
                        display_name = name[:20] + "..." if len(name) > 20 else name

                        text += f"{status} <b>{name}</b>\n"
                        text += f"   💰 Цена: {price} руб. | 📦 Остаток: {stock} шт.\n"
                        text += f"   🏷️ Категория: {category}\n\n"

                        # Кнопка редактирования
                        buttons.append([
                            {"text": f"✏️ {display_name}", "callback_data": f"edit_product_{product_id}"}
                        ])

                        # Кнопки статусов - используем простые символы
                        status_buttons = [
                            {"text": "🟢", "callback_data": f"set_status_{product_id}_available"},
                            {"text": "🔴", "callback_data": f"set_status_{product_id}_sold_out"},
                            {"text": "🟡", "callback_data": f"set_status_{product_id}_limited"},
                            {"text": "🔵", "callback_data": f"set_status_{product_id}_preorder"}
                        ]
                        buttons.append(status_buttons)

                        # Кнопки управления
                        buttons.append([
                            {"text": "📦 Изм. кол-во", "callback_data": f"set_stock_{product_id}"},
                            {"text": "❌ Удалить", "callback_data": f"delete_product_{product_id}"}
                        ])

                        buttons.append([])  # Пустая строка для разделения

                    # Убираем последнюю пустую строку если есть
                    if buttons and not buttons[-1]:
                        buttons.pop()

                    buttons.append([{"text": "➕ Добавить товар", "callback_data": "add_product_dialog"}])
                    buttons.append([{"text": "« Назад к управлению", "callback_data": "product_status_management"}])

                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

            except Exception as e:
                print(f"❌ Ошибка показа списка товаров: {e}")
                self.bot.send_message(chat_id, "❌ Ошибка загрузки списка товаров")

    def show_products_stats(self, chat_id, user_id):
            """Показывает статистику товаров"""
            if not self.db.is_admin(user_id):
                return

            try:
                # Статистика по статусам
                cursor = self.db.conn.execute('SELECT status, COUNT(*) FROM products GROUP BY status')
                status_stats = cursor.fetchall()

                # Статистика по категориям
                cursor = self.db.conn.execute('SELECT category, COUNT(*) FROM products GROUP BY category')
                category_stats = cursor.fetchall()

                # Товары с низким запасом
                cursor = self.db.conn.execute('SELECT COUNT(*) FROM products WHERE stock <= 5 AND stock > 0')
                low_stock = cursor.fetchone()[0]

                # Товары без остатка
                cursor = self.db.conn.execute('SELECT COUNT(*) FROM products WHERE stock = 0')
                out_of_stock = cursor.fetchone()[0]

                # Всего товаров
                cursor = self.db.conn.execute('SELECT COUNT(*) FROM products')
                total_products = cursor.fetchone()[0]

                text = f"""📊 <b>СТАТИСТИКА ТОВАРОВ</b>

📦 <b>Общая информация:</b>
• Всего товаров: {total_products}
• 🟡 Мало осталось: {low_stock}
• 🔴 Нет в наличии: {out_of_stock}

📈 <b>Распределение по статусам:</b>"""

                for status, count in status_stats:
                    text += f"\n{status}: {count}"

                text += "\n\n🏷️ <b>Распределение по категориям:</b>"

                for category, count in category_stats:
                    category_name = CATEGORIES.get(category, category)
                    text += f"\n{category_name}: {count}"

                text += f"\n\n💎 <b>Преимущества магазина:</b>"
                for benefit in BENEFITS[:3]:  # Показываем первые 3 преимущества
                    text += f"\n• {benefit}"

                buttons = [
                    [{"text": "🔄 Обновить", "callback_data": "products_stats"}],
                    [{"text": "📦 Управление товарами", "callback_data": "admin_products_list"}],
                    [{"text": "« Назад", "callback_data": "product_status_management"}]
                ]

                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

            except Exception as e:
                print(f"❌ Ошибка показа статистики товаров: {e}")
                self.bot.send_message(chat_id, "❌ Ошибка загрузки статистики")

    def show_bulk_status_update(self, chat_id, user_id):
            """Показывает диалог массового обновления статусов"""
            if not self.db.is_admin(user_id):
                return

            text = """🔄 <b>МАССОВОЕ ОБНОВЛЕНИЕ СТАТУСОВ</b>

Эта функция в разработке.

👇 <b>Сейчас используйте индивидуальное обновление для каждого товара</b>"""

            buttons = [
                [{"text": "📋 К списку товаров", "callback_data": "admin_products_list"}],
                [{"text": "« Назад", "callback_data": "product_status_management"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

    def update_product_status(self, chat_id, user_id, product_id, status_key):
            """Обновляет статус товара"""
            if not self.db.is_admin(user_id):
                self.bot.send_message(chat_id, "❌ Доступ запрещен")
                return False

            try:
                print(f"🔹 Обновление статуса: product_id={product_id}, status_key={status_key}")

                status_map = {
                    'available': AVAILABLE,
                    'sold_out': SOLD_OUT,
                    'limited': LIMITED,
                    'preorder': PREORDER
                }

                status = status_map.get(status_key)
                if not status:
                    self.bot.send_message(chat_id, f"❌ Неизвестный статус: {status_key}")
                    print(f"❌ Неизвестный статус: {status_key}. Доступные: {list(status_map.keys())}")
                    return False

                product = self.db.get_product(product_id)
                if not product:
                    self.bot.send_message(chat_id, "❌ Товар не найден")
                    print(f"❌ Товар не найден: {product_id}")
                    return False

                print(f"🔹 Обновление товара: {product['name']}, новый статус: {status}")

                # ИСПРАВЛЕННЫЙ ВЫЗОВ - передаем правильные аргументы
                if self.db.update_product_status(product_id, status):
                    self.bot.send_message(chat_id, f"✅ Статус товара '{product['name']}' обновлен на: {status}")
                    # Обновляем список товаров
                    self.show_admin_products_list(chat_id, user_id)
                    return True
                else:
                    self.bot.send_message(chat_id, "❌ Ошибка обновления статуса в базе данных")
                    print(f"❌ Ошибка обновления статуса в БД для товара: {product_id}")
                    return False

            except Exception as e:
                print(f"❌ Ошибка обновления статуса: {e}")
                self.bot.send_message(chat_id, f"❌ Ошибка обновления статуса: {e}")
                return False

    def ask_product_stock(self, chat_id, user_id, product_id):
            """Запрашивает новое количество товара"""
            if not self.db.is_admin(user_id):
                return

            self.user_states[user_id] = f'waiting_stock_{product_id}'

            product = self.db.get_product(product_id)
            if product:
                self.bot.send_message(chat_id,
                                      f"📦 <b>ИЗМЕНЕНИЕ КОЛИЧЕСТВА ТОВАРА</b>\n\n"
                                      f"🎮 Товар: {product['name']}\n"
                                      f"📊 Текущее количество: {product['stock']} шт.\n\n"
                                      f"Введите новое количество товара:")
            else:
                self.bot.send_message(chat_id, "❌ Товар не найден")

    def show_edit_product_dialog(self, chat_id, user_id, product_id):
            """Показывает диалог редактирования товара"""
            if not self.db.is_admin(user_id):
                return

            product = self.db.get_product(product_id)
            if not product:
                self.bot.send_message(chat_id, "❌ Товар не найден")
                return

            text = f"""✏️ <b>РЕДАКТИРОВАНИЕ ТОВАРА</b>

🎮 <b>Название:</b> {product['name']}
📝 <b>Описание:</b> {product['description']}
💵 <b>Цена:</b> {product['price']} руб.
📦 <b>Количество:</b> {product['stock']} шт.
🏷️ <b>Статус:</b> {product['status']}
🚚 <b>Доставка:</b> {product['delivery_time']}

👇 <b>Выберите что изменить:</b>"""

            buttons = [
                [{"text": "✏️ Название", "callback_data": f"edit_name_{product_id}"}],
                [{"text": "📝 Описание", "callback_data": f"edit_desc_{product_id}"}],
                [{"text": "💵 Цена", "callback_data": f"edit_price_{product_id}"}],
                [{"text": "📦 Количество", "callback_data": f"set_stock_{product_id}"}],
                [{"text": "🏷️ Статус", "callback_data": f"edit_status_{product_id}"}],
                [{"text": "🚚 Доставка", "callback_data": f"edit_delivery_{product_id}"}],
                [{"text": "« Назад к списку", "callback_data": "admin_products_list"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

    def delete_product(self, chat_id, user_id, product_id):
            """Удаляет товар из базы данных"""
            if not self.db.is_admin(user_id):
                return

            try:
                product = self.db.get_product(product_id)
                if not product:
                    self.bot.send_message(chat_id, "❌ Товар не найден")
                    return

                # Удаляем товар из базы данных
                self.db.conn.execute('DELETE FROM products WHERE product_id = ?', (product_id,))
                self.db.conn.commit()

                self.bot.send_message(chat_id, f"🗑️ Товар '{product['name']}' успешно удален!")

                # Обновляем список товаров
                self.show_admin_products_list(chat_id, user_id)

            except Exception as e:
                print(f"❌ Ошибка удаления товара: {e}")
                self.bot.send_message(chat_id, f"❌ Ошибка удаления товара: {e}")

    def delete_product_confirmation(self, chat_id, user_id, product_id):
            """Показывает подтверждение удаления товара"""
            if not self.db.is_admin(user_id):
                return

            try:
                product = self.db.get_product(product_id)
                if not product:
                    self.bot.send_message(chat_id, "❌ Товар не найден")
                    return

                text = f"""🗑️ <b>ПОДТВЕРЖДЕНИЕ УДАЛЕНИЯ ТОВАРА</b>

🎮 <b>Товар:</b> {product['name']}
💵 <b>Цена:</b> {product['price']} руб.
📦 <b>Остаток:</b> {product['stock']} шт.
🏷️ <b>Статус:</b> {product['status']}

⚠️ <b>Внимание!</b> Это действие нельзя отменить!
Товар будет полностью удален из базы данных.

❓ <b>Вы уверены что хотите удалить этот товар?</b>"""

                buttons = [
                    [
                        {"text": "✅ Да, удалить", "callback_data": f"confirm_delete_{product_id}"},
                        {"text": "❌ Нет, отмена", "callback_data": "admin_products_list"}
                    ]
                ]

                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

            except Exception as e:
                print(f"❌ Ошибка показа подтверждения удаления: {e}")
                self.bot.send_message(chat_id, "❌ Ошибка загрузки данных товара")

    def show_status_selection(self, chat_id, user_id, product_id):
            """Показывает выбор статуса для товара"""
            if not self.db.is_admin(user_id):
                return

            product = self.db.get_product(product_id)
            if not product:
                self.bot.send_message(chat_id, "❌ Товар не найден")
                return

            text = f"""🏷️ <b>ВЫБОР СТАТУСА ТОВАРА</b>

🎮 <b>Товар:</b> {product['name']}
📊 <b>Текущий статус:</b> {product['status']}

👇 <b>Выберите новый статус:</b>"""

            buttons = [
                [{"text": "🟢 В наличии", "callback_data": f"set_status_{product_id}_available"}],
                [{"text": "🔴 Нет в наличии", "callback_data": f"set_status_{product_id}_sold_out"}],
                [{"text": "🟡 Мало осталось", "callback_data": f"set_status_{product_id}_limited"}],
                [{"text": "🔵 Предзаказ", "callback_data": f"set_status_{product_id}_preorder"}],
                [{"text": "« Назад к редактированию", "callback_data": f"edit_product_{product_id}"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

    def ask_delivery_time(self, chat_id, user_id, product_id):
            """Запрашивает время доставки"""
            if not self.db.is_admin(user_id):
                return

            self.user_states[user_id] = f'waiting_delivery_{product_id}'

            product = self.db.get_product(product_id)
            if product:
                self.bot.send_message(chat_id,
                                      f"🚚 <b>ИЗМЕНЕНИЕ ВРЕМЕНИ ДОСТАВКИ</b>\n\n"
                                      f"🎮 Товар: {product['name']}\n"
                                      f"⏰ Текущее время доставки: {product['delivery_time']}\n\n"
                                      f"Введите новое время доставки:")
            else:
                self.bot.send_message(chat_id, "❌ Товар не найден")

            # ДОПОЛНИТЕЛЬНЫЕ АДМИН-ФУНКЦИИ

    def show_admin_list(self, chat_id, user_id):
            """Показывает список всех администраторов"""
            if not self.db.is_admin(user_id):
                return

            try:
                cursor = self.db.conn.execute('SELECT user_id FROM admins')
                admins = cursor.fetchall()

                text = "👨‍💼 <b>СПИСОК АДМИНИСТРАТОРОВ</b>\n\n"

                for i, admin in enumerate(admins, 1):
                    admin_user = self.db.get_user(admin[0])
                    username = admin_user['username'] if admin_user and admin_user['username'] else "Не указан"
                    first_name = admin_user['first_name'] if admin_user and admin_user['first_name'] else "Неизвестно"
                    status = "👑 ВЫ" if admin[0] == user_id else "👨‍💼"

                    text += f"{status} <b>{i}.</b> {first_name} (@{username})\n"
                    text += f"   🆔 ID: <code>{admin[0]}</code>\n\n"

                text += f"📊 <b>Всего администраторов:</b> {len(admins)}"

                buttons = [
                    [{"text": "➕ Добавить админа", "callback_data": "add_admin_dialog"}],
                    [{"text": "🗑️ Удалить админа", "callback_data": "remove_admin_dialog"}],
                    [{"text": "« Назад в админ-панель", "callback_data": "admin_panel"}]
                ]

                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

            except Exception as e:
                print(f"❌ Ошибка показа списка админов: {e}")
                self.bot.send_message(chat_id, "❌ Ошибка загрузки списка администраторов")

    def ask_user_id_for_balance(self, chat_id, user_id):
            """Запрашивает ID пользователя для пополнения баланса"""
            self.user_states[user_id] = 'waiting_user_id_for_balance'
            self.bot.send_message(chat_id,
                                  "💰 <b>ПОПОЛНЕНИЕ БАЛАНСА</b>\n\nВведите ID пользователя и сумму через пробел:\n\n<code>123456789 1000</code>")

    def ask_broadcast_message(self, chat_id, user_id):
            """Запрашивает сообщение для рассылки"""
            if not self.db.is_admin(user_id):
                self.bot.send_message(chat_id, "❌ Доступ запрещен")
                return

            self.user_states[user_id] = 'waiting_broadcast_message'

            text = """📢 <b>РАССЫЛКА СООБЩЕНИЯ</b>

Введите сообщение которое хотите отправить всем пользователям:

💡 <b>Поддерживается HTML-разметка:</b>
• <b>жирный текст</b>
• <i>курсив</i>
• <code>моноширинный</code>

⚠️ <b>Внимание:</b> Сообщение будет отправлено всем пользователям бота!"""

            buttons = [
                [{"text": "❌ Отмена", "callback_data": "admin_panel"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

    def ask_find_username(self, chat_id, user_id):
            """Запрашивает username для поиска"""
            self.user_states[user_id] = 'waiting_find_username'
            self.bot.send_message(chat_id,
                                  "🔍 <b>ПОИСК ПОЛЬЗОВАТЕЛЯ</b>\n\nВведите username пользователя (например: @username или просто username):")

    def ask_find_user_id(self, chat_id, user_id):
            """Запрашивает ID пользователя для поиска"""
            if not self.db.is_admin(user_id):
                self.bot.send_message(chat_id, "❌ Доступ запрещен")
                return

            self.user_states[user_id] = 'waiting_find_user_id'

            text = """🔍 <b>ПОИСК ПОЛЬЗОВАТЕЛЯ ПО ID</b>

Введите ID пользователя:

💡 <b>Как найти ID пользователя?</b>
• Попросите пользователя написать /myid
• Или найдите через список пользователей
• Или используйте поиск по username"""

            buttons = [
                [{"text": "🔍 Поиск по username", "callback_data": "find_user_dialog"}],
                [{"text": "📋 Список пользователей", "callback_data": "recent_users"}],
                [{"text": "❌ Отмена", "callback_data": "admin_users"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

    def ask_admin_id(self, chat_id, user_id, action):
            """Запрашивает ID для добавления/удаления админа"""
            self.user_states[user_id] = f'waiting_admin_id_{action}'

            if action == 'add':
                text = "➕ <b>ДОБАВЛЕНИЕ АДМИНИСТРАТОРА</b>\n\nВведите ID пользователя которого хотите сделать администратором:"
            else:
                text = "🗑️ <b>УДАЛЕНИЕ АДМИНИСТРАТОРА</b>\n\nВведите ID администратора которого хотите удалить:"

            self.bot.send_message(chat_id, text)

    def show_recent_users(self, chat_id, user_id):
            """Показывает последних зарегистрированных пользователей"""
            if not self.db.is_admin(user_id):
                return

            try:
                cursor = self.db.conn.execute('''
                                SELECT user_id, username, first_name, registration_date 
                                FROM users 
                                ORDER BY registration_date DESC 
                                LIMIT 10
                            ''')
                users = cursor.fetchall()

                text = "👥 <b>ПОСЛЕДНИЕ ПОЛЬЗОВАТЕЛИ</b>\n\n"

                for i, user in enumerate(users, 1):
                    reg_date = user[3][:10] if user[3] else "Неизвестно"
                    text += f"<b>{i}.</b> {user[2]} (@{user[1] or 'нет'})\n"
                    text += f"   🆔 ID: <code>{user[0]}</code>\n"
                    text += f"   📅 Регистрация: {reg_date}\n\n"

                buttons = [
                    [{"text": "🔍 Найти пользователя", "callback_data": "find_user_dialog"}],
                    [{"text": "« Назад в админ-панель", "callback_data": "admin_panel"}]
                ]

                self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

            except Exception as e:
                print(f"❌ Ошибка показа пользователей: {e}")
                self.bot.send_message(chat_id, "❌ Ошибка загрузки списка пользователей")

    def find_user_by_username(self, chat_id, admin_id, username):
            """Находит пользователя по username"""
            if not self.db.is_admin(admin_id):
                return

            try:
                # Убираем @ если есть
                if username.startswith('@'):
                    username = username[1:]

                cursor = self.db.conn.execute(
                    'SELECT user_id, username, first_name FROM users WHERE username = ?',
                    (username,)
                )
                user = cursor.fetchone()

                if user:
                    self.bot.send_message(chat_id, f"""
🔍 <b>ПОЛЬЗОВАТЕЛЬ НАЙДЕН</b>

👤 <b>Имя:</b> {user[2]}
📱 <b>Username:</b> @{user[1]}
🆔 <b>ID:</b> <code>{user[0]}</code>

💡 <b>Используйте этот ID для команд</b>
                                """)
                else:
                    self.bot.send_message(chat_id, f"❌ Пользователь @{username} не найден в базе")

            except Exception as e:
                print(f"❌ Ошибка поиска пользователя: {e}")

    def find_user_by_id(self, chat_id, admin_id, user_id):
            """Находит пользователя по ID"""
            if not self.db.is_admin(admin_id):
                return

            try:
                user = self.db.get_user(user_id)

                if user:
                    username = user['username'] if user['username'] else "Не указан"
                    first_name = user['first_name'] if user['first_name'] else "Неизвестно"
                    balance = user['balance'] if user['balance'] else 0
                    reg_date = user['registration_date'][:10] if user['registration_date'] else "Неизвестно"

                    self.bot.send_message(chat_id, f"""
🔍 <b>ПОЛЬЗОВАТЕЛЬ НАЙДЕН</b>

👤 <b>Имя:</b> {first_name}
📱 <b>Username:</b> @{username}
🆔 <b>ID:</b> <code>{user_id}</code>
💰 <b>Баланс:</b> {self.format_price_for_user(user_id, balance)}
📅 <b>Регистрация:</b> {reg_date}

💡 <b>Используйте этот ID для команд</b>
                                """)
                else:
                    self.bot.send_message(chat_id, f"❌ Пользователь с ID {user_id} не найден в базе")

            except Exception as e:
                print(f"❌ Ошибка поиска пользователя: {e}")

    def add_admin(self, chat_id, admin_id, new_admin_id):
            """Добавляет нового администратора"""
            if not self.db.is_admin(admin_id):
                self.bot.send_message(chat_id, "❌ Доступ запрещен")
                return

            try:
                # Проверяем существует ли пользователь
                user = self.db.get_user(new_admin_id)
                if not user:
                    self.bot.send_message(chat_id, f"❌ Пользователь с ID {new_admin_id} не найден в базе")
                    return

                # Добавляем в админы
                self.db.conn.execute('INSERT OR IGNORE INTO admins (user_id) VALUES (?)', (new_admin_id,))
                self.db.conn.commit()

                username = user['username'] if user['username'] else "Не указан"
                first_name = user['first_name'] if user['first_name'] else "Неизвестно"

                # Уведомляем текущего админа
                self.bot.send_message(chat_id, f"""
✅ <b>НОВЫЙ АДМИНИСТРАТОР ДОБАВЛЕН</b>

👤 <b>Пользователь:</b> {first_name} (@{username})
🆔 <b>ID:</b> {new_admin_id}
👨‍💼 <b>Добавил:</b> {admin_id}

💡 <b>Теперь у пользователя есть доступ к админ-панели</b>
                            """)

                # Уведомляем нового админа
                try:
                    self.bot.send_message(new_admin_id, f"""
🎉 <b>ВЫ СТАЛИ АДМИНИСТРАТОРОМ!</b>

Теперь у вас есть доступ к админ-панели бота.

⚙️ <b>Доступные функции:</b>
• Просмотр статистики
• Управление товарами
• Подтверждение платежей
• Рассылка сообщений
• Управление балансами

🔐 <b>Команды:</b>
/admin - открыть админ-панель

💡 Используйте меню для навигации!
                                """)
                except Exception as e:
                    print(f"⚠️ Не удалось уведомить нового админа: {e}")

            except Exception as e:
                print(f"❌ Ошибка добавления админа: {e}")
                self.bot.send_message(chat_id, f"❌ Ошибка: {e}")

    def remove_admin(self, chat_id, admin_id, remove_admin_id):
            """Удаляет администратора"""
            if not self.db.is_admin(admin_id):
                self.bot.send_message(chat_id, "❌ Доступ запрещен")
                return

            try:
                # Нельзя удалить самого себя
                if remove_admin_id == admin_id:
                    self.bot.send_message(chat_id, "❌ Нельзя удалить самого себя")
                    return

                # Проверяем существует ли админ
                if not self.db.is_admin(remove_admin_id):
                    self.bot.send_message(chat_id, f"❌ Пользователь с ID {remove_admin_id} не является администратором")
                    return

                # Удаляем из админов
                self.db.conn.execute('DELETE FROM admins WHERE user_id = ?', (remove_admin_id,))
                self.db.conn.commit()

                user = self.db.get_user(remove_admin_id)
                username = user['username'] if user and user['username'] else "Не указан"
                first_name = user['first_name'] if user and user['first_name'] else "Неизвестно"

                # Уведомляем админа
                self.bot.send_message(chat_id, f"""
🗑️ <b>АДМИНИСТРАТОР УДАЛЕН</b>

👤 <b>Пользователь:</b> {first_name} (@{username})
🆔 <b>ID:</b> {remove_admin_id}
👨‍💼 <b>Удалил:</b> {admin_id}

💡 <b>Пользователь больше не имеет доступа к админ-панели</b>
                            """)

                # Уведомляем удаленного админа
                try:
                    self.bot.send_message(remove_admin_id, f"""
ℹ️ <b>ВЫ БОЛЬШЕ НЕ АДМИНИСТРАТОР</b>

Ваши права администратора были отозваны.

🔒 <b>Теперь у вас нет доступа к:</b>
• Админ-панели
• Управлению товарами
• Подтверждению платежей
• Рассылке сообщений

💬 По вопросам обращайтесь к действующим администраторам.
                                """)
                except Exception as e:
                    print(f"⚠️ Не удалось уведомить удаленного админа: {e}")

            except Exception as e:
                print(f"❌ Ошибка удаления админа: {e}")
                self.bot.send_message(chat_id, f"❌ Ошибка: {e}")

    def add_balance_to_user(self, chat_id, admin_id, target_user_id, amount):
            """Админ добавляет баланс пользователю"""
            try:
                print(f"🔹 ПОПОЛНЕНИЕ БАЛАНСА: admin={admin_id}, target={target_user_id}, amount={amount}")

                if not self.db.is_admin(admin_id):
                    self.bot.send_message(chat_id, "❌ Доступ запрещен")
                    return

                # Преобразуем в число
                amount = int(amount)
                if amount <= 0:
                    self.bot.send_message(chat_id, "❌ Сумма должна быть положительной")
                    return

                # Проверяем существование пользователя
                target_user = self.db.get_user(target_user_id)
                if not target_user:
                    self.bot.send_message(chat_id, f"❌ Пользователь с ID {target_user_id} не найден")
                    return

                # Добавляем баланс
                balance_system = BalanceSystem(self.db)
                old_balance = balance_system.get_balance(target_user_id)
                balance_system.add_balance(target_user_id, amount)
                new_balance = balance_system.get_balance(target_user_id)

                username = target_user['username'] if target_user['username'] else "Не указан"
                first_name = target_user['first_name'] if target_user['first_name'] else "Неизвестно"

                # Уведомляем админа
                self.bot.send_message(chat_id, f"""
✅ <b>БАЛАНС ПОПОЛНЕН</b>

👤 <b>Пользователь:</b> {first_name} (@{username})
🆔 <b>ID:</b> {target_user_id}
💵 <b>Сумма:</b> +{amount} руб.
💰 <b>Было:</b> {self.format_price_for_user(target_user_id, old_balance)}
💰 <b>Стало:</b> {self.format_price_for_user(target_user_id, new_balance)}
                            """)

                # Уведомляем пользователя
                try:
                    self.bot.send_message(target_user_id, f"""
💰 <b>ВАШ БАЛАНС ПОПОЛНЕН!</b>

💵 <b>Сумма:</b> +{self.format_price_for_user(target_user_id, amount)}
💰 <b>Было:</b> {self.format_price_for_user(target_user_id, old_balance)}
💰 <b>Стало:</b> {self.format_price_for_user(target_user_id, new_balance)}

💳 <b>Теперь вы можете оплачивать заказы с баланса!</b>

🎮 <b>Спасибо за использование нашего магазина!</b>
                                """)
                except Exception as e:
                    print(f"⚠️ Не удалось уведомить пользователя: {e}")

            except ValueError:
                self.bot.send_message(chat_id, "❌ Неверный формат суммы")
            except Exception as e:
                print(f"❌ Ошибка в add_balance_to_user: {e}")
                self.bot.send_message(chat_id, f"❌ Ошибка: {e}")

    def send_broadcast(self, chat_id, admin_id, message):
        """Делает рассылку всем пользователям с обработкой ошибок"""
        if not self.db.is_admin(admin_id):
            return

        try:
            cursor = self.db.conn.execute('SELECT user_id FROM users')
            users = cursor.fetchall()

            success_count = 0
            fail_count = 0
            blocked_count = 0

            # Отправляем сообщение админу о начале рассылки
            self.bot.send_message(chat_id, f"📢 <b>Начинаю рассылку...</b>\n\nПолучателей: {len(users)}")

            for user in users:
                try:
                    result = self.bot.send_message(user[0], f"📢 <b>РАССЫЛКА ОТ АДМИНИСТРАЦИИ</b>\n\n{message}")
                    if result and result.get('ok'):
                        success_count += 1
                    else:
                        fail_count += 1
                    time.sleep(0.1)  # Задержка чтобы не превысить лимиты Telegram

                except Exception as e:
                    error_str = str(e)
                    if "bot was blocked by the user" in error_str:
                        blocked_count += 1
                    else:
                        fail_count += 1
                    print(f"❌ Не удалось отправить пользователю {user[0]}: {e}")

            # Отчет админу
            self.bot.send_message(chat_id, f"""
✅ <b>РАССЫЛКА ЗАВЕРШЕНА</b>

📊 <b>Результаты:</b>
• ✅ Успешно: {success_count}
• ❌ Заблокировали бота: {blocked_count}
• ⚠️ Другие ошибки: {fail_count}
• 📨 Всего: {len(users)}

💡 <b>Рекомендации:</b>
• Пользователи, заблокировавшие бота, не будут получать сообщения
• Это нормальная ситуация для любого бота
                    """)

        except Exception as e:
            print(f"❌ Ошибка рассылки: {e}")
            self.bot.send_message(chat_id, f"❌ Ошибка рассылки: {e}")

    def run(self):
        print("🟢 Бот запущен со всеми функциями!")
        print("💳 Система оплаты: Карты, СБП, ЮMoney, Баланс")
        print("💱 Система валют: RUB, USD, EUR, KZT")
        print("🤖 Автопроверка платежей: каждые 30 секунд")
        print("🔔 Пуш-уведомления для админов: включены")
        print("🚫 Защита от спама: активирована")
        print("🎁 Автовыдача: мгновенная после оплаты")
        print("👥 Реферальная система: активна")
        print("⚙️ Админ-панель: полностью рабочая")
        print("⏳ Ожидаем сообщения...")

        last_payment_check = time.time()
        last_cleanup = time.time()

        while True:
            try:
                current_time = time.time()

                # Проверяем платежи каждые 30 секунд
                if current_time - last_payment_check > 30:
                    self.payment_checker.check_payments()
                    last_payment_check = current_time

                # ★★★ ВРЕМЕННО ЗАКОММЕНТИРУЙТЕ ЭТУ ЧАСТЬ ★★★
                # Очищаем старые уведомления каждые 10 минут
                # if current_time - last_cleanup > 600:
                #     self.payment_checker.cleanup_old_notifications()
                #     last_cleanup = current_time

                updates = self.bot.get_updates()

                for update in updates:
                    update_id = update["update_id"]
                    self.bot.last_update_id = update_id

                    if "message" in update:
                        message = update["message"]
                        chat_id = message["chat"]["id"]
                        user_id = message["from"]["id"]
                        username = message["from"].get("username", "")
                        first_name = message["from"].get("first_name", "")
                        text = message.get("text", "")

                        self.handle_message(chat_id, user_id, username, first_name, text)

                    elif "callback_query" in update:
                        callback = update["callback_query"]
                        chat_id = callback["message"]["chat"]["id"]
                        message_id = callback["message"]["message_id"]
                        user_id = callback["from"]["id"]
                        data = callback["data"]
                        callback_query_id = callback["id"]

                        self.handle_callback(chat_id, message_id, user_id, data, callback_query_id)

                time.sleep(0.1)

            except Exception as e:
                print(f"❌ Ошибка в главном цикле: {e}")
                time.sleep(1)

    def clear_all_notifications(self, chat_id, admin_id):
        """Очищает все уведомления о платежах"""
        if not self.db.is_admin(admin_id):
            self.bot.send_message(chat_id, "❌ Доступ запрещен")
            return

        try:
            # Сохраняем количество до очистки для отчета
            notified_count = len(self.payment_checker.notified_payments)
            pending_count = len(self.payment_checker.pending_notifications)

            # Очищаем все уведомления
            self.payment_checker.notified_payments.clear()
            self.payment_checker.pending_notifications.clear()
            self.payment_checker.last_notification_time.clear()

            # Также очищаем уведомления о завершенных платежах если есть
            if hasattr(self.payment_checker, 'completed_notifications'):
                completed_count = len(self.payment_checker.completed_notifications)
                self.payment_checker.completed_notifications.clear()
            else:
                completed_count = 0
                self.payment_checker.completed_notifications = set()

            total_cleared = notified_count + pending_count + completed_count

            self.bot.send_message(chat_id,
                                  f"🧹 <b>УВЕДОМЛЕНИЯ ОЧИЩЕНЫ</b>\n\n"
                                  f"📊 Статистика очистки:\n"
                                  f"• ⏳ Ожидающих: {notified_count}\n"
                                  f"• 📨 В процессе: {pending_count}\n"
                                  f"• ✅ Завершенных: {completed_count}\n"
                                  f"• 🧹 Всего: {total_cleared}\n\n"
                                  f"✅ <b>Система готова к новым платежам!</b>")

            print(f"🧹 Админ {admin_id} очистил все уведомления: {total_cleared} записей")

        except Exception as e:
            print(f"❌ Ошибка очистки уведомлений: {e}")
            self.bot.send_message(chat_id, f"❌ Ошибка очистки уведомлений: {e}")

    def _check_new_payments_for_notification(self):
        """Проверяет новые платежи для отправки уведомлений админам"""
        try:
            pending_payments = self.db.get_pending_payments()

            if pending_payments:
                print(f"🔔 Найдено {len(pending_payments)} платежей, ожидающих проверки")

                # Можно добавить дополнительную логику для уведомлений о "свежих" платежах
                # Например, платежи созданные менее 5 минут назад
                recent_payments = []
                for payment in pending_payments:
                    payment_time = datetime.datetime.fromisoformat(payment[7])  # created_at
                    time_diff = (datetime.datetime.now() - payment_time).total_seconds()

                    if time_diff < 300:  # 5 минут
                        recent_payments.append(payment)

                if recent_payments:
                    print(f"🔔 {len(recent_payments)} новых платежей за последние 5 минут")

        except Exception as e:
            print(f"❌ Ошибка в _check_new_payments_for_notification: {e}")

    def show_payment_details(self, chat_id, user_id, payment_id):
        """Показывает детали платежа для админа"""
        if not self.db.is_admin(user_id):
            self.bot.send_message(chat_id, "❌ Доступ запрещен")
            return

        try:
            payment = self.db.get_payment_by_id(payment_id)
            if not payment:
                self.bot.send_message(chat_id, "❌ Платеж не найден")
                return

            # Получаем информацию о пользователе
            user = self.db.get_user(payment['user_id'])
            username = user['username'] if user and user['username'] else "Не указан"
            first_name = user['first_name'] if user and user['first_name'] else "Неизвестно"

            # Получаем информацию о заказе если есть
            order_info = ""
            if payment['order_id'] and payment['order_id'] != 'DEPOSIT':
                order = self.db.get_order(payment['order_id'])
                if order:
                    order_info = f"📦 <b>Заказ:</b> #{payment['order_id']}\n💵 <b>Сумма заказа:</b> {order['total_amount']} руб.\n"

            # Определяем тип платежа
            payment_type = "💳 Покупка товара"
            if payment['is_deposit']:
                payment_type = "💰 Пополнение баланса"

            # Статус платежа с иконкой
            status_icons = {
                'pending': '⏳ ОЖИДАЕТ',
                'completed': '✅ ВЫПОЛНЕН',
                'rejected': '❌ ОТКЛОНЕН',
                'cancelled': '🚫 ОТМЕНЕН'
            }
            status = status_icons.get(payment['status'], payment['status'])

            text = f"""💰 <b>ДЕТАЛИ ПЛАТЕЖА</b>

    🆔 <b>ID платежа:</b> <code>{payment_id}</code>
    📋 <b>Тип:</b> {payment_type}
    {order_info}
    👤 <b>Пользователь:</b> {first_name} (@{username})
    🆔 <b>User ID:</b> <code>{payment['user_id']}</code>
    💵 <b>Сумма:</b> {payment['amount']} руб.
    💳 <b>Метод оплаты:</b> {payment['method']}
    🔄 <b>Статус:</b> {status}
    🎮 <b>Steam ID:</b> {payment['steam_id'] or 'Не указан'}
    📅 <b>Создан:</b> {payment['created_at'][:16]}
    📅 <b>Завершен:</b> {payment['completed_at'][:16] if payment['completed_at'] else 'Еще не завершен'}

    💡 <b>Действия:</b>"""

            buttons = []

            buttons = []

            # Кнопки в зависимости от статуса
            if payment['status'] == 'pending':
                buttons.append([  # ОБЯЗАТЕЛЬНО список внутри списка
                    {"text": "✅ Подтвердить", "callback_data": f"confirm_payment_{payment_id}"},
                    {"text": "❌ Отклонить", "callback_data": f"reject_payment_{payment_id}"}
                ])

            # Кнопки для дополнительной информации
            buttons.append([
                {"text": "👤 Профиль пользователя", "callback_data": f"user_profile_{payment['user_id']}"}
            ])

            if payment['order_id'] and payment['order_id'] != 'DEPOSIT':
                buttons.append([
                    {"text": "📦 Детали заказа", "callback_data": f"order_details_{payment['order_id']}"}
                ])

            buttons.append([
                {"text": "« Назад к платежам", "callback_data": "admin_payments"}
            ])

            # Используем упрощенный метод
            keyboard = {"inline_keyboard": buttons}
            self.bot.send_message(chat_id, text, keyboard)

        except Exception as e:
            print(f"❌ Ошибка показа деталей платежа: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки деталей платежа")

    def show_user_profile(self, chat_id, admin_id, user_id_to_show):
        """Показывает профиль пользователя для админа"""
        if not self.db.is_admin(admin_id):
            return

        try:
            user = self.db.get_user(int(user_id_to_show))
            if not user:
                self.bot.send_message(chat_id, "❌ Пользователь не найден")
                return

            # Статистика пользователя
            cursor = self.db.conn.execute(
                'SELECT COUNT(*), SUM(total_amount) FROM orders WHERE user_id = ? AND status = "completed"',
                (user_id_to_show,)
            )
            result = cursor.fetchone()
            orders_count = result[0] or 0
            total_spent = result[1] or 0

            text = f"""👤 <b>ПРОФИЛЬ ПОЛЬЗОВАТЕЛЯ</b>

    🆔 <b>ID:</b> <code>{user_id_to_show}</code>
    👤 <b>Имя:</b> {user['first_name']}
    📱 <b>Username:</b> @{user['username'] or 'Не указан'}
    💰 <b>Баланс:</b> {self.format_price_for_user(int(user_id_to_show), user['balance'])}
    💳 <b>Всего потрачено:</b> {self.format_price_for_user(int(user_id_to_show), total_spent)}
    📦 <b>Заказов:</b> {orders_count}
    🔗 <b>Реферальный код:</b> <code>{user['ref_code']}</code>
    💱 <b>Валюта:</b> {self.currency_system.get_currency_display(user['currency'])}
    📅 <b>Регистрация:</b> {user['registration_date'][:10]}"""

            buttons = [
                [{"text": "💰 Пополнить баланс", "callback_data": f"admin_add_balance_to_{user_id_to_show}"}],
                [{"text": "📦 История заказов", "callback_data": f"user_orders_{user_id_to_show}"}],
                [{"text": "💳 История платежей", "callback_data": f"user_payments_{user_id_to_show}"}],
                [{"text": "« Назад", "callback_data": "admin_payments"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

        except Exception as e:
            print(f"❌ Ошибка показа профиля пользователя: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки профиля")

    def show_order_details(self, chat_id, admin_id, order_id):
        """Показывает детали заказа для админа"""
        if not self.db.is_admin(admin_id):
            return

        try:
            order = self.db.get_order(order_id)
            if not order:
                self.bot.send_message(chat_id, "❌ Заказ не найден")
                return

            order_items = self.db.get_order_items(order_id)

            text = f"""📦 <b>ДЕТАЛИ ЗАКАЗА</b>

    🆔 <b>ID заказа:</b> <code>{order_id}</code>
    👤 <b>User ID:</b> <code>{order['user_id']}</code>
    💵 <b>Сумма:</b> {order['total_amount']} руб.
    🔄 <b>Статус:</b> {order['status']}
    📅 <b>Создан:</b> {order['created_at'][:16]}
    📅 <b>Завершен:</b> {order['completed_at'][:16] if order['completed_at'] else 'Еще не завершен'}

    🛍️ <b>Товары:</b>\n"""

            for item in order_items:
                product = self.db.get_product(item[2])
                if product:
                    text += f"• {product['name']} - {item[3]} шт. × {item[4]} руб.\n"

            buttons = [
                [{"text": "👤 Профиль пользователя", "callback_data": f"user_profile_{order['user_id']}"}],
                [{"text": "« Назад", "callback_data": "admin_payments"}]
            ]

            self.bot.send_message(chat_id, text, {"inline_keyboard": buttons})

        except Exception as e:
            print(f"❌ Ошибка показа деталей заказа: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки деталей заказа")

    def show_my_referrals_list(self, chat_id, user_id, message_id):
        """Показывает список рефералов пользователя"""
        try:
            # Получаем рефералов пользователя
            cursor = self.db.conn.execute(
                'SELECT user_id, username, first_name, registration_date FROM users WHERE referred_by = ? ORDER BY registration_date DESC',
                (user_id,)
            )
            referrals = cursor.fetchall()

            if not referrals:
                text = """📋 <b>ВАШИ РЕФЕРАЛЫ</b>

    У вас пока нет рефералов.

    💡 <b>Пригласите друзей по вашей реферальной ссылке и они появятся здесь!</b>

    🔗 Ваша ссылка активна и готова к использованию."""
            else:
                text = "📋 <b>ВАШИ РЕФЕРАЛЫ</b>\n\n"

                for i, ref in enumerate(referrals, 1):
                    reg_date = ref[3][:10] if ref[3] else "Неизвестно"
                    text += f"<b>{i}.</b> {ref[2]} (@{ref[1] or 'нет'})\n"
                    text += f"   📅 Зарегистрирован: {reg_date}\n"
                    text += f"   🆔 ID: <code>{ref[0]}</code>\n\n"

                text += f"💎 Всего рефералов: <b>{len(referrals)}</b>"

            buttons = [
                [{"text": "🔗 Реферальная ссылка", "callback_data": "share_ref"}],
                [{"text": "📊 Статистика", "callback_data": "referrals"}],
                [{"text": "« Назад", "callback_data": "referrals"}]
            ]

            if message_id:
                self.bot.edit_message_text(chat_id, message_id, text, self.create_keyboard(buttons, 2))
            else:
                self.bot.send_message(chat_id, text, self.create_keyboard(buttons, 2))

        except Exception as e:
            print(f"❌ Ошибка показа списка рефералов: {e}")
            self.bot.send_message(chat_id, "❌ Ошибка загрузки списка рефералов")

    def show_ref_help(self, chat_id, user_id, message_id):
        """Показывает справку по реферальной системе"""
        stats = self.ref_system.get_referral_stats(user_id)

        text = f"""💎 <b>КАК ПРИГЛАШАТЬ ДРУЗЕЙ</b>

    🎯 <b>Способы приглашения:</b>

    1. <b>Прямая ссылка</b> (самый эффективный):
       <code>{stats['ref_link']}</code>

    2. <b>Кнопка "Поделиться"</b> - автоматически создаст сообщение

    3. <b>Реферальный код</b>:
       Попросите друга ввести при старте:
       <code>/start {stats['ref_code']}</code>

    💰 <b>Что вы получаете:</b>
    • <b>50 руб.</b> сразу за каждого приглашенного
    • <b>{self.ref_system.ref_bonus_percent}%</b> с каждой покупки реферала
    • Бонусы начисляются на баланс мгновенно

    📱 <b>Где делиться ссылкой:</b>
    • 💬 Личные сообщения в Telegram
    • 👥 Группы и чаты
    • 📱 Другие мессенджеры
    • 🌐 Социальные сети

    🔗 <b>Ваша ссылка активна и готова к использованию!</b>"""

        buttons = [
            [{"text": "📤 Поделиться ссылкой", "callback_data": "share_ref"}],
            [{"text": "📋 Мои рефералы", "callback_data": "my_referrals_list"}],
            [{"text": "💰 Мой баланс", "callback_data": "balance"}],
            [{"text": "« Назад", "callback_data": "referrals"}]
        ]

        if message_id:
            self.bot.edit_message_text(chat_id, message_id, text, self.create_keyboard(buttons, 2))
        else:
            self.bot.send_message(chat_id, text, self.create_keyboard(buttons, 2))


class GiftSystem:
    def __init__(self, db, bot, balance_system):
        self.db = db
        self.bot = bot
        self.balance_system = balance_system
        self.active_discounts = {}  # {user_id: discount_data}

    def get_active_discount(self, user_id):
        """Получает активную скидку пользователя"""
        return self.active_discounts.get(user_id)

    def apply_discount_to_price(self, user_id, price):
        """Применяет скидку к цене"""
        discount = self.get_active_discount(user_id)
        if discount:
            discounted_price = price * (1 - discount['percent'] / 100)
            return round(discounted_price)
        return price

    def remove_discount(self, user_id):
        """Удаляет активную скидку пользователя"""
        if user_id in self.active_discounts:
            del self.active_discounts[user_id]

    def generate_promo_code(self, length=8):
        """Генерирует случайный промо-код"""
        chars = string.ascii_uppercase + string.digits
        return ''.join(random.choices(chars, k=length))

    def create_gift_balance(self, amount, usage_limit=1, expires_days=30, created_by=None):
        """Создает промо-код для пополнения баланса"""
        code = self.generate_promo_code()
        expires_at = (datetime.datetime.now() + datetime.timedelta(days=expires_days)).isoformat()

        success = self.db.create_promo_code(
            code=code,
            gift_type='balance',
            gift_value=amount,
            discount_percent=0,
            usage_limit=usage_limit,
            expires_at=expires_at,
            created_by=created_by
        )

        return code if success else None

    def create_gift_discount(self, percent, usage_limit=1, expires_days=30, created_by=None):
        """Создает промо-код для скидки"""
        code = self.generate_promo_code()
        expires_at = (datetime.datetime.now() + datetime.timedelta(days=expires_days)).isoformat()

        success = self.db.create_promo_code(
            code=code,
            gift_type='discount',
            gift_value=0,
            discount_percent=percent,
            usage_limit=usage_limit,
            expires_at=expires_at,
            created_by=created_by
        )

        return code if success else None

    def apply_promo_code(self, user_id, code):
        """Активирует промо-код для пользователя"""
        try:
            promo = self.db.get_promo_code(code)
            if not promo:
                return {"success": False, "message": "❌ Промо-код не найден или неактивен"}

            # Проверяем срок действия
            if promo['expires_at']:
                expires_date = datetime.datetime.fromisoformat(promo['expires_at'])
                if datetime.datetime.now() > expires_date:
                    return {"success": False, "message": "❌ Промо-код истек"}

            # Проверяем лимит использований
            if promo['usage_limit'] > 0 and promo['used_count'] >= promo['usage_limit']:
                return {"success": False, "message": "❌ Промо-код уже использован максимальное количество раз"}

            # Проверяем, не использовал ли пользователь уже этот код
            used_codes = self.db.get_user_used_promo_codes(user_id)
            for used_code in used_codes:
                if used_code[2] == code:  # promo_code
                    return {"success": False, "message": "❌ Вы уже использовали этот промо-код"}

            # Применяем подарок в зависимости от типа
            gift_received = ""

            if promo['gift_type'] == 'balance':
                amount = promo['gift_value']
                self.balance_system.add_balance(user_id, amount)
                gift_received = f"Баланс пополнен на {amount} руб."
                result_message = f"🎁 <b>ПОДАРОК АКТИВИРОВАН!</b>\n\n💰 На ваш баланс зачислено: <b>{amount} руб.</b>"

            elif promo['gift_type'] == 'discount':
                percent = promo['discount_percent']
                # Сохраняем скидку для пользователя
                self.active_discounts[user_id] = {
                    'percent': percent,
                    'code': code,
                    'expires_at': promo['expires_at']
                }
                gift_received = f"Скидка {percent}% на следующую покупку"
                result_message = f"""🎁 <b>ПОДАРОК АКТИВИРОВАН!</b>

    💎 Вы получили скидку: <b>{percent}%</b> на следующую покупку!

    💰 <b>Как это работает:</b>
    • Скидка автоматически применится при оформлении заказа
    • Действует на все товары в корзине
    • Активна до следующей покупки

    🛒 <b>Переходите в каталог и выбирайте товары!</b>"""

            else:
                return {"success": False, "message": "❌ Неизвестный тип подарка"}

            # Отмечаем код как использованный
            self.db.use_promo_code(user_id, code, gift_received)

            return {
                "success": True,
                "message": result_message,
                "gift_type": promo['gift_type'],
                "gift_value": promo['gift_type'] == 'balance' and promo['gift_value'] or promo['discount_percent']
            }

        except Exception as e:
            print(f"❌ Ошибка применения промо-кода: {e}")
            return {"success": False, "message": "❌ Произошла ошибка при активации промо-кода"}

class LanguageSystem:
    def __init__(self, db):
                self.db = db
                self.languages = LANGUAGES
                self.texts = TEXTS
                self.bot = None

    def set_bot(self, bot):
                """Устанавливает бота для отправки сообщений"""
                self.bot = bot

    def get_user_language(self, user_id):
                """Получает язык пользователя"""
                return self.db.get_user_language(user_id)

    def set_user_language(self, user_id, language_code):
                """Устанавливает язык пользователя"""
                if language_code in self.languages:
                    return self.db.update_user_language(user_id, language_code)
                return False

    def get_text(self, user_id, text_key):
                """Получает текст на языке пользователя"""
                language = self.get_user_language(user_id)
                return self.texts.get(language, {}).get(text_key, self.texts[DEFAULT_LANGUAGE].get(text_key, text_key))

    def get_language_display(self, language_code):
                """Получает отображаемое название языка"""
                if language_code in self.languages:
                    lang = self.languages[language_code]
                    return f"{lang['flag']} {lang['name']}"
                return f"🇺🇳 {language_code}"

    def show_language_selection(self, chat_id, user_id, message_id=None):
                """Показывает выбор языка"""
                if not self.bot:
                    return

                current_language = self.get_user_language(user_id)

                text = f"""🌐 <b>LANGUAGE SELECTION</b>
        🌐 <b>ВЫБОР ЯЗЫКА</b>
        🌐 <b>SELECCIÓN DE IDIOMA</b>

        Current language / Текущий язык / Idioma actual: 
        {self.get_language_display(current_language)}

        👇 Select your language / Выберите язык / Seleccione su idioma:"""

                buttons = []
                for lang_code, lang_info in self.languages.items():
                    is_current = "✅" if lang_code == current_language else ""
                    buttons.append({
                        "text": f"{is_current} {lang_info['flag']} {lang_info['name']}",
                        "callback_data": f"set_language_{lang_code}"
                    })

                buttons.append({"text": "« Назад / Back / Atrás", "callback_data": "back_main"})

                keyboard = {"inline_keyboard": [buttons[i:i + 2] for i in range(0, len(buttons), 2)]}

                if message_id:
                    self.bot.edit_message_text(chat_id, message_id, text, keyboard)
                else:
                    self.bot.send_message(chat_id, text, keyboard)

# ========== ЗАПУСК БОТА ==========
if __name__ == "__main__":
    # Удаляем старую базу данных если существует
    if os.path.exists('shop_bot.db'):
        try:
            os.remove('shop_bot.db')
            print("🗑️ Старая база данных удалена")
        except Exception as e:
            print(f"Ошибка при удалении базы: {e}")

    TOKEN = "8138588235:AAEEsrf6x-Q3bhlAUg2gBOr_y9x-YOe9uV8"
    bot = ShopBot(TOKEN)

    print("🟢 Бот запускается...")
    print("💳 Система оплаты: Карты, СБП, ЮMoney, Баланс")
    print("💱 Система валют: RUB, USD, EUR, KZT")
    print("🤖 Автопроверка платежей: каждые 30 секунд")
    print("🔔 Пуш-уведомления для админов: включены")
    print("🎁 Автовыдача: мгновенная после оплаты")
    print("👥 Реферальная система: активна")
    print("⚙️ Админ-панель: полностью рабочая")
    print("⏳ Ожидаем сообщения...")

    bot.run()