import sqlite3
import os

# مسیر فایل ریشه‌ها و مسیر پایگاه داده
roots_file_path = 'roots1792.txt'
db_path = "/home/ali/Music/quran-mojam-original.db"
output_dir = 'out'

# اطمینان از وجود فولدر خروجی
if not os.path.exists(output_dir):
    os.makedirs(output_dir)


def get_quran_verse(db_path, soureh_no, ayeh_no):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        sql = """
        SELECT QuranText_SourehNO, QuranText_AyehNO, QuranText_Arabic, QuranText_Farsi, QuranText_English, QuranText_Pages
        FROM Quran_Ar_Fa_En
        WHERE QuranText_SourehNO = ? AND QuranText_AyehNO = ?
        """
        cursor.execute(sql, (soureh_no, ayeh_no))
        result = cursor.fetchone()
        return result
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return None
    finally:
        if conn:
            conn.close()


# خواندن فایل ریشه‌ها
with open(roots_file_path, 'r', encoding='utf-8') as f:
    roots = [line.strip() for line in f if line.strip()]

# پردازش هر ریشه
for index, root in enumerate(roots, start=1):
    # فایل خروجی هر ریشه
    file_name = f"{index}_{root}.txt"
    output_path = os.path.join(output_dir, file_name)
    with open(output_path, 'w', encoding='utf-8') as outfile:
        # نوشتن کامند و جایگزینی نام ریشه
        command_text = f"""
لطفاً تحلیل ریشه [{root}] از قرآن کریم را به صورت زیر ارائه دهید:

1. **معنی ریشه**:
   - ریشه [{root}] چیست و از چه مفرداتی گرفته شده است؟ لطفاً معنی آن را به صورت شیوا و روان بیان کنید.
   - سبک نوشتاری شیرین و بسیار بسیار دقیق باشد بدون ذکر منابع بسیار معتبر چیزی اضافه نکن
   - حداقل 4 مصرع از اشعار حافظ یا مولانا که به این معنی مرتبط است، ذکر کنید. 

2. **آیات کلیدی**:
   - یک یا چند آیه مرتبط با این ریشه را معرفی کنید و متن و تفسیر مختصر آن‌ها را بنویسید.
   - سبک نوشتاری شیرین و بسیار بسیار دقیق باشد بدون ذکر منابع بسیار معتبر چیزی اضافه نکن
   - اگر آیه‌ای وجود ندارد، این بخش را حذف کنید.

3. **آیات الاحکام**:
   - آیه‌ای که به احکام مرتبط باشد را ذکر کنید و توضیحات لازم را ارائه دهید.
   - سبک نوشتاری شیرین و بسیار بسیار دقیق باشد بدون ذکر منابع بسیار معتبر چیزی اضافه نکن
   - اگر آیه‌ای وجود ندارد، این بخش را حذف کنید.

4. **ارتباط با اصول و فروع دین**:
   - توضیح دهید که ریشه [{root}] چه ارتباطی با اصول دین (توحید، نبوت و...) و فروع دین (نماز، روزه و...) دارد.
   - حداقل 4 مصرع از اشعار حافظ یا مولانا که به این ارتباط اشاره دارد، ذکر کنید.
   - سبک نوشتاری شیرین و بسیار بسیار دقیق باشد بدون ذکر منابع بسیار معتبر چیزی اضافه نکن
   - اگر ارتباطی وجود ندارد، این بخش را حذف کنید.

5. **نکات نغز**:
   - نکات جالب و عمیق درباره ریشه را بیان کنید.
   - حداقل 4 مصرع از اشعار حافظ یا مولانا که به این نکات مرتبط است، ذکر کنید.
   - سبک نوشتاری شیرین و بسیار بسیار دقیق باشد بدون ذکر منابع بسیار معتبر چیزی اضافه نکن
   - اگر نکاتی وجود ندارد، این بخش را حذف کنید.

6. **مهمترین نکته**:
   - مهمترین نکته‌ای که از تحلیل این ریشه می‌توان استخراج کرد، چیست؟
   - حداقل 4 مصرع از اشعار حافظ یا مولانا که به این نکته مرتبط است، ذکر کنید.
   - سبک نوشتاری شیرین و بسیار بسیار دقیق باشد بدون ذکر منابع بسیار معتبر چیزی اضافه نکن
   - اگر نکته مهمی وجود ندارد، این بخش را حذف کنید.

7. **ریشه‌های مرتبط**:
   - اگر ریشه‌های مرتبط دیگری وجود دارد، آن‌ها را ذکر کنید.
   - اگر ریشه‌ای وجود ندارد، این بخش را حذف کنید.

8. **احادیث مرتبط**:
   - حداقل یک یا دو حدیث از منابع چهارگانه معتبر شیعه (کتب شیعه) که به این ریشه مرتبط است را ذکر کنید.
   - اگر حدیثی وجود ندارد، این بخش را حذف کنید.

9. **نتیجه‌گیری**:
   - نتیجه‌گیری کلی را درباره تحلیل این ریشه بیان کنید و تأثیر آن بر زندگی را توضیح دهید.
   - سبک نوشتاری شیرین و بسیار بسیار دقیق باشد بدون ذکر منابع بسیار معتبر چیزی اضافه نکن
   - حداقل 4 مصرع از اشعار حافظ یا مولانا که به این نتیجه‌گیری مرتبط است، ذکر کنید.
   - اگر شعری مرتبط با این بخش وجود ندارد، این بخش را حذف کنید.

تذکر ویژه:
1. خروجی این تحلیل باید مناسب libreoffice writer باشد یا در صورت عدم امکان به فرمت RTF (Rich Text Format) باشد و به گونه‌ای ویرایش شود که مناسب برای انتشار در کتاب باشد.
2. منابع تفسیری فقط باید تفسیر المیزان و تفسیر نور باشد.
"""
        outfile.write(command_text.strip() + "\n\n")

        # اتصال مجدد به دیتابیس برای هر ریشه
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # مرحله اول: پیدا کردن رکوردهای مربوط به ریشه در جدول اصلی
        query1 = f"""
            SELECT *
            FROM Ejmali_Risheh
            WHERE ejmali_searchrisheh = ?
        """
        cursor.execute(query1, (root,))
        ejmali_rows = cursor.fetchall()

        # اگر رکوردی پیدا نشد
        if not ejmali_rows:
            outfile.write("رکوردی برای این ریشه یافت نشد.\n")
            conn.close()
            continue

        # لیست عناوین
        head_list = []
        for row in ejmali_rows:
            head_list.append(row[3])  # فرض بر این است که ستون 3 همان متن است

        fixer = 0

        # جستجوی در جدول‌های تفصیلی
        for idx, row in enumerate(ejmali_rows, 1):
            ejmali_number = row[2]  # ستون شماره
            ejmali_letter = str(row[1]).zfill(2)  # عدد به صورت دو رقمی
            tafsili_table = f"Tafsili_{ejmali_letter}"

            try:
                query2 = f"""
                    SELECT *
                    FROM {tafsili_table}
                    WHERE tafsili_number = ?
                """
                cursor.execute(query2, (ejmali_number,))
                tafsili_rows = cursor.fetchall()

                # نمای کلی
                if fixer < len(head_list):
                    outfile.write(f"{head_list[fixer]}\n")
                fixer += 1

                if tafsili_rows:
                    for tafsili_row in tafsili_rows:
                        soura = tafsili_row[2]
                        aya = tafsili_row[3]
                        qRow = get_quran_verse(db_path, soura, aya)
                        if qRow:
                            outfile.write(f"{tafsili_row[1]} - {qRow[2]}\n")
                else:
                    outfile.write("هیچ رکورد مرتبطی در این جدول پیدا نشد.\n")
            except sqlite3.OperationalError as e:
                outfile.write(f"خطا در دسترسی به جدول {tafsili_table}: {e}\n")
            outfile.write("\n" + "-" * 40 + "\n")
        conn.close()
    print(f"ریشه {index} ذخیره شد: {output_path}")