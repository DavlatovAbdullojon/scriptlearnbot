"""
Telegram-бот для изучения языков программирования
Интерфейс: таджикский язык
Технологии: Python, aiogram 3, FSM
"""

import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage

# ==================== ТОКЕН БОТА ====================
BOT_TOKEN = "7968237951:AAErQ6UAHn-Ui3ftFJqWfsdPB_0JyV4xc2k"  # <-- Сюда вставьте токен от @BotFather
# ====================================================

logging.basicConfig(level=logging.INFO)

# ==================== ДАННЫЕ О ЯЗЫКАХ ====================
LANGUAGES = {
    "python": {
        "name": "🐍 Python",
        "info": (
            "🐍 <b>Python</b>\n\n"
            "📌 <b>Ин чӣ гуна забон аст?</b>\n"
            "Python — забони барномасозии сатҳи баланд буда, хонданаш осон ва синтаксиси содда дорад. "
            "Яке аз маъмултарин забонҳо дар ҷаҳон мебошад.\n\n"
            "🌍 <b>Дар куҷо истифода мешавад?</b>\n"
            "• Таҳлили маълумот (Data Science)\n"
            "• Зеҳни сунъӣ (AI / ML)\n"
            "• Сохтани сайтҳо (Django, Flask)\n"
            "• Автоматикасозии вазифаҳо\n"
            "• Ботҳои Telegram\n\n"
            "✅ <b>Бартариҳо:</b>\n"
            "• Синтаксиси хеле содда\n"
            "• Ҷомеаи бузург ва дастгирии хуб\n"
            "• Китобхонаҳои зиёд\n"
            "• Барои навомӯзон мувофиқтарин\n\n"
            "📊 <b>Сатҳи мушкилӣ барои навомӯзон:</b>\n"
            "⭐⭐☆☆☆ — Осон\n\n"
            "📚 <b>Чӣ тавр оғоз кардан?</b>\n"
            "1. Сайти расмӣ: python.org\n"
            "2. Курсҳои ройгон дар YouTube\n"
            "3. Платформаи CodeWars ё LeetCode\n\n"
            "💻 <b>Чиро насб кардан лозим аст?</b>\n"
            "• Python 3.x аз python.org\n"
            "• VS Code ё PyCharm (муҳаррири код)\n\n"
            "🚀 <b>Аввалин лоиҳаи хурд:</b>\n"
            "Мошинҳисобкунаки оддӣ бисозед ки ҷамъ, тарҳ, зарб ва тақсимро иҷро кунад!"
        )
    },
    "javascript": {
        "name": "🌐 JavaScript",
        "info": (
            "🌐 <b>JavaScript</b>\n\n"
            "📌 <b>Ин чӣ гуна забон аст?</b>\n"
            "JavaScript — забони асосии барномасозии веб буда, барои сохтани саҳифаҳои интерактивӣ "
            "истифода мешавад. Ҳар браузер онро дастгирӣ мекунад.\n\n"
            "🌍 <b>Дар куҷо истифода мешавад?</b>\n"
            "• Фронтенди веб (React, Vue, Angular)\n"
            "• Бэкенд (Node.js)\n"
            "• Барномаҳои мобилӣ (React Native)\n"
            "• Бозиҳои браузерӣ\n\n"
            "✅ <b>Бартариҳо:</b>\n"
            "• Дар ҳама браузер кор мекунад\n"
            "• Натиҷа фавран дар браузер намоён мешавад\n"
            "• Ҷомеаи хеле бузург\n"
            "• Имконияти фронтенд ва бэкенд\n\n"
            "📊 <b>Сатҳи мушкилӣ барои навомӯзон:</b>\n"
            "⭐⭐⭐☆☆ — Миёна\n\n"
            "📚 <b>Чӣ тавр оғоз кардан?</b>\n"
            "1. Сайти MDN Web Docs\n"
            "2. javascript.info — дарсномаи беҳтарин\n"
            "3. freeCodeCamp.org\n\n"
            "💻 <b>Чиро насб кардан лозим аст?</b>\n"
            "• Браузер (Chrome, Firefox)\n"
            "• VS Code\n"
            "• Node.js (барои бэкенд)\n\n"
            "🚀 <b>Аввалин лоиҳаи хурд:</b>\n"
            "Саҳифаи HTML бо тугмае созед ки рангашро иваз кунад!"
        )
    },
    "java": {
        "name": "☕ Java",
        "info": (
            "☕ <b>Java</b>\n\n"
            "📌 <b>Ин чӣ гуна забон аст?</b>\n"
            "Java — забони барномасозии объектгаро буда, аз соли 1995 мавҷуд аст. "
            "Принсипи асосиаш: 'Як маротиба бинавис — ҳама ҷо иҷро кун'.\n\n"
            "🌍 <b>Дар куҷо истифода мешавад?</b>\n"
            "• Барномаҳои Android\n"
            "• Системаҳои корпоративӣ\n"
            "• Бэкенди веб (Spring Framework)\n"
            "• Бозиҳо (Minecraft бо Java навишта шудааст!)\n\n"
            "✅ <b>Бартариҳо:</b>\n"
            "• Хеле устувор ва боэтимод\n"
            "• Дар ҳама платформа кор мекунад\n"
            "• Дар корпоратсияҳо хеле маъмул\n"
            "• Ҷомеаи қавӣ\n\n"
            "📊 <b>Сатҳи мушкилӣ барои навомӯзон:</b>\n"
            "⭐⭐⭐☆☆ — Миёна\n\n"
            "📚 <b>Чӣ тавр оғоз кардан?</b>\n"
            "1. java.com — сайти расмӣ\n"
            "2. Baeldung.com — дарсҳои хуб\n"
            "3. Курсҳои YouTube\n\n"
            "💻 <b>Чиро насб кардан лозим аст?</b>\n"
            "• JDK (Java Development Kit)\n"
            "• IntelliJ IDEA ё Eclipse\n\n"
            "🚀 <b>Аввалин лоиҳаи хурд:</b>\n"
            "Барномаи тасодуфии рақам созед!"
        )
    },
    "c": {
        "name": "⚙️ C",
        "info": (
            "⚙️ <b>C</b>\n\n"
            "📌 <b>Ин чӣ гуна забон аст?</b>\n"
            "C — яке аз қадимтарин ва пуриқтидортарин забонҳои барномасозӣ. "
            "Асоси бисёр забонҳои дигар (C++, Java, Python) аст.\n\n"
            "🌍 <b>Дар куҷо истифода мешавад?</b>\n"
            "• Системаҳои оператсионӣ (Linux, Windows)\n"
            "• Микроконтроллерҳо ва дастгоҳҳои ҷосус\n"
            "• Драйверҳои компютерӣ\n"
            "• Барномаҳои суръатнок\n\n"
            "✅ <b>Бартариҳо:</b>\n"
            "• Хеле суръатнок\n"
            "• Идоракунии мустақими хотира\n"
            "• Дарки амиқи компютер\n\n"
            "📊 <b>Сатҳи мушкилӣ барои навомӯзон:</b>\n"
            "⭐⭐⭐⭐☆ — Мушкил\n\n"
            "📚 <b>Чӣ тавр оғоз кардан?</b>\n"
            "1. Китоби 'The C Programming Language'\n"
            "2. learn-c.org\n"
            "3. Курсҳои CS50 (Harvard)\n\n"
            "💻 <b>Чиро насб кардан лозим аст?</b>\n"
            "• GCC (компилятор)\n"
            "• VS Code ё Code::Blocks\n\n"
            "🚀 <b>Аввалин лоиҳаи хурд:</b>\n"
            "Барномаи ҳисоби факториал бисозед!"
        )
    },
    "cpp": {
        "name": "🔧 C++",
        "info": (
            "🔧 <b>C++</b>\n\n"
            "📌 <b>Ин чӣ гуна забон аст?</b>\n"
            "C++ — забони пурқувват буда, аз забони C таҳия шудааст. "
            "Имкониятҳои объектгаро ва суръати баланд дорад.\n\n"
            "🌍 <b>Дар куҷо истифода мешавад?</b>\n"
            "• Бозиҳои компютерӣ (Unreal Engine)\n"
            "• Барномаҳои системавӣ\n"
            "• Браузерҳо (Chrome бо C++ навишта шудааст)\n"
            "• Рақобатпазир барномасозӣ\n\n"
            "✅ <b>Бартариҳо:</b>\n"
            "• Хеле суръатнок\n"
            "• Назорати пурраи хотира\n"
            "• Барои бозиҳо беҳтарин\n\n"
            "📊 <b>Сатҳи мушкилӣ барои навомӯзон:</b>\n"
            "⭐⭐⭐⭐☆ — Мушкил\n\n"
            "📚 <b>Чӣ тавр оғоз кардан?</b>\n"
            "1. cplusplus.com\n"
            "2. learncpp.com\n"
            "3. Курсҳои YouTube\n\n"
            "💻 <b>Чиро насб кардан лозим аст?</b>\n"
            "• MinGW ё GCC\n"
            "• Visual Studio ё VS Code\n\n"
            "🚀 <b>Аввалин лоиҳаи хурд:</b>\n"
            "Бозии 'Рақами пинҳонро тахмин кун' бисозед!"
        )
    },
    "csharp": {
        "name": "💎 C#",
        "info": (
            "💎 <b>C#</b>\n\n"
            "📌 <b>Ин чӣ гуна забон аст?</b>\n"
            "C# — забони муосири объектгаро аз Microsoft. "
            "Синтаксиси нозук ва имкониятҳои зиёд дорад.\n\n"
            "🌍 <b>Дар куҷо истифода мешавад?</b>\n"
            "• Бозиҳо (Unity Engine)\n"
            "• Барномаҳои Windows\n"
            "• Бэкенди веб (.NET)\n"
            "• Барномаҳои корпоративӣ\n\n"
            "✅ <b>Бартариҳо:</b>\n"
            "• Синтаксиси тоза\n"
            "• Дастгирии қавии Microsoft\n"
            "• Барои Unity беҳтарин интихоб\n"
            "• Мустаҳкам ва боэтимод\n\n"
            "📊 <b>Сатҳи мушкилӣ барои навомӯзон:</b>\n"
            "⭐⭐⭐☆☆ — Миёна\n\n"
            "📚 <b>Чӣ тавр оғоз кардан?</b>\n"
            "1. learn.microsoft.com\n"
            "2. Курсҳои YouTube\n"
            "3. Unity барои бозиҳо\n\n"
            "💻 <b>Чиро насб кардан лозим аст?</b>\n"
            "• .NET SDK\n"
            "• Visual Studio (Community)\n\n"
            "🚀 <b>Аввалин лоиҳаи хурд:</b>\n"
            "Барномаи рӯйхати вазифаҳо (To-Do List) бисозед!"
        )
    },
    "php": {
        "name": "🐘 PHP",
        "info": (
            "🐘 <b>PHP</b>\n\n"
            "📌 <b>Ин чӣ гуна забон аст?</b>\n"
            "PHP — забони барномасозии серверӣ буда, барои сохтани сайтҳои динамикӣ "
            "истифода мешавад. Беш аз 75% сайтҳои ҷаҳон бо PHP кор мекунанд.\n\n"
            "🌍 <b>Дар куҷо истифода мешавад?</b>\n"
            "• Сайтҳои динамикӣ\n"
            "• WordPress, Joomla, Drupal\n"
            "• Мағозаҳои онлайн\n"
            "• Системаҳои идоракунии мазмун\n\n"
            "✅ <b>Бартариҳо:</b>\n"
            "• Барои веб беҳтарин\n"
            "• Ёдгирии осон\n"
            "• Хостингҳои арзон\n"
            "• Ҷомеаи бузург\n\n"
            "📊 <b>Сатҳи мушкилӣ барои навомӯзон:</b>\n"
            "⭐⭐☆☆☆ — Осон\n\n"
            "📚 <b>Чӣ тавр оғоз кардан?</b>\n"
            "1. php.net — сайти расмӣ\n"
            "2. w3schools.com/php\n"
            "3. Курсҳои YouTube\n\n"
            "💻 <b>Чиро насб кардан лозим аст?</b>\n"
            "• XAMPP ё WAMP (PHP + Apache + MySQL)\n"
            "• VS Code\n\n"
            "🚀 <b>Аввалин лоиҳаи хурд:</b>\n"
            "Форми тамос бо ирсоли почтаи электронӣ бисозед!"
        )
    },
    "go": {
        "name": "🦫 Go",
        "info": (
            "🦫 <b>Go (Golang)</b>\n\n"
            "📌 <b>Ин чӣ гуна забон аст?</b>\n"
            "Go — забони муосир аз Google, ки барои суръат ва содагӣ тарроҳӣ шудааст. "
            "Барои хидматҳои булутӣ хеле маъмул аст.\n\n"
            "🌍 <b>Дар куҷо истифода мешавад?</b>\n"
            "• Хидматҳои булутӣ (Docker, Kubernetes)\n"
            "• API серверҳо\n"
            "• Барномаҳои шабакавӣ\n"
            "• DevOps ва абзорҳои CLI\n\n"
            "✅ <b>Бартариҳо:</b>\n"
            "• Хеле суръатнок\n"
            "• Синтаксиси содда\n"
            "• Кори самараноки баробарӣ\n"
            "• Компилятсияи тез\n\n"
            "📊 <b>Сатҳи мушкилӣ барои навомӯзон:</b>\n"
            "⭐⭐⭐☆☆ — Миёна\n\n"
            "📚 <b>Чӣ тавр оғоз кардан?</b>\n"
            "1. go.dev/tour — таълими интерактивӣ\n"
            "2. gobyexample.com\n"
            "3. Курсҳои YouTube\n\n"
            "💻 <b>Чиро насб кардан лозим аст?</b>\n"
            "• Go аз go.dev\n"
            "• VS Code бо иловаи Go\n\n"
            "🚀 <b>Аввалин лоиҳаи хурд:</b>\n"
            "Сервери HTTP-и содда бисозед!"
        )
    },
    "rust": {
        "name": "🦀 Rust",
        "info": (
            "🦀 <b>Rust</b>\n\n"
            "📌 <b>Ин чӣ гуна забон аст?</b>\n"
            "Rust — забони системавии муосир аз Mozilla, ки барои бехатарии хотира "
            "ва суръати баланд шинохта шудааст. Солҳои зиёд маҳбубтарин забон буд.\n\n"
            "🌍 <b>Дар куҷо истифода мешавад?</b>\n"
            "• Барномасозии системавӣ\n"
            "• WebAssembly\n"
            "• Бозиҳо ва муҳаррикҳо\n"
            "• Блокчейн ва криптовалюта\n\n"
            "✅ <b>Бартариҳо:</b>\n"
            "• Хатогиҳои хотираро дар вақти компилятсия пешгирӣ мекунад\n"
            "• Суръати хеле баланд\n"
            "• Муосир ва дорои оянда\n\n"
            "📊 <b>Сатҳи мушкилӣ барои навомӯзон:</b>\n"
            "⭐⭐⭐⭐⭐ — Хеле мушкил\n\n"
            "📚 <b>Чӣ тавр оғоз кардан?</b>\n"
            "1. doc.rust-lang.org/book — китоби расмӣ\n"
            "2. rustlings — машқҳои интерактивӣ\n"
            "3. Курсҳои YouTube\n\n"
            "💻 <b>Чиро насб кардан лозим аст?</b>\n"
            "• rustup аз rustup.rs\n"
            "• VS Code бо иловаи rust-analyzer\n\n"
            "🚀 <b>Аввалин лоиҳаи хурд:</b>\n"
            "Барномаи ҳисоби рақамҳои Фибоначчи бисозед!"
        )
    },
    "dart": {
        "name": "🎯 Dart",
        "info": (
            "🎯 <b>Dart</b>\n\n"
            "📌 <b>Ин чӣ гуна забон аст?</b>\n"
            "Dart — забони муосир аз Google, ки асосан бо Flutter барои "
            "сохтани барномаҳои мобилӣ истифода мешавад.\n\n"
            "🌍 <b>Дар куҷо истифода мешавад?</b>\n"
            "• Барномаҳои мобилӣ (Flutter)\n"
            "• Барномаҳои веб\n"
            "• Барномаҳои Desktop\n"
            "• Хидматҳои пушти саҳна\n\n"
            "✅ <b>Бартариҳо:</b>\n"
            "• Як код барои iOS ва Android\n"
            "• Синтаксиси осон (монанди Java)\n"
            "• Flutter хеле маъмул аст\n"
            "• Ҷомеаи рӯ ба рушд\n\n"
            "📊 <b>Сатҳи мушкилӣ барои навомӯзон:</b>\n"
            "⭐⭐⭐☆☆ — Миёна\n\n"
            "📚 <b>Чӣ тавр оғоз кардан?</b>\n"
            "1. dart.dev — сайти расмӣ\n"
            "2. flutter.dev — барои Flutter\n"
            "3. Курсҳои YouTube\n\n"
            "💻 <b>Чиро насб кардан лозим аст?</b>\n"
            "• Dart SDK ё Flutter SDK\n"
            "• VS Code бо иловаи Flutter/Dart\n\n"
            "🚀 <b>Аввалин лоиҳаи хурд:</b>\n"
            "Барномаи мобилии оддии 'Салом, ҷаҳон!' бо Flutter бисозед!"
        )
    }
}

# ==================== МАСЪАЛАҲО (ЗАДАНИЯ) ====================
# Ҳар забон 3 масъала дорад
# "keywords" — калимаҳои калидӣ барои санҷиши ҷавоб
TASKS = {
    "python": [
        {
            "question": (
                "📝 <b>Масъала 1 аз 3 — Python</b>\n\n"
                "Ба Python чӣ тавр матн чоп мекунанд?\n"
                "Масалан, нависед ки 'Салом' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["print", "салом", "hello"],
            "correct_answer_hint": "print('Салом')"
        },
        {
            "question": (
                "📝 <b>Масъала 2 аз 3 — Python</b>\n\n"
                "Дар Python чӣ тавр тағирёбанда (переменная) эълон мекунанд?\n"
                "Тағирёбандаи 'ном' бо қимати 'Алӣ' бисозед.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["ном", "ali", "алӣ", "=", "nom"],
            "correct_answer_hint": "ном = 'Алӣ'"
        },
        {
            "question": (
                "📝 <b>Масъала 3 аз 3 — Python</b>\n\n"
                "Дар Python чӣ тавр шарт (if) навишта мешавад?\n"
                "Бинависед ки агар x > 5 бошад, 'Калон аст' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["if", "x", ">", "5", "print"],
            "correct_answer_hint": "if x > 5:\n    print('Калон аст')"
        }
    ],
    "javascript": [
        {
            "question": (
                "📝 <b>Масъала 1 аз 3 — JavaScript</b>\n\n"
                "Дар JavaScript чӣ тавр матн дар консол чоп мекунанд?\n"
                "Бинависед ки 'Салом' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["console.log", "салом", "hello"],
            "correct_answer_hint": "console.log('Салом')"
        },
        {
            "question": (
                "📝 <b>Масъала 2 аз 3 — JavaScript</b>\n\n"
                "Дар JavaScript чӣ тавр тағирёбанда эълон мекунанд?\n"
                "Тағирёбандаи 'ном' бо қимати 'Алӣ' бисозед.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["let", "var", "const", "ном", "ali", "алӣ", "="],
            "correct_answer_hint": "let ном = 'Алӣ'"
        },
        {
            "question": (
                "📝 <b>Масъала 3 аз 3 — JavaScript</b>\n\n"
                "Дар JavaScript чӣ тавр функтсия эълон мекунанд?\n"
                "Функтсияи 'салом' нависед ки 'Салом!' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["function", "салом", "console.log"],
            "correct_answer_hint": "function салом() { console.log('Салом!') }"
        }
    ],
    "java": [
        {
            "question": (
                "📝 <b>Масъала 1 аз 3 — Java</b>\n\n"
                "Дар Java чӣ тавр матн чоп мекунанд?\n"
                "Бинависед ки 'Салом' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["system.out.println", "салом", "hello", "print"],
            "correct_answer_hint": 'System.out.println("Салом")'
        },
        {
            "question": (
                "📝 <b>Масъала 2 аз 3 — Java</b>\n\n"
                "Дар Java чӣ тавр рақами бутун эълон мекунанд?\n"
                "Тағирёбандаи 'синну сол' бо қимати 20 бисозед.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["int", "20", "="],
            "correct_answer_hint": "int синнусол = 20"
        },
        {
            "question": (
                "📝 <b>Масъала 3 аз 3 — Java</b>\n\n"
                "Дар Java синфи асосии барнома чӣ ном дорад?\n"
                "Барои иҷрои барнома кадом метод лозим аст?\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["main", "public", "static", "void", "class"],
            "correct_answer_hint": "public static void main(String[] args)"
        }
    ],
    "c": [
        {
            "question": (
                "📝 <b>Масъала 1 аз 3 — C</b>\n\n"
                "Дар C чӣ тавр матн чоп мекунанд?\n"
                "Бинависед ки 'Салом' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["printf", "салом", "hello"],
            "correct_answer_hint": 'printf("Салом")'
        },
        {
            "question": (
                "📝 <b>Масъала 2 аз 3 — C</b>\n\n"
                "Дар C кадом файли сарлавҳа барои истифодаи printf лозим аст?\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["stdio.h", "#include"],
            "correct_answer_hint": "#include <stdio.h>"
        },
        {
            "question": (
                "📝 <b>Масъала 3 аз 3 — C</b>\n\n"
                "Дар C функтсияи асосии барнома чӣ ном дорад?\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["main", "int"],
            "correct_answer_hint": "int main()"
        }
    ],
    "cpp": [
        {
            "question": (
                "📝 <b>Масъала 1 аз 3 — C++</b>\n\n"
                "Дар C++ чӣ тавр матн чоп мекунанд?\n"
                "Бинависед ки 'Салом' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["cout", "салом", "hello", "<<"],
            "correct_answer_hint": 'cout << "Салом"'
        },
        {
            "question": (
                "📝 <b>Масъала 2 аз 3 — C++</b>\n\n"
                "Дар C++ кадом китобхона барои cout лозим аст?\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["iostream", "#include"],
            "correct_answer_hint": "#include <iostream>"
        },
        {
            "question": (
                "📝 <b>Масъала 3 аз 3 — C++</b>\n\n"
                "Дар C++ цикли for чӣ тавр навишта мешавад?\n"
                "Циклеро нависед ки аз 1 то 5 шуморад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["for", "i", "1", "5", "++"],
            "correct_answer_hint": "for(int i=1; i<=5; i++)"
        }
    ],
    "csharp": [
        {
            "question": (
                "📝 <b>Масъала 1 аз 3 — C#</b>\n\n"
                "Дар C# чӣ тавр матн чоп мекунанд?\n"
                "Бинависед ки 'Салом' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["console.writeline", "салом", "hello", "console.write"],
            "correct_answer_hint": 'Console.WriteLine("Салом")'
        },
        {
            "question": (
                "📝 <b>Масъала 2 аз 3 — C#</b>\n\n"
                "Дар C# чӣ тавр сатри матн эълон мекунанд?\n"
                "Тағирёбандаи 'ном' бо қимати 'Алӣ' бисозед.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["string", "=", "алӣ", "ali"],
            "correct_answer_hint": 'string ном = "Алӣ"'
        },
        {
            "question": (
                "📝 <b>Масъала 3 аз 3 — C#</b>\n\n"
                "Дар C# чӣ тавр ном-фазои (namespace) барнома эълон мекунанд?\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["namespace"],
            "correct_answer_hint": "namespace МиллатБарнома"
        }
    ],
    "php": [
        {
            "question": (
                "📝 <b>Масъала 1 аз 3 — PHP</b>\n\n"
                "Дар PHP чӣ тавр матн чоп мекунанд?\n"
                "Бинависед ки 'Салом' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["echo", "print", "салом", "hello"],
            "correct_answer_hint": "echo 'Салом'"
        },
        {
            "question": (
                "📝 <b>Масъала 2 аз 3 — PHP</b>\n\n"
                "Дар PHP тағирёбандаҳо бо кадом аломат оғоз мешаванд?\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["$"],
            "correct_answer_hint": "$ — масалан: $ном = 'Алӣ'"
        },
        {
            "question": (
                "📝 <b>Масъала 3 аз 3 — PHP</b>\n\n"
                "Дар PHP файли код бо кадом тег оғоз мешавад?\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["<?php", "<?"],
            "correct_answer_hint": "<?php"
        }
    ],
    "go": [
        {
            "question": (
                "📝 <b>Масъала 1 аз 3 — Go</b>\n\n"
                "Дар Go чӣ тавр матн чоп мекунанд?\n"
                "Бинависед ки 'Салом' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["fmt.println", "fmt.print", "салом", "hello"],
            "correct_answer_hint": 'fmt.Println("Салом")'
        },
        {
            "question": (
                "📝 <b>Масъала 2 аз 3 — Go</b>\n\n"
                "Дар Go ҳама барнома аз кадом пакет оғоз мешавад?\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["package main", "main"],
            "correct_answer_hint": "package main"
        },
        {
            "question": (
                "📝 <b>Масъала 3 аз 3 — Go</b>\n\n"
                "Дар Go чӣ тавр тағирёбанда эълон мекунанд?\n"
                "Тағирёбандаи 'синну сол' бо қимати 25 бисозед.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["var", ":=", "25"],
            "correct_answer_hint": "синнусол := 25"
        }
    ],
    "rust": [
        {
            "question": (
                "📝 <b>Масъала 1 аз 3 — Rust</b>\n\n"
                "Дар Rust чӣ тавр матн чоп мекунанд?\n"
                "Бинависед ки 'Салом' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["println!", "println", "салом", "hello"],
            "correct_answer_hint": 'println!("Салом")'
        },
        {
            "question": (
                "📝 <b>Масъала 2 аз 3 — Rust</b>\n\n"
                "Дар Rust тағирёбандаи тағирнопазир (immutable) чӣ тавр эълон мешавад?\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["let"],
            "correct_answer_hint": "let ном = 'Алӣ'"
        },
        {
            "question": (
                "📝 <b>Масъала 3 аз 3 — Rust</b>\n\n"
                "Дар Rust тағирёбандаи тағирпазир (mutable) чӣ тавр эълон мешавад?\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["let mut", "mut"],
            "correct_answer_hint": "let mut ном = 'Алӣ'"
        }
    ],
    "dart": [
        {
            "question": (
                "📝 <b>Масъала 1 аз 3 — Dart</b>\n\n"
                "Дар Dart чӣ тавр матн чоп мекунанд?\n"
                "Бинависед ки 'Салом' чоп кунад.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["print", "салом", "hello"],
            "correct_answer_hint": "print('Салом')"
        },
        {
            "question": (
                "📝 <b>Масъала 2 аз 3 — Dart</b>\n\n"
                "Дар Dart чӣ тавр тағирёбандаи матнӣ эълон мекунанд?\n"
                "Тағирёбандаи 'ном' бо қимати 'Алӣ' бисозед.\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["string", "var", "=", "алӣ", "ali"],
            "correct_answer_hint": "String ном = 'Алӣ'"
        },
        {
            "question": (
                "📝 <b>Масъала 3 аз 3 — Dart</b>\n\n"
                "Дар Dart функтсияи асосии барнома чӣ ном дорад?\n\n"
                "<i>Ҷавоби худро дар зер нависед:</i>"
            ),
            "keywords": ["main", "void main"],
            "correct_answer_hint": "void main()"
        }
    ]
}

# ==================== ҲОЛАТҲОИ FSM ====================
class TaskState(StatesGroup):
    waiting_for_answer = State()  # Интизори ҷавоби корбар

# ==================== КЛАВИАТУРАҲО ====================

def get_start_keyboard():
    """Клавиатураи оғоз — танҳо тугмаи 'Оғоз'"""
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚀 Оғоз", callback_data="show_languages")]
    ])
    return kb

def get_languages_keyboard():
    """Клавиатура бо рӯйхати 10 забони барномасозӣ"""
    buttons = [
        [
            InlineKeyboardButton(text="🐍 Python", callback_data="lang_python"),
            InlineKeyboardButton(text="🌐 JavaScript", callback_data="lang_javascript")
        ],
        [
            InlineKeyboardButton(text="☕ Java", callback_data="lang_java"),
            InlineKeyboardButton(text="⚙️ C", callback_data="lang_c")
        ],
        [
            InlineKeyboardButton(text="🔧 C++", callback_data="lang_cpp"),
            InlineKeyboardButton(text="💎 C#", callback_data="lang_csharp")
        ],
        [
            InlineKeyboardButton(text="🐘 PHP", callback_data="lang_php"),
            InlineKeyboardButton(text="🦫 Go", callback_data="lang_go")
        ],
        [
            InlineKeyboardButton(text="🦀 Rust", callback_data="lang_rust"),
            InlineKeyboardButton(text="🎯 Dart", callback_data="lang_dart")
        ]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_language_actions_keyboard(lang_key: str):
    """Клавиатура барои саҳифаи забон — Бозгашт ва Масъалаҳо"""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="⬅️ Бозгашт", callback_data="show_languages"),
            InlineKeyboardButton(text="✏️ Ҳал кардани масъалаҳо", callback_data=f"tasks_{lang_key}")
        ]
    ])

def get_back_to_languages_keyboard():
    """Танҳо тугмаи Бозгашт — барои истифода дар давоми масъалаҳо"""
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ Бозгашт ба забонҳо", callback_data="show_languages")]
    ])

# ==================== САНҶИШИ ҶАВОБ ====================

def check_answer(user_answer: str, task: dict) -> bool:
    """
    Санҷиши ҷавоби корбар бо усули бехатар (keyword matching).
    Eval/exec истифода намешавад.
    """
    answer_lower = user_answer.lower().strip()
    keywords = task["keywords"]
    # Ҳадди аққал нисфи калимаҳои калидӣ бояд дар ҷавоб бошад
    matched = sum(1 for kw in keywords if kw.lower() in answer_lower)
    return matched >= max(1, len(keywords) // 2)

# ==================== ХАНДЛЕРҲО ====================

async def cmd_start(message: Message, state: FSMContext):
    """Хандлери фармони /start"""
    await state.clear()
    welcome_text = (
        "🎓 <b>Хуш омадед ба БотОмӯзиш!</b>\n\n"
        "👨‍💻 <b>Созанда:</b> Наврузи Муродали, хонандаи синфи 8\n\n"
        "📖 <b>Дар бораи бот:</b>\n"
        "Ин бот барои шумо омода шудааст, то забонҳои барномасозиро "
        "аз аввал ва бо осонӣ омӯзед. Ҳар забон маълумоти пурра, "
        "нукоти муҳим ва масъалаҳои амалӣ дорад.\n\n"
        "🌟 <b>Имкониятҳо:</b>\n"
        "• 10 забони маъмули барномасозӣ\n"
        "• Тавсифи пурра ба забони тоҷикӣ\n"
        "• Масъалаҳои амалӣ барои ҳар забон\n"
        "• Санҷиши фаврии ҷавобҳо\n\n"
        "💡 <b>Барои оғоз кардан тугмаро пахш кунед:</b>"
    )
    await message.answer(welcome_text, reply_markup=get_start_keyboard(), parse_mode="HTML")

async def show_languages(callback: CallbackQuery, state: FSMContext):
    """Нишон додани рӯйхати забонҳо"""
    await state.clear()
    text = (
        "📚 <b>Забони барномасозиро интихоб кунед:</b>\n\n"
        "Аз рӯйхати зерин забони дилхоҳро пахш кунед:"
    )
    await callback.message.edit_text(text, reply_markup=get_languages_keyboard(), parse_mode="HTML")
    await callback.answer()

async def show_language_info(callback: CallbackQuery, state: FSMContext):
    """Нишон додани маълумот дар бораи забони интихобшуда"""
    await state.clear()
    # Гирифтани калиди забон аз callback_data (lang_python -> python)
    lang_key = callback.data.replace("lang_", "")
    
    if lang_key not in LANGUAGES:
        await callback.answer("Забон ёфт нашуд!", show_alert=True)
        return
    
    lang_data = LANGUAGES[lang_key]
    await callback.message.edit_text(
        lang_data["info"],
        reply_markup=get_language_actions_keyboard(lang_key),
        parse_mode="HTML"
    )
    await callback.answer()

async def start_tasks(callback: CallbackQuery, state: FSMContext):
    """Оғози масъалаҳо барои забони интихобшуда"""
    lang_key = callback.data.replace("tasks_", "")
    
    if lang_key not in TASKS:
        await callback.answer("Масъалаҳо ёфт нашуданд!", show_alert=True)
        return
    
    # Захира кардани ҳолат дар FSM
    await state.update_data(
        lang_key=lang_key,
        task_index=0,
        correct_count=0
    )
    await state.set_state(TaskState.waiting_for_answer)
    
    # Фиристодани аввалин масъала
    task = TASKS[lang_key][0]
    await callback.message.edit_text(
        f"✏️ <b>Оғози масъалаҳо — {LANGUAGES[lang_key]['name']}</b>\n\n"
        f"{task['question']}",
        reply_markup=get_back_to_languages_keyboard(),
        parse_mode="HTML"
    )
    await callback.answer()

async def handle_task_answer(message: Message, state: FSMContext):
    """Қабул ва санҷиши ҷавоби корбар"""
    data = await state.get_data()
    lang_key = data.get("lang_key")
    task_index = data.get("task_index", 0)
    correct_count = data.get("correct_count", 0)
    
    if not lang_key or lang_key not in TASKS:
        await state.clear()
        return
    
    tasks = TASKS[lang_key]
    current_task = tasks[task_index]
    
    # Санҷиши ҷавоб
    is_correct = check_answer(message.text, current_task)
    
    if is_correct:
        correct_count += 1
        task_index += 1
        
        # Оё ҳама масъалаҳо ҳал шуданд?
        if task_index >= len(tasks):
            # Ҷашн — ҳама масъалаҳо дуруст!
            await state.clear()
            congrats_text = (
                "🎉 <b>Табрик! Шумо ҳама масъалаҳоро ҳал кардед!</b>\n\n"
                f"✅ Ҷавобҳои дуруст: {correct_count} аз {len(tasks)}\n\n"
                "🌟 Шумо хеле хуб кардед! Идома диҳед ва ҳар рӯз тамрин кунед. "
                "Барномасозӣ бо машқ ёд гирифта мешавад!\n\n"
                "💪 <b>Барои забони дигар омӯзед!</b>"
            )
            await message.answer(
                congrats_text,
                reply_markup=get_back_to_languages_keyboard(),
                parse_mode="HTML"
            )
        else:
            # Ба масъалаи навбатӣ гузаридан
            await state.update_data(task_index=task_index, correct_count=correct_count)
            next_task = tasks[task_index]
            await message.answer(
                f"✅ <b>Офарин! Ҷавоби дуруст!</b>\n\n"
                f"---\n\n{next_task['question']}",
                reply_markup=get_back_to_languages_keyboard(),
                parse_mode="HTML"
            )
    else:
        # Ҷавоби нодуруст — такрор кӯшиш кунед
        hint = current_task["correct_answer_hint"]
        await message.answer(
            f"❌ <b>Нодуруст.</b> Боз кӯшиш кунед!\n\n"
            f"💡 <i>Ишора: {hint}</i>\n\n"
            f"Ҷавоби дурустро нависед:",
            reply_markup=get_back_to_languages_keyboard(),
            parse_mode="HTML"
        )

# ==================== АСОСӢ ====================

async def main():
    bot = Bot(token=BOT_TOKEN)
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    # Бақайдгирии хандлерҳо
    dp.message.register(cmd_start, Command("start"))
    dp.message.register(handle_task_answer, TaskState.waiting_for_answer)

    dp.callback_query.register(show_languages, F.data == "show_languages")
    dp.callback_query.register(show_language_info, F.data.startswith("lang_"))
    dp.callback_query.register(start_tasks, F.data.startswith("tasks_"))

    print("✅ Бот оғоз ёфт...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
