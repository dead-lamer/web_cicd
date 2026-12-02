import flet as ft
import threading
import time
import os #changed

# ============================================================
# 1. ПЕРЕВОДЫ (RUS, ENG, FRA, DEU)
# ============================================================
LANG_DATA = {
    "ru": {
        "login": "Логин", "password": "Пароль", "enter": "Войти", "guest": "Войти как гость", "logout": "Выйти",
        "analyze": "Анализировать", "settings": "Настройки", "theme": "Темы", "lang": "Язык",
        "theme_dark": "Тёмные темы", "theme_light": "Светлые темы",
        "results": "Результаты:", "disclaimer": "⚠️ Это не медицинское заключение.",
        "normal": "НОРМА", "below": "НИЖЕ НОРМЫ", "above": "ВЫШЕ НОРМЫ",
        "rec": "🧠 Анализ образа жизни:", "sec1": "1. Показатели крови:", "sec2": "2. Опросник образа жизни:",
        "smoke": "Курение", "yes": "Да", "no": "Нет",
        "diet": "Питание", "diet_bal": "Сбалансированное", "diet_junk": "Много сладкого/жирного",
        "diet_meat": "Мало мяса",
        "water": "Вода", "water_yes": "Достаточно", "water_no": "Пью мало",
        "sport": "Спорт", "sport_reg": "Регулярный", "sport_sed": "Сидячий образ",
        "stress": "Стресс", "stress_mod": "Умеренный", "stress_high": "Высокий",

        "adv_smoke": "🚬 Вы указали, что курите. Курение вызывает кислородное голодание, и организм вынужден производить больше эритроцитов. Настоятельно не советую вам курить, так как это сильно сказывается на сосудах и сердце.",
        "adv_smoke_note": " У вас как раз повышен гемоглобин, что является прямым следствием курения.",
        "adv_diet_hb": "🥩 Вы мало едите мяса. Железо из растительной пищи усваивается плохо. Советую добавить в рацион говядину, печень или гречку.",
        "adv_diet_hb_note": " У вас понижен гемоглобин, что подтверждает нехватку железа.",
        "adv_diet_sugar": "🍰 Вы едите много сладкого и жирного. Это вызывает скачки глюкозы и перегружает печень.",
        "adv_diet_sugar_note": " У вас повышен сахар (или АЛТ), что напрямую связано с таким питанием.",
        "adv_water": "💧 Вы пьете мало воды. Это сгущает кровь и может искажать результаты анализов. Пейте хотя бы 1.5-2 литра в день.",
        "adv_stress": "😫 У вас высокий уровень стресса. Это мобилизует лейкоциты, но сильно истощает иммунную систему.",
        "adv_stress_note": " Ваши лейкоциты повышены, иммунитет работает на пределе.",
        "adv_sport": "💤 У вас сидячий образ жизни. Это замедляет метаболизм. Старайтесь больше ходить пешком и делать зарядку.",

        "norm_hema": "Гемоглобин", "norm_ery": "Эритроциты", "norm_throm": "Тромбоциты", "norm_leu": "Лейкоциты",
        "norm_neut": "Нейтрофилы", "norm_lymph": "Лимфоциты", "norm_mono": "Моноциты", "norm_eos": "Эозинофилы",
        "norm_bas": "Базофилы", "norm_soe": "СОЭ", "norm_hemato": "Гематокрит", "norm_mcv": "MCV", "norm_mch": "MCH",
        "norm_mchc": "MCHC", "norm_glu": "Глюкоза", "norm_alt": "АЛТ",
    },
    "en": {
        "login": "Login", "password": "Password", "enter": "Sign In", "guest": "Sign in as Guest", "logout": "Logout",
        "analyze": "Analyze", "settings": "Settings", "theme": "Themes", "lang": "Language",
        "theme_dark": "Dark Themes", "theme_light": "Light Themes",
        "results": "Results:", "disclaimer": "⚠️ Not a medical conclusion.",
        "normal": "NORMAL", "below": "BELOW NORM", "above": "ABOVE NORM",
        "rec": "🧠 Lifestyle Analysis:", "sec1": "1. Blood Indicators:", "sec2": "2. Lifestyle:",
        "smoke": "Smoking", "yes": "Yes", "no": "No",
        "diet": "Diet", "diet_bal": "Balanced", "diet_junk": "Lots of junk food", "diet_meat": "Low meat",
        "water": "Water", "water_yes": "Enough", "water_no": "Drink little",
        "sport": "Sport", "sport_reg": "Regular", "sport_sed": "Sedentary",
        "stress": "Stress", "stress_mod": "Moderate", "stress_high": "High",

        "adv_smoke": "🚬 You indicated that you smoke. Smoking causes oxygen starvation, forcing your body to produce more red blood cells. I strongly advise against smoking as it severely damages your blood vessels and heart.",
        "adv_smoke_note": " Your hemoglobin is elevated, which is a direct result of smoking.",
        "adv_diet_hb": "🥩 You eat little meat. Iron from plants is poorly absorbed. I advise adding beef, liver, or buckwheat to your diet.",
        "adv_diet_hb_note": " Your hemoglobin is low, confirming iron deficiency.",
        "adv_diet_sugar": "🍰 You eat a lot of sugar and fat. This causes glucose spikes and strains the liver.",
        "adv_diet_sugar_note": " Your glucose (or ALT) is elevated, which is directly related to this diet.",
        "adv_water": "💧 You drink little water. This thickens your blood and skews test results. Drink at least 1.5-2 liters a day.",
        "adv_stress": "😫 You have high stress levels. This mobilizes white blood cells but severely exhausts the immune system.",
        "adv_stress_note": " Your white blood cells are elevated; your immunity is on edge.",
        "adv_sport": "💤 You have a sedentary lifestyle. This slows down metabolism. Try to walk more and exercise.",

        "norm_hema": "Hemoglobin", "norm_ery": "Erythrocytes", "norm_throm": "Platelets", "norm_leu": "Leukocytes",
        "norm_neut": "Neutrophils", "norm_lymph": "Lymphocytes", "norm_mono": "Monocytes", "norm_eos": "Eosinophils",
        "norm_bas": "Basophils", "norm_soe": "ESR", "norm_hemato": "Hematocrit", "norm_mcv": "MCV", "norm_mch": "MCH",
        "norm_mchc": "MCHC", "norm_glu": "Glucose", "norm_alt": "ALT",
    },
    "fr": {
        "login": "Identifiant", "password": "Mot de passe", "enter": "Se connecter", "guest": "En tant qu'invité",
        "logout": "Déconnexion",
        "analyze": "Analyser", "settings": "Paramètres", "theme": "Thèmes", "lang": "Langue",
        "theme_dark": "Thèmes sombres", "theme_light": "Thèmes clairs",
        "results": "Résultats:", "disclaimer": "⚠️ Pas une conclusion médicale.",
        "normal": "NORMAL", "below": "SOUS LA NORME", "above": "AU-DESSUS",
        "rec": "🧠 Analyse du mode de vie:", "sec1": "1. Indicateurs:", "sec2": "2. Mode de vie:",
        "smoke": "Tabagisme", "yes": "Oui", "no": "Non",
        "diet": "Alimentation", "diet_bal": "Équilibrée", "diet_junk": "Beaucoup de sucre",
        "diet_meat": "Peu de viande",
        "water": "Eau", "water_yes": "Assez", "water_no": "Peu",
        "sport": "Sport", "sport_reg": "Régulier", "sport_sed": "Sédentaire",
        "stress": "Stress", "stress_mod": "Modéré", "stress_high": "Élevé",

        "adv_smoke": "🚬 Vous fumez. Le tabac provoque une privation d'oxygène, poussant le corps à produire plus de globules rouges. Je vous déconseille fortement de fumer, cela affecte gravement les vaisseaux.",
        "adv_smoke_note": " Votre hémoglobine est élevée, ce qui est une conséquence directe du tabagisme.",
        "adv_diet_hb": "🥩 Vous mangez peu de viande. Le fer végétal est mal absorbé. Ajoutez du bœuf, du foie ou du sarrasin.",
        "adv_diet_hb_note": " Votre hémoglobine est basse, confirmant une carence en fer.",
        "adv_diet_sugar": "🍰 Trop de sucre/gras fatigue le foie.",
        "adv_diet_sugar_note": " Votre glucose (ou ALAT) est élevé, ce qui est lié à cette alimentation.",
        "adv_water": "💧 Vous buvez peu d'eau. Le sang s'épaissit et fausse les analyses. Buvez 1,5 à 2 litres par jour.",
        "adv_stress": "😫 Stress élevé. Cela épuise le système immunitaire.",
        "adv_stress_note": " Vos globules blancs sont élevés, l'immunité est sur le qui-vive.",
        "adv_sport": "💤 Mode de vie sédentaire. Cela ralentit le métabolisme. Marchez plus et faites de l'exercice.",

        "norm_hema": "Hémoglobine", "norm_ery": "Érythrocytes", "norm_throm": "Plaquettes", "norm_leu": "Leucocytes",
        "norm_neut": "Neutrophiles", "norm_lymph": "Lymphocytes", "norm_mono": "Monocytes", "norm_eos": "Éosinophiles",
        "norm_bas": "Basophiles", "norm_soe": "VS", "norm_hemato": "Hématocrite", "norm_mcv": "VGM", "norm_mch": "TCMH",
        "norm_mchc": "CCMH", "norm_glu": "Glucose", "norm_alt": "ALAT",
    },
    "de": {
        "login": "Login", "password": "Passwort", "enter": "Anmelden", "guest": "Als Gast", "logout": "Abmelden",
        "analyze": "Analysieren", "settings": "Einstellungen", "theme": "Themen", "lang": "Sprache",
        "theme_dark": "Dunkle Themen", "theme_light": "Helle Themen",
        "results": "Ergebnisse:", "disclaimer": "⚠️ Keine medizinische Diagnose.",
        "normal": "NORMAL", "below": "UNTER DER NORM", "above": "ÜBER DER NORM",
        "rec": "🧠 Lebensstil-Analyse:", "sec1": "1. Blutwerte:", "sec2": "2. Lebensstil:",
        "smoke": "Rauchen", "yes": "Ja", "no": "Nein",
        "diet": "Ernährung", "diet_bal": "Ausgewogen", "diet_junk": "Viel Zucker/Fett", "diet_meat": "Wenig Fleisch",
        "water": "Wasser", "water_yes": "Genug", "water_no": "Wenig",
        "sport": "Sport", "sport_reg": "Regelmäßig", "sport_sed": "Sitzend",
        "stress": "Stress", "stress_mod": "Mäßig", "stress_high": "Hoch",

        "adv_smoke": "🚬 Sie rauchen. Rauchen verursacht Sauerstoffmangel, wodurch der Körper mehr rote Blutkörperchen produziert. Ich rate dringend davon ab, da es die Gefäße stark schädigt.",
        "adv_smoke_note": " Ihr Hämoglobin ist erhöht, was eine direkte Folge des Rauchens ist.",
        "adv_diet_hb": "🥩 Sie essen wenig Fleisch. Pflanzliches Eisen wird schlecht aufgenommen. Essen Sie mehr Rindfleisch oder Leber.",
        "adv_diet_hb_note": " Ihr Hämoglobin ist niedrig, was einen Eisenmangel bestätigt.",
        "adv_diet_sugar": "🍰 Zu viel Zucker/Fett belastet die Leber.",
        "adv_diet_sugar_note": " Ihr Blutzucker (oder ALT) ist erhöht, was direkt damit zusammenhängt.",
        "adv_water": "💧 Sie trinken zu wenig Wasser. Das Blut verdickt und verfälscht die Werte. Trinken Sie 1,5-2 Liter.",
        "adv_stress": "😫 Hoher Stress erschöpft das Immunsystem.",
        "adv_stress_note": " Ihre Leukozyten sind erhöht, das Immunsystem ist am Limit.",
        "adv_sport": "💤 Sitzender Lebensstil. Das verlangsamt den Stoffwechsel. Gehen Sie mehr spazieren.",

        "norm_hema": "Hämoglobin", "norm_ery": "Erythrozyten", "norm_throm": "Thrombozyten", "norm_leu": "Leukozyten",
        "norm_neut": "Neutrophile", "norm_lymph": "Lymphozyten", "norm_mono": "Monozyten", "norm_eos": "Eosinophile",
        "norm_bas": "Basophile", "norm_soe": "BSG", "norm_hemato": "Hämatokrit", "norm_mcv": "MCV", "norm_mch": "MCH",
        "norm_mchc": "MCHC", "norm_glu": "Glukose", "norm_alt": "ALT",
    }
}

# ============================================================
# 2. МЕДИЦИНСКИЕ НОРМЫ
# ============================================================
BLOOD_NORMS = {
    "hema": {"min": 130, "max": 160, "unit": "г/л"},
    "ery": {"min": 4.0, "max": 5.5, "unit": "10^12/л"},
    "throm": {"min": 180, "max": 320, "unit": "10^9/л"},
    "leu": {"min": 4.0, "max": 9.0, "unit": "10^9/л"},
    "neut": {"min": 2.0, "max": 7.0, "unit": "10^9/л"},
    "lymph": {"min": 1.0, "max": 4.0, "unit": "10^9/л"},
    "mono": {"min": 0.1, "max": 0.8, "unit": "10^9/л"},
    "eos": {"min": 0.0, "max": 0.5, "unit": "10^9/л"},
    "bas": {"min": 0.0, "max": 0.1, "unit": "10^9/л"},
    "soe": {"min": 2, "max": 15, "unit": "мм/ч"},
    "hemato": {"min": 40, "max": 50, "unit": "%"},
    "mcv": {"min": 80, "max": 100, "unit": "фл"},
    "mch": {"min": 27, "max": 33, "unit": "пг"},
    "mchc": {"min": 320, "max": 360, "unit": "г/л"},
    "glu": {"min": 3.9, "max": 5.5, "unit": "ммоль/л"},
    "alt": {"min": 7, "max": 40, "unit": "Ед/л"},
}

THEMES = {
    "dark_1": {"name": "Классика (Черная)", "mode": ft.ThemeMode.DARK, "bg": "#121212", "card": "#1E1E1E",
               "input": "#2C2C2C", "text": "#FFFFFF", "text_grey": "#8E8E93", "accent": "#FF6B00",
               "accent_text": "#000000"},
    "dark_2": {"name": "Неон (Фиолетовая)", "mode": ft.ThemeMode.DARK, "bg": "#1A1A2E", "card": "#232340",
               "input": "#2D2D52", "text": "#FFFFFF", "text_grey": "#A0A0B8", "accent": "#FF2A6D",
               "accent_text": "#FFFFFF"},
    "dark_3": {"name": "Океан (Синяя)", "mode": ft.ThemeMode.DARK, "bg": "#0F172A", "card": "#1E293B",
               "input": "#334155", "text": "#F8FAFC", "text_grey": "#94A3B8", "accent": "#F97316",
               "accent_text": "#FFFFFF"},
    "light_1": {"name": "Классика (Белая)", "mode": ft.ThemeMode.LIGHT, "bg": "#F4F6F8", "card": "#FFFFFF",
                "input": "#EAEAEA", "text": "#121212", "text_grey": "#666666", "accent": "#FF6B00",
                "accent_text": "#000000"},
    "light_2": {"name": "Лаванда", "mode": ft.ThemeMode.LIGHT, "bg": "#F3F0FF", "card": "#FFFFFF", "input": "#E9E3FF",
                "text": "#1E1B4B", "text_grey": "#6B7280", "accent": "#7C3AED", "accent_text": "#FFFFFF"},
    "light_3": {"name": "Неоморфизм", "mode": ft.ThemeMode.LIGHT, "bg": "#E0E5EC", "card": "#F0F4F8",
                "input": "#FFFFFF", "text": "#2D3748", "text_grey": "#718096", "accent": "#3B82F6",
                "accent_text": "#FFFFFF"}
}


# ============================================================
# 3. ЛОГИКА
# ============================================================
def analyze_blood(values: dict, t: dict) -> list:
    results = []
    for key, value in values.items():
        if key not in BLOOD_NORMS: continue
        norm = BLOOD_NORMS[key]

        if value < norm["min"]:
            status, is_normal = t["below"], False
        elif value > norm["max"]:
            status, is_normal = t["above"], False
        else:
            status, is_normal = t["normal"], True

        results.append({
            "key": key, "name": t[f"norm_{key}"], "value": value, "unit": norm["unit"],
            "low": norm["min"], "high": norm["max"], "status": status, "is_normal": is_normal
        })
    return results


def analyze_lifestyle(blood_results, life, t):
    insights = []

    def get_val(key):
        for res in blood_results:
            if res["key"] == key: return res["value"]
        return None

    hb, glu, wbc = get_val("hema"), get_val("glu"), get_val("leu")

    if life["smoking"] == t["yes"]:
        msg = t["adv_smoke"]
        if hb and hb > 160: msg += t["adv_smoke_note"]
        insights.append(msg)

    if life["diet"] == t["diet_meat"]:
        msg = t["adv_diet_hb"]
        if hb and hb < 130: msg += t["adv_diet_hb_note"]
        insights.append(msg)

    if life["diet"] == t["diet_junk"]:
        msg = t["adv_diet_sugar"]
        if glu and glu > 5.5: msg += t["adv_diet_sugar_note"]
        insights.append(msg)

    if life["water"] == t["water_no"]:
        insights.append(t["adv_water"])

    if life["stress"] == t["stress_high"]:
        msg = t["adv_stress"]
        if wbc and wbc > 9.0: msg += t["adv_stress_note"]
        insights.append(msg)

    if life["sport"] == t["sport_sed"]:
        insights.append(t["adv_sport"])

    return insights


# ============================================================
# 4. ИНТЕРФЕЙС
# ============================================================
def main(page: ft.Page):
    page.title = "MedAnalyzer +"
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    if not page.session.store.contains_key("logged_in"): page.session.store.set("logged_in", False)
    if not page.session.store.contains_key("theme_id"): page.session.store.set("theme_id", "dark_1")
    if not page.session.store.contains_key("lang"): page.session.store.set("lang", "ru")

    def get_colors():
        theme = THEMES[page.session.store.get("theme_id")]
        page.theme_mode = theme["mode"]
        page.bgcolor = theme["bg"]
        return theme

    def get_background(colors):
        return ft.Container(
            expand=True,
            gradient=ft.LinearGradient(
                begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT,
                colors=[colors["bg"], colors["card"]]
            )
        )

    # --- НАСТРОЙКИ (САМОПИСНЫЕ ВКЛАДКИ) ---
    def open_settings(e):
        colors = get_colors()
        t = LANG_DATA[page.session.store.get("lang")]

        def change_theme(theme_id):
            page.session.store.set("theme_id", theme_id)
            dialog.open = False  # ИСПРАВЛЕНО: закрываем окно
            page.update()
            if page.session.store.get("logged_in"):
                show_main_screen()
            else:
                show_login_screen()

        def change_lang(lang_code):
            page.session.store.set("lang", lang_code)
            dialog.open = False  # ИСПРАВЛЕНО: закрываем окно
            page.update()
            if page.session.store.get("logged_in"):
                show_main_screen()
            else:
                show_login_screen()

        # Вкладка: Темы
        def theme_btn(theme_id, data):
            is_active = page.session.store.get("theme_id") == theme_id
            return ft.Container(
                content=ft.Row([
                    ft.Row([
                        ft.Container(width=15, height=15, bgcolor=data["bg"], border_radius=8,
                                     border=ft.Border.all(1, colors["text_grey"])),
                        ft.Container(width=15, height=15, bgcolor=data["accent"], border_radius=8)
                    ], spacing=5),
                    ft.Text(data["name"], color=colors["text"],
                            weight=ft.FontWeight.BOLD if is_active else ft.FontWeight.NORMAL),
                    ft.Icon(ft.Icons.CHECK, color=colors["accent"], size=18) if is_active else ft.Container()
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                padding=10, bgcolor=colors["input"] if is_active else "transparent",
                border_radius=10, on_click=lambda _: change_theme(theme_id), ink=True
            )

        theme_col = ft.Column([
            ft.Text(t["theme_dark"], color=colors["text_grey"], size=12, weight=ft.FontWeight.BOLD),
            theme_btn("dark_1", THEMES["dark_1"]), theme_btn("dark_2", THEMES["dark_2"]),
            theme_btn("dark_3", THEMES["dark_3"]),
            ft.Divider(height=10, color=colors["text_grey"]),
            ft.Text(t["theme_light"], color=colors["text_grey"], size=12, weight=ft.FontWeight.BOLD),
            theme_btn("light_1", THEMES["light_1"]), theme_btn("light_2", THEMES["light_2"]),
            theme_btn("light_3", THEMES["light_3"]),
        ], tight=True, spacing=5, scroll=ft.ScrollMode.AUTO, height=280)

        # Вкладка: Языки
        def lang_btn(lang_code, name):
            is_active = page.session.store.get("lang") == lang_code
            return ft.Container(
                content=ft.Row([
                    ft.Text(name, color=colors["text"], size=16),
                    ft.Icon(ft.Icons.CHECK, color=colors["accent"], size=18) if is_active else ft.Container()
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                padding=15, bgcolor=colors["input"] if is_active else "transparent",
                border_radius=10, on_click=lambda _: change_lang(lang_code), ink=True
            )

        lang_col = ft.Column([
            lang_btn("ru", "🇷🇺 Русский"),
            lang_btn("en", "🇬🇧 English"),
            lang_btn("fr", "🇫🇷 Français"),
            lang_btn("de", "🇩🇪 Deutsch"),
        ], tight=True, spacing=5)

        # Область для переключения контента
        content_area = ft.Container(content=theme_col, height=280)

        # Кастомные вкладки (кнопки)
        tab_theme_text = ft.Text(t["theme"], color=colors["bg"], weight=ft.FontWeight.BOLD)
        tab_theme = ft.Container(content=tab_theme_text, padding=ft.Padding.symmetric(vertical=10, horizontal=15),
                                 bgcolor=colors["accent"], border_radius=8, on_click=lambda _: switch_view(0), ink=True)

        tab_lang_text = ft.Text(t["lang"], color=colors["text"], weight=ft.FontWeight.BOLD)
        tab_lang = ft.Container(content=tab_lang_text, padding=ft.Padding.symmetric(vertical=10, horizontal=15),
                                bgcolor="transparent", border_radius=8, on_click=lambda _: switch_view(1), ink=True)

        def switch_view(idx):
            if idx == 0:
                content_area.content = theme_col
                tab_theme.bgcolor = colors["accent"]
                tab_theme_text.color = colors["bg"]
                tab_lang.bgcolor = "transparent"
                tab_lang_text.color = colors["text"]
            else:
                content_area.content = lang_col
                tab_theme.bgcolor = "transparent"
                tab_theme_text.color = colors["text"]
                tab_lang.bgcolor = colors["accent"]
                tab_lang_text.color = colors["bg"]
            page.update()

        # Диалоговое окно
        dialog = ft.AlertDialog(
            title=ft.Text(t["settings"], color=colors["text"], weight=ft.FontWeight.BOLD),
            content=ft.Container(
                width=350,
                content=ft.Column([
                    ft.Row([tab_theme, tab_lang], spacing=10),
                    ft.Divider(height=10, color=colors["text_grey"]),
                    content_area
                ], tight=True)
            ),
            bgcolor=colors["card"],
        )

        # ПРАВИЛЬНЫЙ МЕТОД ОТКРЫТИЯ В FLET 1.x (через overlay)
        page.overlay.clear()  # Очищаем предыдущие окна, если есть
        page.overlay.append(dialog)
        dialog.open = True
        page.update()

    # --- ЭКРАН 0: ЗАСТАВКА ---
    def show_splash_screen():
        page.bgcolor = "#050505"
        page.controls.clear()
        page.vertical_alignment = ft.MainAxisAlignment.CENTER
        page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        logo_icon = ft.Icon(ft.Icons.BLOODTYPE, size=100, color="#FFFFFF")
        glow_box = ft.Container(
            content=logo_icon, width=180, height=180, border_radius=90, alignment=ft.Alignment.CENTER,
            border=ft.Border.all(4, "#FF6B00"),
            shadow=[ft.BoxShadow(blur_radius=20, color="#FFAA00", spread_radius=2),
                    ft.BoxShadow(blur_radius=50, color="#FF6B00", spread_radius=10)]
        )
        title = ft.Text("MedAnalyzer +", size=40, weight=ft.FontWeight.BOLD, color="#FF6B00")

        content = ft.Column([glow_box, ft.Container(height=30), title],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10)
        page.add(content)
        page.update()

        def wait_and_go():
            time.sleep(1.5)
            show_login_screen()

        threading.Thread(target=wait_and_go).start()

    # --- ЭКРАН 1: ВХОД ---
    def show_login_screen():
        colors = get_colors()
        t = LANG_DATA[page.session.store.get("lang")]
        page.bgcolor = colors["bg"]
        page.controls.clear()
        page.vertical_alignment = ft.MainAxisAlignment.CENTER

        username_field = ft.TextField(label=t["login"], width=350, bgcolor=colors["input"], border_color="transparent",
                                      focused_border_color=colors["accent"], color=colors["text"], border_radius=15,
                                      prefix_icon=ft.Icon(ft.Icons.PERSON_OUTLINE, color=colors["text_grey"]))
        password_field = ft.TextField(label=t["password"], password=True, width=350, bgcolor=colors["input"],
                                      border_color="transparent", focused_border_color=colors["accent"],
                                      color=colors["text"], border_radius=15,
                                      prefix_icon=ft.Icon(ft.Icons.LOCK_OUTLINE, color=colors["text_grey"]))
        error_text = ft.Text(value="", color=ft.Colors.RED_400, size=14)

        def login_clicked(e):
            if username_field.value == "student" and password_field.value == "12345":
                page.session.store.set("logged_in", True)
                show_main_screen()
            else:
                error_text.value = "Error!"
                page.update()

        def guest_login(e):
            page.session.store.set("logged_in", True)
            show_main_screen()

        login_card = ft.Container(
            content=ft.Column([
                ft.Icon(ft.Icons.BLOODTYPE, size=70, color=colors["accent"]),
                ft.Text("MedAnalyzer +", size=32, weight=ft.FontWeight.BOLD, color=colors["text"]),
                ft.Container(height=10),
                username_field, password_field, error_text,
                ft.Container(height=10),
                ft.Button(content=ft.Text(t["enter"], size=18, weight=ft.FontWeight.BOLD), on_click=login_clicked,
                          width=350, height=55, bgcolor=colors["accent"], color=colors["accent_text"],
                          style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=25))),
                ft.TextButton(content=ft.Text(t["guest"], size=16), on_click=guest_login, width=350),
                ft.Container(height=10),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=15),
            bgcolor=colors["card"], border_radius=30, width=480, padding=30
        )

        page.add(
            ft.Stack([
                get_background(colors),
                ft.Container(content=login_card, alignment=ft.Alignment.CENTER, expand=True)
            ], expand=True)
        )
        page.update()

    # --- ЭКРАН 2: АНАЛИЗ ---
    def show_main_screen():
        colors = get_colors()
        t = LANG_DATA[page.session.store.get("lang")]
        page.bgcolor = colors["bg"]
        page.controls.clear()
        page.vertical_alignment = ft.MainAxisAlignment.START

        input_fields = {}
        for key, norm in BLOOD_NORMS.items():
            input_fields[key] = ft.TextField(
                label=f'{t[f"norm_{key}"]} ({norm["unit"]})',
                col={"sm": 12, "md": 6},
                bgcolor=colors["input"], border_color="transparent",
                focused_border_color=colors["accent"], color=colors["text"],
                border_radius=15, keyboard_type=ft.KeyboardType.NUMBER
            )

        lifestyle_fields = {
            "smoking": ft.Dropdown(label=t["smoke"],
                                   options=[ft.dropdown.Option(t["no"]), ft.dropdown.Option(t["yes"])], value=t["no"],
                                   bgcolor=colors["input"], border_color="transparent", color=colors["text"],
                                   border_radius=15),
            "diet": ft.Dropdown(label=t["diet"],
                                options=[ft.dropdown.Option(t["diet_bal"]), ft.dropdown.Option(t["diet_junk"]),
                                         ft.dropdown.Option(t["diet_meat"])], value=t["diet_bal"],
                                bgcolor=colors["input"], border_color="transparent", color=colors["text"],
                                border_radius=15),
            "water": ft.Dropdown(label=t["water"],
                                 options=[ft.dropdown.Option(t["water_yes"]), ft.dropdown.Option(t["water_no"])],
                                 value=t["water_yes"], bgcolor=colors["input"], border_color="transparent",
                                 color=colors["text"], border_radius=15),
            "sport": ft.Dropdown(label=t["sport"],
                                 options=[ft.dropdown.Option(t["sport_reg"]), ft.dropdown.Option(t["sport_sed"])],
                                 value=t["sport_sed"], bgcolor=colors["input"], border_color="transparent",
                                 color=colors["text"], border_radius=15),
            "stress": ft.Dropdown(label=t["stress"],
                                  options=[ft.dropdown.Option(t["stress_mod"]), ft.dropdown.Option(t["stress_high"])],
                                  value=t["stress_mod"], bgcolor=colors["input"], border_color="transparent",
                                  color=colors["text"], border_radius=15),
        }

        result_area = ft.Column(spacing=15, width=850)

        def analyze_clicked(e):
            result_area.controls.clear()
            values = {}
            for key, field in input_fields.items():
                if field.value:
                    try:
                        values[key] = float(field.value)
                    except ValueError:
                        result_area.controls.append(ft.Text(f"Error in {key}", color=ft.Colors.RED_400));
                        page.update();
                        return

            if not values:
                result_area.controls.append(ft.Text(t["sec1"], color=colors["accent"]));
                page.update();
                return

            life_answers = {k: v.value for k, v in lifestyle_fields.items()}
            results = analyze_blood(values, t)
            insights = analyze_lifestyle(results, life_answers, t)

            for res in results:
                if res["is_normal"]:
                    border_color, icon, icon_color, status_color = colors[
                        "card"], ft.Icons.CHECK_CIRCLE_OUTLINE, ft.Colors.GREEN_400, ft.Colors.GREEN_400
                else:
                    border_color, icon, icon_color, status_color = colors["accent"], ft.Icons.WARNING_AMBER_ROUNDED, \
                    colors["accent"], colors["accent"]

                res_card_content = ft.Column([
                    ft.Row([
                        ft.Icon(icon, color=icon_color, size=35),
                        ft.Column([
                            ft.Text(f"{res['name']}: {res['value']} {res['unit']}", weight=ft.FontWeight.BOLD, size=18,
                                    color=colors["text"]),
                            ft.Text(f"{res['low']}–{res['high']}  |  {res['status']}", size=14, color=status_color)
                        ], expand=True),
                    ])
                ])

                result_area.controls.append(ft.Container(content=res_card_content, padding=20, bgcolor=colors["card"],
                                                         border=ft.Border.all(2, border_color) if not res[
                                                             "is_normal"] else None, border_radius=20, width=850))

            if insights:
                insight_controls = [ft.Text(t["rec"], size=20, weight=ft.FontWeight.BOLD, color=colors["text"])]
                for text in insights:
                    insight_controls.append(
                        ft.Container(content=ft.Text(text, color=colors["text"], size=15), padding=15,
                                     bgcolor=colors["input"], border_radius=10, width=850))
                result_area.controls.append(ft.Column(insight_controls, spacing=10))

            result_area.controls.append(
                ft.Container(content=ft.Text(t["disclaimer"], size=14, color=colors["text_grey"]),
                             margin=ft.Margin.only(top=20, bottom=20)))
            page.update()

        def logout_clicked(e):
            page.session.store.set("logged_in", False)
            show_login_screen()

        header = ft.Container(
            content=ft.Row([
                ft.Row([ft.Icon(ft.Icons.HEALTH_AND_SAFETY, color=colors["accent"], size=36),
                        ft.Text("MedAnalyzer +", size=26, weight=ft.FontWeight.BOLD, color=colors["text"]),
                        ft.IconButton(icon=ft.Icons.SETTINGS_OUTLINED, icon_color=colors["text_grey"], icon_size=28,
                                      on_click=open_settings)]),
                ft.Button(content=t["logout"], on_click=logout_clicked, bgcolor="transparent", color=colors["text"],
                          style=ft.ButtonStyle(side=ft.BorderSide(1, colors["text_grey"]),
                                               shape=ft.RoundedRectangleBorder(radius=20)))
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            padding=ft.Padding.only(left=20, right=20, top=15, bottom=15), bgcolor=colors["card"], border_radius=20,
            width=850, margin=ft.Margin.only(bottom=20, top=20)
        )

        input_container = ft.Container(
            content=ft.Column([
                ft.Text(t["sec1"], size=18, weight=ft.FontWeight.BOLD, color=colors["text"]),
                ft.ResponsiveRow([input_fields[k] for k in BLOOD_NORMS.keys()], spacing=15, run_spacing=15),
                ft.Divider(height=30, color=colors["text_grey"]),
                ft.Text(t["sec2"], size=18, weight=ft.FontWeight.BOLD, color=colors["text"]),
                ft.ResponsiveRow([
                    ft.Container(lifestyle_fields["smoking"], col={"sm": 6, "md": 4}),
                    ft.Container(lifestyle_fields["diet"], col={"sm": 6, "md": 4}),
                    ft.Container(lifestyle_fields["water"], col={"sm": 6, "md": 4}),
                    ft.Container(lifestyle_fields["sport"], col={"sm": 6, "md": 4}),
                    ft.Container(lifestyle_fields["stress"], col={"sm": 6, "md": 4}),
                ], spacing=15, run_spacing=15),
                ft.Container(height=15),
                ft.Button(content=ft.Text(t["analyze"], size=18, weight=ft.FontWeight.BOLD), on_click=analyze_clicked,
                          width=850, height=55, bgcolor=colors["accent"], color=colors["accent_text"],
                          style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=25)))
            ], spacing=5), padding=ft.Padding.all(25), bgcolor=colors["card"], border_radius=20, width=850,
        )

        main_ui = ft.Column([header, input_container, ft.Divider(height=40, color="transparent"), result_area],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER)

        page.add(
            ft.Stack([
                get_background(colors),
                ft.Container(content=main_ui, expand=True, padding=ft.Padding.only(top=20))
            ], expand=True)
        )
        page.update()

    if page.session.store.get("logged_in") is True:
        show_main_screen()
    else:
        show_splash_screen()


if __name__ == "__main__": # changed
    ft.run(
        main,
        view=None,
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "8000")),
    )
