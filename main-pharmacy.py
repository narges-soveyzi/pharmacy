import time
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

API_TOKEN = "8501367121:AAHmtC08FHgsAa1cWhgHjND8dL0eSFItQcs"
bot = telebot.TeleBot(API_TOKEN)

ADMIN_ID = 6602699909
provider_token=""

user_state = {}
user_cart = {}


product_db = {
    "126": {"name": "پودر کراتین", "price": 25000000, "desc": "افزایش قدرت و حجم عضلات"},
    "127": {"name": "پودر وی", "price": 45000000, "desc": "ریکاوری و رشد عضلات"},
    "129": {"name": "ال کارنیتین", "price": 3000000, "desc": "کمک به چربی‌سوزی و انرژی"},
    "130": {"name": "ال آرژنین", "price": 2000000, "desc": "بهبود جریان خون و توان ورزشی"},
    "125": {"name": "لافارر", "price": 12200000, "desc": "ضدافتاب تحت لیسانس فرانسه"},
    "124": {"name": "لافارر", "price": 4000000, "desc": "کرم درمان کبودی لافارر"},
    "119": {"name": "لافارر", "price": 2900000, "desc": "تونر لافارر"},
    "122": {"name": "لافارر", "price": 6000000, "desc": "ترمیم کننده تحت لیسانس فرانسه"},
    "120": {"name": "لافارر", "price": 8000000, "desc":"DDکرم لافارر"},
    "117": {"name": "سیمپل", "price": 5500000, "desc": "تونر سیمپل"},
    "118": {"name": "سیمپل", "price": 5500000, "desc": "ژل شستشوی سیمپل"},
    "116": {"name": "سیمپل", "price": 5500000, "desc": "ژل شستشوی سیمپل"},
    "115": {"name": "سیمپل", "price": 5500000, "desc": "ژل شستشوی سیمپل"},
    "114": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "113": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "112": {"name": "یوروویتال", "price": 3500000, "desc": "یوروویتال"},
    "111": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "110": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "109": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "108": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "107": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "106": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "105": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "104": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "103": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "102": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},
    "101": {"name": "یوروویتال", "price": 3000000, "desc": "یوروویتال"},

   




    


}


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "سلام به داروخانه دکتر عرب زاده خوش آمدید 🌸")

    markup = InlineKeyboardMarkup(row_width=2)
    button1 = InlineKeyboardButton("محصولات", callback_data="products")
    button2 = InlineKeyboardButton("پشتیبانی", callback_data="support")
    button3 = InlineKeyboardButton("تماس با ما", callback_data="contact")
    button4 = InlineKeyboardButton("مشاوره دارویی", callback_data="consultation")
    button5 = InlineKeyboardButton("اطلاعات دارویی", callback_data="drug_info")
    button6 = InlineKeyboardButton("ثبت نسخه", callback_data="prescription")
    button7 = InlineKeyboardButton("مشاهده سبد خرید", callback_data="show_cart")
    button8 = InlineKeyboardButton("وارد کردن کد محصول", callback_data="enter_code")
    button9 = InlineKeyboardButton("پرداخت",callback_data="payment")

    markup.row(button1, button2, button3)
    markup.row(button4, button5, button6)
    markup.row(button7, button8,button9)

    bot.send_message(message.chat.id, "لطفا یکی از گزینه‌ها را انتخاب کنید:", reply_markup=markup)


@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    user_id = call.from_user.id


    if call.data == "products":
        markup = InlineKeyboardMarkup(row_width=2)
        markup.add(
            InlineKeyboardButton("💪 مکمل ورزشی", callback_data="Sports_supplement"),
            InlineKeyboardButton("🧴 آرایشی و بهداشتی", callback_data="Hygiene_cosmetics"),
            InlineKeyboardButton("💊 مولتی ویتامین ها", callback_data="multi_vitamins"),
            InlineKeyboardButton("🔙 بازگشت", callback_data="back_to_menu"),
        )
        bot.send_message(call.message.chat.id, "لطفا یکی از دسته‌بندی‌های محصولات را انتخاب کنید:", reply_markup=markup)


    elif call.data == "Sports_supplement":
        markup = InlineKeyboardMarkup(row_width=2)
        markup.add(
            InlineKeyboardButton("پودر کراتین", callback_data="product_creatine"),
            InlineKeyboardButton("پودر وی", callback_data="product_whey"),
            InlineKeyboardButton("ال کارنیتین", callback_data="product_carnitine"),
            InlineKeyboardButton("ال آرژنین", callback_data="product_arginine"),
            InlineKeyboardButton("🔙 بازگشت", callback_data="products"),
        )
        bot.send_message(call.message.chat.id, "محصولات مکمل ورزشی:", reply_markup=markup)

    elif call.data == "product_creatine":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("➕ افزودن به سبد خرید", callback_data="add_cart_creatine"),
            InlineKeyboardButton("➖ کسر از سبد خرید", callback_data="remove_cart_creatine"),
        )
        bot.send_message(call.message.chat.id, "پودر کراتین 💪\nقیمت: 25,000,000 ریال\nافزایش قدرت و حجم عضلات.", reply_markup=markup)

    elif call.data == "add_cart_creatine":
        user_cart.setdefault(user_id, {})
        user_cart[user_id].setdefault("کراتین", {"price": 25000000, "count": 0})
        user_cart[user_id]["کراتین"]["count"] += 1
        bot.send_message(call.message.chat.id, "✅ یک عدد کراتین به سبد خرید شما اضافه شد.")

    elif call.data == "remove_cart_creatine":
        if user_id in user_cart and "کراتین" in user_cart[user_id] and user_cart[user_id]["کراتین"]["count"] > 0:
            user_cart[user_id]["کراتین"]["count"] -= 1
            bot.send_message(call.message.chat.id, "➖ یک عدد کراتین از سبد خرید شما کسر شد.")
        else:
            bot.send_message(call.message.chat.id, "سبد خرید یا تعداد این محصول خالی است.")

    elif call.data == "product_whey":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("➕ افزودن به سبد خرید", callback_data="add_cart_whey"),
            InlineKeyboardButton("➖ کسر از سبد خرید", callback_data="remove_cart_whey"),
        )
        bot.send_message(call.message.chat.id, "پودر وی 🍶\nقیمت: 45,000,000 ریال\nریکاوری و رشد عضلات.", reply_markup=markup)

    elif call.data == "add_cart_whey":
        user_cart.setdefault(user_id, {})
        user_cart[user_id].setdefault("وی", {"price": 45000000, "count": 0})
        user_cart[user_id]["وی"]["count"] += 1
        bot.send_message(call.message.chat.id, "✅ یک عدد وی به سبد خرید شما اضافه شد.")

    elif call.data == "remove_cart_whey":
        if user_id in user_cart and "وی" in user_cart[user_id] and user_cart[user_id]["وی"]["count"] > 0:
            user_cart[user_id]["وی"]["count"] -= 1
            bot.send_message(call.message.chat.id, "➖ یک عدد وی از سبد خرید شما کسر شد.")
        else:
            bot.send_message(call.message.chat.id, "سبد خرید یا تعداد این محصول خالی است.")

    elif call.data == "product_carnitine":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("➕ افزودن به سبد خرید", callback_data="add_cart_carnitine"),
            InlineKeyboardButton("➖ کسر از سبد خرید", callback_data="remove_cart_carnitine"),
        )
        bot.send_message(call.message.chat.id, "ال کارنیتین 🔥\nقیمت: 3,000,000 ریال\nکمک به چربی‌سوزی و انرژی.", reply_markup=markup)

    elif call.data == "add_cart_carnitine":
        user_cart.setdefault(user_id, {})
        user_cart[user_id].setdefault("ال کارنیتین", {"price": 3000000, "count": 0})
        user_cart[user_id]["ال کارنیتین"]["count"] += 1
        bot.send_message(call.message.chat.id, "✅ یک عدد ال کارنیتین به سبد خرید شما اضافه شد.")

    elif call.data == "remove_cart_carnitine":
        if user_id in user_cart and "ال کارنیتین" in user_cart[user_id] and user_cart[user_id]["ال کارنیتین"]["count"] > 0:
            user_cart[user_id]["ال کارنیتین"]["count"] -= 1
            bot.send_message(call.message.chat.id, "➖ یک عدد ال کارنیتین از سبد خرید شما کسر شد.")
        else:
            bot.send_message(call.message.chat.id, "سبد خرید یا تعداد این محصول خالی است.")

    elif call.data == "product_arginine":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("➕ افزودن به سبد خرید", callback_data="add_cart_arginine"),
            InlineKeyboardButton("➖ کسر از سبد خرید", callback_data="remove_cart_arginine"),
        )
        bot.send_message(call.message.chat.id, "ال آرژنین 💊\nقیمت: 2,000,000 ریال\nبهبود جریان خون و توان ورزشی.", reply_markup=markup)
    elif call.data == "add_cart_arginine":
        user_cart.setdefault(user_id, {})
        user_cart[user_id].setdefault("ال آرژنین", {"price": 2000000, "count": 0})
        user_cart[user_id]["ال آرژنین"]["count"] += 1
        bot.send_message(call.message.chat.id, "✅ یک عدد ال آرژنین به سبد خرید شما اضافه شد.")

    elif call.data == "remove_cart_arginine":
        if user_id in user_cart and "ال آرژنین" in user_cart[user_id] and user_cart[user_id]["ال آرژنین"]["count"] > 0:
            user_cart[user_id]["ال آرژنین"]["count"] -= 1
            bot.send_message(call.message.chat.id, "➖ یک عدد ال آرژنین از سبد خرید شما کسر شد.")
        else:
            bot.send_message(call.message.chat.id, "سبد خرید یا تعداد این محصول خالی است.")


    elif call.data == "Hygiene_cosmetics":
        markup = InlineKeyboardMarkup(row_width=2)
        markup.add(
            InlineKeyboardButton("لافارر", callback_data="brand_lafarrerr"),
            InlineKeyboardButton("فیس دوکس", callback_data="brand_facedoux"),
            InlineKeyboardButton("ویتالیر", callback_data="brand_vitalayer"),
            InlineKeyboardButton("درماتیپیک", callback_data="brand_dermatypique"),
            InlineKeyboardButton("بیول", callback_data="brand_biol"),
            InlineKeyboardButton("سیمپل", callback_data="brand_simple"),
            InlineKeyboardButton("ژنو", callback_data="brand_geneva"),
            InlineKeyboardButton("سریتا", callback_data="brand_cerita"),
            InlineKeyboardButton("🔙 بازگشت", callback_data="products"),
        )
        bot.send_message(call.message.chat.id, "برندهای آرایشی و بهداشتی:", reply_markup=markup)

    elif call.data == "brand_lafarrerr":
        bot.send_message(call.message.chat.id, "محصولات برند لافارر 🌸 کیفیت عالی تحت لیسانس فرانسه")

    elif call.data == "brand_facedoux":
        bot.send_message(call.message.chat.id, "محصولات برند فیس دوکس 🌸 کیفیت عالی و قیمت مناسب")

    elif call.data == "brand_vitalayer":
        bot.send_message(call.message.chat.id, "محصولات برند ویتالیر 🌸 کیفیت فوق‌العاده و قیمت عالی")

    elif call.data == "brand_dermatypique":
        bot.send_message(call.message.chat.id, "محصولات برند درماتیپیک 🌸 تحت لیسانس فرانسه با کیفیت بالا")

    elif call.data == "brand_biol":
        bot.send_message(call.message.chat.id, "محصولات برند بیول 🌸 ایرانی با قیمت مناسب و کیفیت خوب")

    elif call.data == "brand_simple":
        bot.send_message(call.message.chat.id, "محصولات برند سیمپل 🌸 شوینده‌های عالی مخصوص پوست حساس")

    elif call.data == "brand_geneva":
        bot.send_message(call.message.chat.id, "محصولات برند ژنو 🌸 تحت لیسانس سوییس، ضدچروک‌های معروف")

    elif call.data == "brand_cerita":
        bot.send_message(call.message.chat.id, "محصولات برند سریتا 🌸 ایرانی، معروف به سرم‌های ابرو و مژه")


    elif call.data == "multi_vitamins":
        markup = InlineKeyboardMarkup(row_width=2)
        markup.add(
            InlineKeyboardButton("سوپرابیون", callback_data="brand_suprabion"),
            InlineKeyboardButton("یوروویتال", callback_data="brand_eurovital"),
            InlineKeyboardButton("دانا", callback_data="brand_dana"),
            InlineKeyboardButton("🔙 بازگشت", callback_data="products"),
        )
        bot.send_message(call.message.chat.id, "برندهای مولتی‌ویتامین:", reply_markup=markup)

    elif call.data == "brand_suprabion":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("➕ افزودن به سبد خرید", callback_data="add_cart_suprabion"),
            InlineKeyboardButton("🔙 بازگشت", callback_data="multi_vitamins"),
        )
        bot.send_message(call.message.chat.id, "سوپرابیون 💊\nقیمت: 6,000,000 ریال\nکیفیت عالی تحت لیسانس سوییس.", reply_markup=markup)
    elif call.data == "add_cart_suprabion":
        user_cart.setdefault(user_id, {})
        user_cart[user_id].setdefault("سوپرابیون", {"price": 6000000, "count": 0})
        user_cart[user_id]["سوپرابیون"]["count"] += 1
        bot.send_message(call.message.chat.id, "✅ سوپرابیون به سبد خرید شما اضافه شد.")

    elif call.data == "brand_eurovital":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("➕ افزودن به سبد خرید", callback_data="add_cart_eurovital"),
            InlineKeyboardButton("🔙 بازگشت", callback_data="multi_vitamins"),
        )
        bot.send_message(call.message.chat.id, "یوروویتال 💊\nقیمت: 5,000,000 ریال (۳۰ عددی)\nکیفیت آلمانی و معتبر.", reply_markup=markup)

    elif call.data == "add_cart_eurovital":
        user_cart.setdefault(user_id, {})
        user_cart[user_id].setdefault("یوروویتال", {"price": 5000000, "count": 0})
        user_cart[user_id]["یوروویتال"]["count"] += 1
        bot.send_message(call.message.chat.id, "✅ یوروویتال به سبد خرید شما اضافه شد.")

    elif call.data == "brand_dana":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("➕ افزودن به سبد خرید", callback_data="add_cart_dana"),
            InlineKeyboardButton("🔙 بازگشت", callback_data="multi_vitamins"),
        )
        bot.send_message(call.message.chat.id, "دانا 💊\nقیمت: 4,000,000 ریال\nبرند ایرانی با کیفیت خوب.", reply_markup=markup)

    elif call.data == "add_cart_dana":
        user_cart.setdefault(user_id, {})
        user_cart[user_id].setdefault("دانا", {"price": 4000000, "count": 0})
        user_cart[user_id]["دانا"]["count"] += 1
        bot.send_message(call.message.chat.id, "✅ دانا به سبد خرید شما اضافه شد.")

  
    elif call.data == "support":
        user_state[user_id] = "waiting_support"
        bot.send_message(call.message.chat.id, "بخش پشتیبانی در خدمت شماست.\nلطفا سوال خود را همراه با شماره تماس یا آیدی تلگرام ارسال کنید 📝")

    elif call.data == "contact":
        contact_text = (
            "📞 شماره تماس: 09981212552\n"
            "📱 اینستاگرام: https://www.instagram.com/pharmacy_arabzade\n"
            "🏢 آدرس: تهرانپارس، میدان رهبر، داروخانه دکتر عرب زاده"
        )
        bot.send_message(call.message.chat.id, contact_text)


    elif call.data == "consultation":
        user_state[user_id] = "waiting_consultation"
        bot.send_message(call.message.chat.id, "لطفا سوال دارویی یا پزشکی خود را همراه با شماره تماس یا آیدی تلگرام ارسال کنید 📝")


    elif call.data == "drug_info":
        info_text = (
            "✨ راهنمای مصرف مولتی‌ویتامین‌ها ✨\n\n"
            "☀️ ویتامین D: صبح‌ها همراه غذاهای چرب برای جذب بهتر.\n"
            "🍊 ویتامین C: صبح یا ظهر، همراه وعده غذایی.\n"
            "🩸 آهن: شب‌ها قبل خواب، با معده خالی (بدون چای یا لبنیات).\n"
            "🌙 منیزیم: شب‌ها قبل خواب، برای آرامش و خواب بهتر.\n"
            "🦴 کلسیم: عصر یا شب، همراه غذا.\n"
            "⚡ زینک: بعد از ناهار یا شام.\n"
            "💡 ویتامین‌های گروه B: صبح‌ها، انرژی‌زا.\n"
            "🐟 امگا 3: بعد از ناهار یا شام، همراه غذا.\n"
        )
        bot.send_message(call.message.chat.id, info_text)

 
    elif call.data == "prescription":
        user_state[user_id] = "waiting_prescription"
        bot.send_message(call.message.chat.id, "لطفا کد ملی و کد رهگیری خود را ارسال کنید همراه با شماره تماس یا آیدی.\nمثال: 1234567890 - 98765")


    elif call.data == "show_cart":
        cart_items = user_cart.get(user_id, {})
        if cart_items:
            total = 0
            lines = []
            for product, info in cart_items.items():
                if info["count"] > 0:
                    lines.append(f"{product} × {info['count']} = {info['price'] * info['count']} ریال")
                    total += info["price"] * info["count"]
            if lines:
                text = "🛒 سبد خرید شما:\n" + "\n".join(lines) + f"\n\n💰 جمع کل: {total} ریال"
            else:
                text = "سبد خرید شما خالی است ❌"
            bot.send_message(call.message.chat.id, text)
        else:
            bot.send_message(call.message.chat.id, "سبد خرید شما خالی است ❌")

    elif call.data == "enter_code":
        user_state[user_id] = "waiting_product_code"
        bot.send_message(call.message.chat.id, "لطفا کد محصولی که در کانال دیدید را وارد کنید 📝")


    elif call.data.startswith("add_code_"):
        code = call.data.replace("add_code_", "")
        if code in product_db:
            product = product_db[code]
            name = product["name"]
            price = product["price"]
            user_cart.setdefault(user_id, {})
            user_cart[user_id].setdefault(name, {"price": price, "count": 0})
            user_cart[user_id][name]["count"] += 1
            bot.send_message(call.message.chat.id, f"✅ {name} به سبد خرید شما اضافه شد.")
        else:
            bot.send_message(call.message.chat.id, "❌ کد محصول نامعتبر است.")

    elif call.data=="payment":
        text=(
            "گـــرچه که قابل شـــماراهم ندارد دوست عزیز😍🤍\n\n"
            "لطفا مبلغ سفارش را به شماره کارت زیر وارد کنید:🌙\n\n"
            "5022-2915-2820-1104شماره کارت:👤\n\n"
            "به نام:نرگس سویزی\n\n"
            "لطفا پس از پرداخت رسید را برای قسمت پشتیبانی ارسال فرمایید📩\n\n"
            "با تشکر از خرید شما,ارزوی تندرستی و دل شاد برای شما دارم\n\n🍊☀"
            )
        bot.send_message(call.message.chat.id,text)
        user_state[user_id]="waiting_payment_receipt"

    elif call.data == "back_to_menu":
        start(call.message)


@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    user_id = message.from_user.id
    if user_state.get(user_id)=="waiting_payment_receipt":
        user_state[user_id]=None
        user_name=message.from_user.first_name or" "
        bot.send_message(
            ADMIN_ID,
            f"رسید پرداخت جدید:\nکاربر:{user_name} (ID:{user_id}) \n  رسید {message.text}"

        )
        bot.send_message(message.chat.id,"رسید شما ثبت شد و برای پشتیبانی ارسال شد")


    elif user_state.get(user_id) == "waiting_support":
        user_state[user_id] = None
        user_name = message.from_user.first_name or ""
        bot.send_message(
            ADMIN_ID,
            f"📩 پیام پشتیبانی:\n👤 کاربر: {user_name} (ID: {user_id})\n📝 متن: {message.text}"
        )
        bot.send_message(message.chat.id, "✅ اطلاعات شما ثبت شد و برای پشتیبانی ارسال گردید.")


    elif user_state.get(user_id) == "waiting_consultation":
        user_state[user_id] = None
        user_name = message.from_user.first_name or ""
        bot.send_message(
            ADMIN_ID,
            f"📩 درخواست مشاوره جدید:\n👤 کاربر: {user_name} (ID: {user_id})\n📝 سوال: {message.text}"
        )
        bot.send_message(message.chat.id, "✅ سوال شما ثبت شد و برای مشاور دارویی ارسال گردید.")


    elif user_state.get(user_id) == "waiting_prescription":
        user_state[user_id] = None
        user_name = message.from_user.first_name or ""
        bot.send_message(
            ADMIN_ID,
            f"📩 نسخه جدید ارسال شد:\n👤 کاربر: {user_name} (ID: {user_id})\n📝 اطلاعات: {message.text}"
        )
        bot.send_message(message.chat.id, "✅ اطلاعات شما ثبت شد و برای داروخانه ارسال گردید.")


    elif user_state.get(user_id) == "waiting_product_code":
        user_state[user_id] = None
        product_code = message.text.strip()
        if product_code in product_db:
            product = product_db[product_code]
            bot.send_message(
                message.chat.id,
                f"🔎 محصول یافت شد:\n{product['name']}\n💰 قیمت: {product['price']} ریال\n📖 توضیحات: {product['desc']}"
            )
         
            markup = InlineKeyboardMarkup(row_width=1)
            markup.add(InlineKeyboardButton("➕ افزودن به سبد خرید", callback_data=f"add_code_{product_code}"))
            bot.send_message(message.chat.id, "می‌خواید به سبد خرید اضافه بشه؟", reply_markup=markup)
        else:
            bot.send_message(message.chat.id, "❌ محصولی با این کد یافت نشد. لطفا دوباره بررسی کنید.")


bot.infinity_polling()
