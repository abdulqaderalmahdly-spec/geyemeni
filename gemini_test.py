import os
from google import genai
from google.genai.types import Part
from PIL import Image

# التأكد من وجود مفتاح API في متغيرات البيئة
if "GEMINI_API_KEY" not in os.environ:
    print("خطأ: متغير البيئة GEMINI_API_KEY غير موجود.")
    exit()

# تهيئة العميل
try:
    client = genai.Client()
except Exception as e:
    print(f"خطأ في تهيئة العميل: {e}")
    exit()

# 1. اختبار توليد النصوص الأساسي (gemini-2.5-flash)
def test_text_generation():
    print("\n--- 1. اختبار توليد النصوص الأساسي ---")
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents='اكتب قصيدة قصيرة من 4 أسطر عن جمال الصحراء في الليل.',
        )
        print("الاستجابة:")
        print(response.text)
    except Exception as e:
        print(f"خطأ في توليد النصوص: {e}")

# 2. اختبار توليد النصوص مع ضبط درجة الإبداع (temperature)
def test_temperature_setting():
    print("\n--- 2. اختبار ضبط درجة الإبداع (Temperature) ---")
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents='اكتب وصفًا تقنيًا موجزًا لوظيفة محرك الاحتراق الداخلي.',
            config=genai.types.GenerateContentConfig(
                temperature=0.1  # قيمة منخفضة لتقليل الإبداع وزيادة الدقة
            )
        )
        print("الاستجابة (بدرجة إبداع منخفضة):")
        print(response.text.strip())
    except Exception as e:
        print(f"خطأ في ضبط درجة الإبداع: {e}")

# 3. اختبار استخدام نموذج أكثر قوة (gemini-2.5-pro)
def test_pro_model():
    print("\n--- 3. اختبار نموذج Gemini 2.5 Pro للمهام المعقدة ---")
    try:
        response = client.models.generate_content(
            model='gemini-2.5-pro',
            contents='قارن بين مزايا وعيوب استخدام الحوسبة السحابية والحوسبة المحلية في سطرين لكل منهما.',
        )
        print("الاستجابة (باستخدام Pro):")
        print(response.text.strip())
    except Exception as e:
        print(f"خطأ في نموذج Pro: {e}")

# 4. اختبار المحادثة متعددة الأدوار (Chat) - هذا يتطلب جلسة محادثة
def test_chat_session():
    print("\n--- 4. اختبار جلسة المحادثة متعددة الأدوار (Chat) ---")
    try:
        chat = client.chats.create(model='gemini-2.5-flash')
        
        # الرسالة الأولى
        response1 = chat.send_message("ما هي عاصمة فرنسا؟")
        print(f"الرسالة 1: ما هي عاصمة فرنسا؟")
        print(f"الرد 1: {response1.text.strip()}")
        
        # الرسالة الثانية تستخدم السياق
        response2 = chat.send_message("وكم عدد سكانها تقريباً؟")
        print(f"الرسالة 2: وكم عدد سكانها تقريباً؟")
        print(f"الرد 2: {response2.text.strip()}")
        
    except Exception as e:
        print(f"خطأ في جلسة المحادثة: {e}")

# 5. اختبار مفهوم استدعاء الدالة (Function Calling) - مثال نظري
def test_function_calling_concept():
    print("\n--- 5. اختبار مفهوم استدعاء الدالة (Function Calling) ---")
    
    def get_current_weather(city: str) -> str:
        """
        الحصول على حالة الطقس الحالية في مدينة معينة.
        """
        if "القاهرة" in city:
            return "الطقس في القاهرة مشمس ودرجة الحرارة 25 مئوية."
        elif "الرياض" in city:
            return "الطقس في الرياض غائم جزئياً ودرجة الحرارة 30 مئوية."
        else:
            return f"لا تتوفر بيانات الطقس لمدينة {city}."

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents='ما هو الطقس في القاهرة اليوم؟',
            config=genai.types.GenerateContentConfig(
                tools=[get_current_weather]
            )
        )
        
        if response.function_calls:
            print("النموذج قرر استدعاء دالة. التفاصيل:")
            for call in response.function_calls:
                print(f"  اسم الدالة: {call.name}")
                print(f"  الوسائط: {dict(call.args)}")
            print("  (ملاحظة: هذا مثال نظري. في التنفيذ الفعلي، يجب استدعاء الدالة وإرسال النتيجة للنموذج للحصول على الرد النهائي.)")
        else:
            print("النموذج أجاب مباشرة دون استدعاء دالة:")
            print(response.text.strip())

    except Exception as e:
        print(f"خطأ في استدعاء الدالة: {e}")

# 6. اختبار الميزات متعددة الوسائط (Multimodal)
def test_multimodal():
    print("\n--- 6. اختبار الميزات متعددة الوسائط (Multimodal) ---")
    try:
        # تحميل الصورة
        img = Image.open("dummy_image.png")
        
        # إرسال الصورة مع نص السؤال
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[
                "صف هذه الصورة وما هو النص المكتوب عليها.",
                img
            ]
        )
        print("الاستجابة:")
        print(response.text.strip())
        
    except Exception as e:
        print(f"خطأ في الميزات متعددة الوسائط: {e}")

# تشغيل الاختبارات
test_text_generation()
test_temperature_setting()
test_pro_model()
test_chat_session()
test_function_calling_concept()
test_multimodal()
