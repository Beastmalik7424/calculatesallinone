(function () {
  "use strict"

  var MSG = {
    en: {
      zakatNoPrice: "Enter a positive silver or gold price in the selected currency and selected unit (gram, Sindh Government standard tola or troy ounce).",
      zakatSistaniConditions: "No Zakat amount has been calculated. Confirm the applicable conditions for each category: qualifying coins must be minted and commonly used as money, and business goods must meet all obligatory-precaution conditions. If uncertain, ask Sistani's office or your qualified scholar.",
      zakatSistaniBelow: "No eligible category meets its separate Sistani Nisab. Business-goods Nisab reference: {nisab}. Gold and silver coin Nisabs are checked separately only for minted coins commonly used as money. Do not combine gold and silver to reach a coin Nisab.",
      zakatSistaniDue: "Business goods are assessed under obligatory precaution. Gold and silver coins are separate categories and are not combined to reach Nisab. Ordinary banknotes, bank deposits, bullion bars, ordinary jewellery, Khums, crops and livestock are not included.",
      zakatInput: "Enter a valid three-letter ISO currency code supported by your browser. Check every amount. Values must be finite and zero or greater.",
      zakatBelow: "Net wealth is below the threshold, so this estimate does not show Zakat as payable.",
      zakatHawl: "The threshold is met, but the lunar Zakat year (hawl) is not confirmed as complete.",
      zakatBalance: "Remaining balance:",
      zakatAssets: "Assets:",
      zakatLiabilities: "Eligible liabilities:",
      zakatNet: "Net zakatable wealth:",
      zakatNisab: "Nisab:",
      zakatGross: "Zakat before prior payments:",
      zakatPaid: "Already paid:",
      zakatTradeBase: "Eligible business-goods base:",
      zakatGoldCoinBase: "Qualifying gold-coin base:",
      zakatSilverCoinBase: "Qualifying silver-coin base:",
      zakatResultNote: "This is an estimate, not a fatwa. Verify with a qualified scholar before paying.",
      zakatDue: "Zakat due at 2.5 percent.",
      zakatOverpaid: "The entered prior payment is higher than this calculated Zakat. Remaining balance is zero. Confirm any credit or excess payment with a qualified scholar.",
      zakatEngineError: "The calculator could not validate these entries. Check the currency code and selected metal price.",
      zakatRateNote: "Snapshot {date}: gold {gold} / g, silver {silver} / g in {currency}. Spot reference; your jeweller may quote differently.",
      zakatRateApplied: "Snapshot rate loaded for {currency}. Edit either price to use your own quote.",
      zakatRateMissing: "No snapshot rate is stored for {currency}. Enter your own metal price.",
      bmiInput: "Enter a weight from 2 to 500 kg and a height from 50 to 300 cm.",
      bmiInputImp: "Enter a weight from 4 to 1100 lb, a height of 1 to 9 ft, and inches from 0 to 11.9.",
      bmiWeightError: "Enter a weight from 20 to 300 kg using digits and an optional decimal point.",
      bmiWeightLbError: "Enter a weight from 44.1 to 661.3 lb using digits and an optional decimal point.",
      bmiCmError: "Enter a height from 50 to 260 cm using digits and an optional decimal point.",
      bmiFtError: "Enter a whole number of feet from 1 to 8.",
      bmiInError: "Enter inches from 0 to 11.99 using digits and an optional decimal point.",
      bmiStrictResult: "Your BMI is {bmi}. The category is based on the unrounded BMI value: {label} for adults (WHO).",
      bmiDisclaimer: "BMI is a general screening tool. It does not measure body fat directly and does not replace advice from a doctor.",
      shareResult: "Share result",
      shareSuccess: "Result shared successfully.",
      shareCopied: "Result and page link copied.",
      shareFailed: "Could not share or copy. Please select and copy the result.",
      bmiCalcError: "We could not calculate a valid BMI from those values. Check your entries and try again.",
      bmiResult: "Your BMI is {bmi}, which is in the {label} range for adults (WHO). BMI is a screening measure, not a diagnosis.",
      bmiUnder: "underweight",
      bmiNormal: "normal weight",
      bmiOver: "overweight",
      bmiObese: "obesity",
      profitEnter: "Enter a cost price and a selling price of zero or more.",
      profitWord: "Profit",
      lossWord: "Loss",
      profitNA: "Markup is N/A because cost price is zero.",
      profitPct: "percent of cost price",
      profitMargin: "Margin on selling price",
      ageEnter: "Enter your date of birth.",
      ageFuture: "Date of birth cannot be in the future.",
      ageCheck: "Please check the date of birth.",
      ageResult: "Age: {y} years, {m} months and {d} days. Total days lived: {t}.",
      discInput: "Enter a price of zero or more and a discount from 0 to 100 percent.",
      discResult: "You save {saved}. Final price: {final}. Tax is not included.",
      convEnter: "Enter a numeric value.",
      convAbsoluteZero: "Temperature cannot be below absolute zero (-273.15 °C).",
      convKelvin: "Kelvin cannot be below zero, which is absolute zero.",
      convRange: "Result exceeds the supported numeric range.",
      convNeg: "A {cat} cannot be negative.",
      convResult: "{v} {from} equals {out} {to}.",
      calcError: "Error",
      calcDiv: "Cannot divide by zero",
      calcSqrtNegative: "Square root of a negative number is not a real number.",
      calcNeedValue: "Enter a number or expression first.",
      calcScientificMode: "Scientific Mode",
      calcStandardMode: "Standard Mode",
      calcDomainError: "Math domain error",
      tasbihNone: "No target set.",
      tasbihReached: "{count} of {goal} complete. Target reached. Press Reset to start again.",
      tasbihLeft: "{left} to go for a target of {goal}.",
      themeDark: "Dark mode",
      themeLight: "Light mode",
      numeric: "en-US",
      units: {
        kg: "kilograms", g: "grams", lb: "pounds", oz: "ounces",
        m: "meters", cm: "centimeters", km: "kilometers", ft: "feet", in: "inches", mi: "miles",
        C: "Celsius", F: "Fahrenheit", K: "Kelvin"
      },
      cats: { weight: "weight", length: "length", temp: "temperature" }
    },
    ur: {
      zakatNoPrice: "منتخب نصاب کے لیے منتخب کرنسی اور اکائی (گرام یا حکومتِ سندھ کا سرکاری تولہ) میں سونے یا چاندی کی مثبت قیمت درج کریں۔",
      zakatSistaniConditions: "زکوٰۃ کی رقم نہیں نکالی گئی۔ ہر قسم کی متعلقہ شرائط کی تصدیق کریں۔ سکے ڈھلے ہوئے اور عام لین دین میں بطور رقم استعمال ہونے چاہئیں، جبکہ تجارتی مال کے لیے احتیاطِ واجب کی تمام شرائط پوری ہونا ضروری ہیں۔ شک کی صورت میں سیستانی کے دفتر یا اپنے مستند عالم سے رجوع کریں۔",
      zakatSistaniBelow: "سیستانی کے الگ الگ نصاب میں سے کوئی اہل قسم پوری نہیں ہوئی۔ تجارتی مال کے نصاب کی مالیت: {nisab}۔ سونے اور چاندی کے سکوں کا نصاب الگ الگ دیکھا جاتا ہے، اور صرف وہ ڈھلے سکے شامل ہیں جو عام لین دین میں بطور رقم استعمال ہوں۔ سونے اور چاندی کو ملا کر نصاب پورا نہیں کیا جاتا۔",
      zakatSistaniDue: "تجارتی مال احتیاطِ واجب کے تحت ہے۔ سونے اور چاندی کے سکے الگ الگ شمار ہوتے ہیں اور نصاب کے لیے آپس میں نہیں ملائے جاتے۔ عام بینک نوٹ، بینک ڈپازٹس، سونے کی اینٹیں، عام زیورات، خمس، فصل اور مویشی شامل نہیں۔",
      zakatInput: "اپنے براؤزر میں معاون تین حروف والا درست ISO کرنسی کوڈ درج کریں۔ تمام رقوم چیک کریں۔ ہر رقم صفر یا اس سے زیادہ اور محدود ہونی چاہیے۔",
      zakatBelow: "خالص مال نصاب سے کم ہے، اس لیے یہ اندازہ زکوٰۃ واجب الادا نہیں دکھاتا۔",
      zakatHawl: "نصاب پورا ہے، لیکن قمری زکوٰۃ سال (حول) مکمل ہونے کی تصدیق نہیں ہوئی۔",
      zakatBalance: "باقی واجب الادا رقم:",
      zakatAssets: "اثاثے:",
      zakatLiabilities: "قابلِ کٹوتی واجبات:",
      zakatNet: "خالص قابلِ زکوٰۃ مال:",
      zakatNisab: "نصاب:",
      zakatGross: "پہلے کی ادائیگی سے پہلے زکوٰۃ:",
      zakatPaid: "پہلے ادا شدہ رقم:",
      zakatTradeBase: "اہل تجارتی مال کی بنیاد:",
      zakatGoldCoinBase: "اہل سونے کے سکوں کی بنیاد:",
      zakatSilverCoinBase: "اہل چاندی کے سکوں کی بنیاد:",
      zakatResultNote: "یہ صرف اندازہ ہے، فتویٰ نہیں۔ ادائیگی سے پہلے مستند عالم سے تصدیق کریں۔",
      zakatDue: "2.5 فیصد پر زکوٰۃ واجب ہے۔",
      zakatOverpaid: "درج کردہ پہلے کی ادائیگی اس حساب کی زکوٰۃ سے زیادہ ہے۔ باقی رقم صفر ہے۔ زائد ادائیگی کے حکم کے لیے مستند عالم سے تصدیق کریں۔",
      zakatEngineError: "کیلکولیٹر درج کردہ معلومات کی تصدیق نہیں کر سکا۔ کرنسی کوڈ اور منتخب دھات کی قیمت چیک کریں۔",
      zakatRateNote: "اسنیپ شاٹ {date}: سونا {gold} فی گرام، چاندی {silver} فی گرام ({currency})۔ یہ اسپاٹ ریفرنس ہے؛ آپ کے سنار کا ریٹ مختلف ہو سکتا ہے۔",
      zakatRateApplied: "{currency} کے لیے اسنیپ شاٹ ریٹ لوڈ ہو گیا۔ اپنی قیمت استعمال کرنے کے لیے کوئی بھی قیمت تبدیل کریں۔",
      zakatRateMissing: "{currency} کے لیے کوئی اسنیپ شاٹ ریٹ محفوظ نہیں۔ اپنی دھاتی قیمت خود درج کریں۔",
      bmiInput: "وزن 2 سے 500 کلو گرام اور قد 50 سے 300 سینٹی میٹر کے درمیان لکھیں۔",
      bmiInputImp: "وزن 4 سے 1100 پاؤنڈ، قد 1 سے 9 فٹ، اور انچ 0 سے 11.9 کے درمیان لکھیں۔",
      bmiWeightError: "وزن 20 سے 300 کلوگرام کے درمیان درج کریں۔ عدد کے ساتھ زیادہ سے زیادہ ایک اعشاری نقطہ استعمال کریں۔",
      bmiWeightLbError: "وزن 44.1 سے 661.3 پاؤنڈ کے درمیان درج کریں۔ عدد کے ساتھ زیادہ سے زیادہ ایک اعشاری نقطہ استعمال کریں۔",
      bmiCmError: "قد 50 سے 260 سینٹی میٹر کے درمیان درج کریں۔ عدد کے ساتھ زیادہ سے زیادہ ایک اعشاری نقطہ استعمال کریں۔",
      bmiFtError: "فٹ کی مکمل عددی قدر 1 سے 8 کے درمیان درج کریں۔",
      bmiInError: "انچ 0 سے 11.99 کے درمیان درج کریں۔ عدد کے ساتھ زیادہ سے زیادہ ایک اعشاری نقطہ استعمال کریں۔",
      bmiStrictResult: "آپ کا BMI {bmi} ہے۔ زمرہ غیر گول کی گئی BMI قدر کے مطابق ہے: بالغوں میں {label} (WHO)۔ دکھائی گئی قدر ایک اعشاری جگہ تک گول ہے۔",
      bmiDisclaimer: "BMI ایک عمومی اسکریننگ پیمانہ ہے۔ یہ جسمانی چربی کو براہ راست نہیں ناپتا اور ڈاکٹر کے مشورے کا متبادل نہیں۔",
      shareResult: "نتیجہ شیئر کریں",
      shareSuccess: "نتیجہ کامیابی سے شیئر ہو گیا۔",
      shareCopied: "نتیجہ اور صفحے کا لنک کاپی ہو گیا۔",
      shareFailed: "شیئر یا کاپی نہیں ہو سکا۔ نتیجہ منتخب کر کے کاپی کریں۔",
      bmiCalcError: "ان قدروں سے درست BMI نہیں نکالا جا سکا۔ اندراجات چیک کر کے دوبارہ کوشش کریں۔",
      bmiResult: "آپ کا BMI {bmi} ہے، جو بالغوں کے لیے WHO کے مطابق {label} کی حد میں ہے۔ BMI ایک اسکریننگ پیمانہ ہے، تشخیص نہیں۔",
      bmiUnder: "کم وزن",
      bmiNormal: "معمول کا وزن",
      bmiOver: "زیادہ وزن",
      bmiObese: "موٹاپا",
      profitEnter: "قیمت خرید اور قیمت فروخت صفر یا اس سے زیادہ لکھیں۔",
      profitWord: "منافع",
      lossWord: "نقصان",
      profitNA: "قیمتِ خرید صفر ہے، اس لیے مارک اَپ کا فیصد دستیاب نہیں۔",
      profitPct: "فیصد قیمت خرید پر",
      profitMargin: "فروخت کی قیمت پر منافع کا مارجن",
      ageEnter: "اپنی تاریخ پیدائش لکھیں۔",
      ageFuture: "تاریخ پیدائش مستقبل کی نہیں ہو سکتی۔",
      ageCheck: "براہ کرم تاریخ پیدائش دوبارہ دیکھیں۔",
      ageResult: "عمر: {y} سال، {m} مہینے اور {d} دن۔ زندگی کے کل دن: {t}۔",
      discInput: "قیمت صفر یا اس سے زیادہ اور ڈسکاؤنٹ 0 سے 100 فیصد کے درمیان لکھیں۔",
      discResult: "آپ کی بچت {saved}۔ آخری قیمت: {final}۔ ٹیکس شامل نہیں ہے۔",
      convEnter: "عددی قدر لکھیں۔",
      convAbsoluteZero: "درجہ حرارت مطلق صفر (-273.15 °C) سے کم نہیں ہو سکتا۔",
      convKelvin: "کیلون صفر سے کم نہیں ہو سکتا، کیونکہ یہ مطلق صفر ہے۔",
      convRange: "نتیجہ معاون عددی حد سے تجاوز کرتا ہے۔",
      convNeg: "{cat} منفی نہیں ہو سکتی۔",
      convResult: "{v} {from} برابر ہے {out} {to} کے۔",
      calcError: "خرابی",
      calcDiv: "صفر سے تقسیم نہیں ہو سکتی",
      calcSqrtNegative: "منفی عدد کا مربع جذر حقیقی عدد نہیں ہوتا۔",
      calcNeedValue: "پہلے کوئی عدد یا حساب درج کریں۔",
      calcScientificMode: "سائنسی کیلکولیٹر",
      calcStandardMode: "معیاری کیلکولیٹر",
      calcDomainError: "ریاضی کی حد سے باہر قدر",
      tasbihNone: "کوئی ہدف مقرر نہیں۔",
      tasbihReached: "{count} میں سے {goal} مکمل۔ ہدف پورا ہو گیا۔ دوبارہ شروع کرنے کے لیے ری سیٹ دبائیں۔",
      tasbihLeft: "ہدف {goal} کے لیے {left} باقی۔",
      themeDark: "ڈارک موڈ",
      themeLight: "لائٹ موڈ",
      numeric: "ur-PK",
      units: {
        kg: "کلو گرام", g: "گرام", lb: "پاؤنڈ", oz: "اونس",
        m: "میٹر", cm: "سینٹی میٹر", km: "کلو میٹر", ft: "فٹ", in: "انچ", mi: "میل",
        C: "سینٹی گریڈ", F: "فارن ہائیٹ", K: "کیلون"
      },
      cats: { weight: "وزن", length: "لمبائی", temp: "درجہ حرارت" }
    },
    ar: {
      zakatNoPrice: "صافي المال الخاضع للزكاة هو {net}. أدخل سعر غرام الفضة للتحقق من النصاب. لن يظهر مبلغ الزكاة حتى يتم التحقق من النصاب.",
      zakatInput: "أدخل صفرًا أو قيمة موجبة لكل مبلغ ولسعر الفضة.",
      zakatBelow: "صافي المال أقل من النصاب، لذلك لا تُعرض الزكاة كمستحقة.",
      zakatHawl: "تحقّق النصاب، لكن لم يُؤكَّد اكتمال الحول.",
      zakatBalance: "الرصيد المتبقي:",
      zakatAssets: "الأصول:",
      zakatLiabilities: "الالتزامات القابلة للخصم:",
      zakatNet: "صافي المال الخاضع للزكاة:",
      zakatNisab: "النصاب:",
      zakatGross: "الزكاة قبل الدفعات السابقة:",
      zakatPaid: "المدفوع سابقًا:",
      zakatTradeBase: "أساس السلع التجارية المؤهلة:",
      zakatGoldCoinBase: "أساس العملات الذهبية المؤهلة:",
      zakatSilverCoinBase: "أساس العملات الفضية المؤهلة:",
      zakatResultNote: "هذا تقدير وليس فتوى. تحقّق مع عالم مؤهل قبل الدفع.",
      zakatDue: "الزكاة المستحقة بنسبة 2.5٪.",
      bmiInput: "أدخل وزنًا من 2 إلى 500 كغ وطولًا من 50 إلى 300 سم.",
      bmiInputImp: "أدخل وزنًا من 4 إلى 1100 رطل، وطولًا من 1 إلى 9 أقدام، وبوصات من 0 إلى أقل من 12.",
      bmiResult: "مؤشر كتلة جسمك هو {bmi}، ويقع ضمن فئة {label} للبالغين وفق منظمة الصحة العالمية. المؤشر أداة فحص وليس تشخيصًا.",
      bmiUnder: "نقص الوزن",
      bmiNormal: "وزن طبيعي",
      bmiOver: "زيادة الوزن",
      bmiObese: "السمنة",
      profitEnter: "أدخل سعر تكلفة وسعر بيع يساوي كل منهما صفرًا أو أكثر.",
      profitWord: "ربح",
      lossWord: "خسارة",
      profitNA: "نسبة الزيادة على التكلفة غير متاحة لأن التكلفة صفر.",
      profitPct: "من سعر التكلفة بالمئة",
      profitMargin: "هامش الربح من سعر البيع",
      ageEnter: "أدخل تاريخ ميلادك.",
      ageFuture: "لا يمكن أن يكون تاريخ الميلاد في المستقبل.",
      ageCheck: "يرجى التحقق من تاريخ الميلاد.",
      ageResult: "العمر: {y} سنة و{m} شهر و{d} يوم. إجمالي أيام الحياة: {t}.",
      discInput: "أدخل سعرًا يساوي صفرًا أو أكثر وخصمًا من 0 إلى 100 بالمئة.",
      discResult: "وفّرت {saved}. السعر النهائي: {final}. لا تشمل الضريبة.",
      convEnter: "أدخل قيمة رقمية.",
      convAbsoluteZero: "لا يمكن أن تكون درجة الحرارة أقل من الصفر المطلق (-273.15 °م).",
      convKelvin: "لا يمكن أن تكون درجة الحرارة بالكلفن أقل من الصفر، فهو الصفر المطلق.",
      convRange: "تتجاوز النتيجة النطاق العددي المدعوم.",
      convNeg: "لا يمكن أن تكون قيمة {cat} سالبة.",
      convResult: "‏{v} {from} تساوي {out} {to}.",
      calcError: "خطأ",
      calcDiv: "لا يمكن القسمة على صفر",
      calcSqrtNegative: "الجذر التربيعي لعدد سالب ليس عددًا حقيقيًا.",
      calcNeedValue: "أدخل عددًا أو تعبيرًا أولًا.",
      tasbihNone: "لم يتم تحديد هدف.",
      tasbihReached: "اكتمل {count} من {goal}. تم بلوغ الهدف. اضغط إعادة الضبط للبدء من جديد.",
      tasbihLeft: "تبقّى {left} للوصول إلى الهدف {goal}.",
      themeDark: "الوضع الداكن",
      themeLight: "الوضع الفاتح",
      numeric: "ar",
      units: { kg: "كيلوغرام", g: "غرام", lb: "رطل", oz: "أونصة", m: "متر", cm: "سنتيمتر", km: "كيلومتر", ft: "قدم", in: "بوصة", mi: "ميل", C: "مئوية", F: "فهرنهايت", K: "كلفن" },
      cats: { weight: "الوزن", length: "الطول", temp: "درجة الحرارة" }
    },
    hi: {
      zakatNoPrice: "शुद्ध ज़कात योग्य संपत्ति {net} है। निसाब जाँचने के लिए चाँदी का प्रति ग्राम मूल्य दर्ज करें। निसाब की पुष्टि होने तक ज़कात की राशि नहीं दिखाई जाएगी।",
      zakatInput: "हर राशि और चाँदी के मूल्य के लिए शून्य या सकारात्मक संख्या दर्ज करें।",
      zakatBelow: "शुद्ध संपत्ति निसाब से कम है, इसलिए ज़कात देय नहीं दिखाई गई।",
      zakatHawl: "निसाब पूरा है, लेकिन पूरा चंद्र वर्ष (हौल) सत्यापित नहीं है।",
      zakatBalance: "शेष देय राशि:",
      zakatAssets: "परिसंपत्तियाँ:",
      zakatLiabilities: "कटौती योग्य देनदारियाँ:",
      zakatNet: "शुद्ध ज़कात योग्य संपत्ति:",
      zakatNisab: "निसाब:",
      zakatGross: "पिछले भुगतान से पहले ज़कात:",
      zakatPaid: "पहले चुकाई गई राशि:",
      zakatTradeBase: "व्यापारिक माल का आधार:",
      zakatGoldCoinBase: "स्वर्ण सिक्कों का आधार:",
      zakatSilverCoinBase: "चाँदी के सिक्कों का आधार:",
      zakatResultNote: "यह केवल अनुमान है, फ़तवा नहीं। भुगतान से पहले किसी योग्य विद्वान से पुष्टि करें।",
      zakatDue: "2.5 प्रतिशत की देय ज़कात।",
      bmiInput: "2 से 500 किलोग्राम वजन और 50 से 300 सेंटीमीटर ऊँचाई दर्ज करें।",
      bmiInputImp: "4 से 1100 पाउंड वजन, 1 से 9 फीट ऊँचाई और 0 से 11.9 इंच दर्ज करें।",
      bmiResult: "आपका BMI {bmi} है, जो WHO के अनुसार वयस्कों की {label} श्रेणी में आता है। BMI जाँच का माप है, निदान नहीं।",
      bmiUnder: "कम वजन",
      bmiNormal: "सामान्य वजन",
      bmiOver: "अधिक वजन",
      bmiObese: "मोटापा",
      profitEnter: "लागत मूल्य और बिक्री मूल्य शून्य या उससे अधिक दर्ज करें।",
      profitWord: "लाभ",
      lossWord: "हानि",
      profitNA: "लागत शून्य है, इसलिए मार्कअप प्रतिशत उपलब्ध नहीं है।",
      profitPct: "लागत मूल्य का प्रतिशत",
      profitMargin: "बिक्री मूल्य पर लाभ मार्जिन",
      ageEnter: "अपनी जन्मतिथि दर्ज करें।",
      ageFuture: "जन्मतिथि भविष्य की नहीं हो सकती।",
      ageCheck: "कृपया जन्मतिथि जाँचें।",
      ageResult: "आयु: {y} वर्ष, {m} महीने और {d} दिन। जीवन के कुल दिन: {t}।",
      discInput: "शून्य या उससे अधिक मूल्य और 0 से 100 प्रतिशत तक की छूट दर्ज करें।",
      discResult: "आपकी बचत {saved} है। अंतिम मूल्य: {final}। कर शामिल नहीं है।",
      convEnter: "संख्यात्मक मान दर्ज करें।",
      convAbsoluteZero: "तापमान परम शून्य (-273.15 °C) से कम नहीं हो सकता।",
      convKelvin: "केल्विन का मान शून्य से कम नहीं हो सकता, क्योंकि यही परम शून्य है।",
      convRange: "परिणाम समर्थित संख्यात्मक सीमा से अधिक है।",
      convNeg: "{cat} ऋणात्मक नहीं हो सकता।",
      convResult: "{v} {from} = {out} {to}।",
      calcError: "त्रुटि",
      calcDiv: "शून्य से भाग नहीं दे सकते",
      calcSqrtNegative: "ऋणात्मक संख्या का वर्गमूल वास्तविक संख्या नहीं है।",
      calcNeedValue: "पहले कोई संख्या या गणितीय अभिव्यक्ति दर्ज करें।",
      tasbihNone: "कोई लक्ष्य निर्धारित नहीं है।",
      tasbihReached: "{count} में से {goal} पूरे। लक्ष्य पूरा हुआ। फिर से शुरू करने के लिए रीसेट दबाएँ।",
      tasbihLeft: "लक्ष्य {goal} तक {left} बाकी हैं।",
      themeDark: "डार्क मोड",
      themeLight: "लाइट मोड",
      numeric: "hi-IN",
      units: { kg: "किलोग्राम", g: "ग्राम", lb: "पाउंड", oz: "औंस", m: "मीटर", cm: "सेंटीमीटर", km: "किलोमीटर", ft: "फुट", in: "इंच", mi: "मील", C: "सेल्सियस", F: "फ़ारेनहाइट", K: "केल्विन" },
      cats: { weight: "वज़न", length: "लंबाई", temp: "तापमान" }
    },
    es: {
      zakatNoPrice: "El patrimonio neto sujeto a zakat es {net}. Introduce el precio de la plata por gramo para comprobar el nisab. No se mostrará el importe de zakat hasta verificar el nisab.",
      zakatInput: "Introduce cero o un valor positivo para cada importe y para el precio de la plata.",
      zakatBelow: "El patrimonio neto está por debajo del nisab, así que no se muestra zakat como pagadero.",
      zakatHawl: "Se alcanza el nisab, pero no se ha confirmado un año lunar completo (hawl).",
      zakatBalance: "Saldo pendiente:",
      zakatAssets: "Activos:",
      zakatLiabilities: "Pasivos deducibles:",
      zakatNet: "Patrimonio neto sujeto a zakat:",
      zakatNisab: "Nisab:",
      zakatGross: "Zakat antes de pagos previos:",
      zakatPaid: "Ya pagado:",
      zakatTradeBase: "Base de bienes comerciales elegibles:",
      zakatGoldCoinBase: "Base de monedas de oro elegibles:",
      zakatSilverCoinBase: "Base de monedas de plata elegibles:",
      zakatResultNote: "Es una estimación, no una fatwa. Confirma con una persona experta cualificada antes de pagar.",
      zakatDue: "Zakat pagadero al 2,5 %.",
      bmiInput: "Introduce un peso de 2 a 500 kg y una altura de 50 a 300 cm.",
      bmiInputImp: "Introduce un peso de 4 a 1100 lb, una altura de 1 a 9 pies y pulgadas de 0 a menos de 12.",
      bmiResult: "Tu IMC es {bmi}, dentro del rango de {label} para adultos según la OMS. El IMC es una medida de cribado, no un diagnóstico.",
      bmiUnder: "bajo peso",
      bmiNormal: "peso normal",
      bmiOver: "sobrepeso",
      bmiObese: "obesidad",
      profitEnter: "Introduce un precio de coste y un precio de venta iguales o superiores a cero.",
      profitWord: "Beneficio",
      lossWord: "Pérdida",
      profitNA: "El porcentaje de recargo (markup) no está disponible porque el coste es cero.",
      profitPct: "del precio de coste",
      profitMargin: "Margen sobre el precio de venta",
      ageEnter: "Introduce tu fecha de nacimiento.",
      ageFuture: "La fecha de nacimiento no puede estar en el futuro.",
      ageCheck: "Comprueba la fecha de nacimiento.",
      ageResult: "Edad: {y} años, {m} meses y {d} días. Días totales vividos: {t}.",
      discInput: "Introduce un precio igual o superior a cero y un descuento del 0 al 100 %.",
      discResult: "Ahorras {saved}. Precio final: {final}. No incluye impuestos.",
      convEnter: "Introduce un valor numérico.",
      convAbsoluteZero: "La temperatura no puede ser inferior al cero absoluto (-273,15 °C).",
      convKelvin: "Los kelvin no pueden ser inferiores a cero, que es el cero absoluto.",
      convRange: "El resultado supera el rango numérico admitido.",
      convNeg: "El valor de {cat} no puede ser negativo.",
      convResult: "{v} {from} equivale a {out} {to}.",
      calcError: "Error",
      calcDiv: "No se puede dividir entre cero",
      calcSqrtNegative: "La raíz cuadrada de un número negativo no es un número real.",
      calcNeedValue: "Introduce primero un número o una expresión.",
      tasbihNone: "No se ha establecido ningún objetivo.",
      tasbihReached: "{count} de {goal} completados. Objetivo alcanzado. Pulsa Reiniciar para empezar de nuevo.",
      tasbihLeft: "Quedan {left} para alcanzar el objetivo de {goal}.",
      themeDark: "Modo oscuro",
      themeLight: "Modo claro",
      numeric: "es-ES",
      units: { kg: "kilogramos", g: "gramos", lb: "libras", oz: "onzas", m: "metros", cm: "centímetros", km: "kilómetros", ft: "pies", in: "pulgadas", mi: "millas", C: "Celsius", F: "Fahrenheit", K: "kelvin" },
      cats: { weight: "peso", length: "longitud", temp: "temperatura" }
    },
    fr: {
      zakatNoPrice: "Le patrimoine net soumis à la zakat est de {net}. Saisissez le prix de l’argent par gramme pour vérifier le nisab. Aucun montant de zakat ne sera affiché avant cette vérification.",
      zakatInput: "Saisissez zéro ou une valeur positive pour chaque montant et pour le prix de l’argent.",
      zakatBelow: "Le patrimoine net est inférieur au nisab ; aucun montant de zakat n’est affiché comme dû.",
      zakatHawl: "Le nisab est atteint, mais l’année lunaire (hawl) n’est pas confirmée comme complète.",
      zakatBalance: "Solde restant :",
      zakatAssets: "Actifs :",
      zakatLiabilities: "Passifs déductibles :",
      zakatNet: "Patrimoine net soumis à la zakat :",
      zakatNisab: "Nisab :",
      zakatGross: "Zakat avant paiements antérieurs :",
      zakatPaid: "Déjà payé :",
      zakatTradeBase: "Base des biens commerciaux éligibles :",
      zakatGoldCoinBase: "Base des pièces d’or éligibles :",
      zakatSilverCoinBase: "Base des pièces d’argent éligibles :",
      zakatResultNote: "Il s’agit d’une estimation, pas d’une fatwa. Vérifiez auprès d’une personne qualifiée avant de payer.",
      zakatDue: "Zakat due au taux de 2,5 %.",
      bmiInput: "Saisissez un poids de 2 à 500 kg et une taille de 50 à 300 cm.",
      bmiInputImp: "Saisissez un poids de 4 à 1100 lb, une taille de 1 à 9 pieds et des pouces de 0 à moins de 12.",
      bmiResult: "Votre IMC est de {bmi}, dans la catégorie {label} pour les adultes selon l’OMS. L’IMC est un outil de dépistage, pas un diagnostic.",
      bmiUnder: "insuffisance pondérale",
      bmiNormal: "poids normal",
      bmiOver: "surpoids",
      bmiObese: "obésité",
      profitEnter: "Saisissez un prix de revient et un prix de vente supérieurs ou égaux à zéro.",
      profitWord: "Bénéfice",
      lossWord: "Perte",
      profitNA: "Le pourcentage de majoration (markup) n’est pas disponible car le coût est nul.",
      profitPct: "du prix de revient",
      profitMargin: "Marge sur le prix de vente",
      ageEnter: "Saisissez votre date de naissance.",
      ageFuture: "La date de naissance ne peut pas être dans le futur.",
      ageCheck: "Veuillez vérifier la date de naissance.",
      ageResult: "Âge : {y} ans, {m} mois et {d} jours. Nombre total de jours vécus : {t}.",
      discInput: "Saisissez un prix supérieur ou égal à zéro et une remise comprise entre 0 et 100 %.",
      discResult: "Vous économisez {saved}. Prix final : {final}. Hors taxes.",
      convEnter: "Saisissez une valeur numérique.",
      convAbsoluteZero: "La température ne peut pas être inférieure au zéro absolu (-273,15 °C).",
      convKelvin: "La température en kelvins ne peut pas être inférieure à zéro, qui correspond au zéro absolu.",
      convRange: "Le résultat dépasse la plage numérique prise en charge.",
      convNeg: "La valeur de {cat} ne peut pas être négative.",
      convResult: "{v} {from} équivaut à {out} {to}.",
      calcError: "Erreur",
      calcDiv: "Division par zéro impossible",
      calcSqrtNegative: "La racine carrée d’un nombre négatif n’est pas un nombre réel.",
      calcNeedValue: "Saisissez d’abord un nombre ou une expression.",
      tasbihNone: "Aucun objectif défini.",
      tasbihReached: "{count} sur {goal} terminés. Objectif atteint. Appuyez sur Réinitialiser pour recommencer.",
      tasbihLeft: "Encore {left} pour atteindre l’objectif de {goal}.",
      themeDark: "Mode sombre",
      themeLight: "Mode clair",
      numeric: "fr-FR",
      units: { kg: "kilogrammes", g: "grammes", lb: "livres", oz: "onces", m: "mètres", cm: "centimètres", km: "kilomètres", ft: "pieds", in: "pouces", mi: "miles", C: "Celsius", F: "Fahrenheit", K: "kelvins" },
      cats: { weight: "poids", length: "longueur", temp: "température" }
    }
  }

  var UNITS = {
    weight: { keys: ["kg", "g", "lb", "oz"], base: { kg: 1, g: 0.001, lb: 0.45359237, oz: 0.028349523125 } },
    length: { keys: ["m", "cm", "km", "ft", "in", "mi"], base: { m: 1, cm: 0.01, km: 1000, ft: 0.3048, in: 0.0254, mi: 1609.344 } },
    temp: { keys: ["C", "F", "K"], base: {} }
  }

  function lang () {
    var code = (document.documentElement.lang || "en").toLowerCase().split("-")[0]
    return Object.prototype.hasOwnProperty.call(MSG, code) ? code : "en"
  }

  function t (key, vars) {
    var table = MSG[lang()]
    var text = table[key] !== undefined ? table[key] : MSG.en[key]
    if (vars) {
      Object.keys(vars).forEach(function (name) {
        text = text.split("{" + name + "}").join(String(vars[name]))
      })
    }
    return text
  }

  function $ (id) {
    return document.getElementById(id)
  }

  function num (id) {
    var el = $(id)
    if (!el || el.value === "") return null
    var v = Number(el.value)
    return isFinite(v) ? v : null
  }

  function say (id, text) {
    var el = $(id)
    if (el) {
      el.textContent = text
      if (String(text || "").trim()) el.hidden = false
    }
  }

  function fmt (n) {
    return n.toLocaleString(MSG[lang()].numeric, { maximumFractionDigits: 2 })
  }

  function legacyCopyShareText (text) {
    return new Promise(function (resolve, reject) {
      if (!document.body || !document.execCommand) {
        reject(new Error("Clipboard is unavailable"))
        return
      }
      var field = document.createElement("textarea")
      field.value = text
      field.setAttribute("readonly", "")
      field.style.position = "fixed"
      field.style.opacity = "0"
      document.body.appendChild(field)
      field.select()
      var copied = false
      try { copied = document.execCommand("copy") } catch (error) {}
      document.body.removeChild(field)
      if (copied) resolve()
      else reject(new Error("Clipboard copy failed"))
    })
  }

  function copyShareText (text) {
    var clipboard = window.navigator && window.navigator.clipboard
    if (clipboard && typeof clipboard.writeText === "function") {
      return clipboard.writeText(text).catch(function () {
        return legacyCopyShareText(text)
      })
    }
    return legacyCopyShareText(text)
  }

  function initResultSharing () {
    // EMI already has its own Share Link and Copy Summary controls.
    if (document.getElementById("share")) return
    var outputs = document.querySelectorAll ? document.querySelectorAll('[id$="-result"]') : []
    // The homepage calculator is a compact widget; only the full standard-calculator page gets sharing.
    var standardDisplay = document.querySelector ? document.querySelector('#tool-calculator #calc-display') : null
    if (standardDisplay) outputs = Array.prototype.slice.call(outputs).concat([standardDisplay])
    Array.prototype.forEach.call(outputs, function (result) {
      if (!result || !result.id || !result.parentNode ||
          result.getAttribute("data-result-sharing-ready") === "true") return
      result.setAttribute("data-result-sharing-ready", "true")
      var button = document.createElement("button")
      button.type = "button"
      button.className = "mt-3 inline-flex min-h-[44px] items-center rounded-lg border border-stone-500 px-4 py-2 text-sm font-semibold text-stone-900 dark:border-stone-400 dark:text-stone-100 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-sky-800"
      button.textContent = t("shareResult")
      var hasShareableResult = function () {
        var value = String(result.textContent || "").trim()
        return !!value && !(result.id === "calc-display" && value === "0")
      }
      button.hidden = !hasShareableResult()
      button.setAttribute("data-share-result-for", result.id)
      var status = document.createElement("span")
      status.className = "ml-3 text-sm text-stone-700 dark:text-stone-300"
      status.setAttribute("role", "status")
      status.setAttribute("aria-live", "polite")
      if (result.id === "calc-display") {
        // Keep the standard calculator keypad in its original position.
        result.parentNode.appendChild(button)
        result.parentNode.appendChild(status)
      } else {
        result.parentNode.insertBefore(button, result.nextSibling)
        result.parentNode.insertBefore(status, button.nextSibling)
      }

      button.addEventListener("click", async function () {
        var resultText = String(result.innerText || result.textContent || "").trim()
        if (!resultText) {
          button.hidden = true
          return
        }
        var url = window.location && window.location.href ? window.location.href : ""
        var payload = {
          title: document.title || "CalculatesAll",
          text: resultText + (url ? "\n" + url : ""),
          url: url
        }
        button.disabled = true
        status.textContent = ""
        try {
          if (window.navigator && typeof window.navigator.share === "function") {
            try {
              await window.navigator.share(payload)
              status.textContent = t("shareSuccess")
              return
            } catch (error) {
              if (error && error.name === "AbortError") return
            }
          }
          await copyShareText(payload.text)
          status.textContent = t("shareCopied")
        } catch (error) {
          status.textContent = t("shareFailed")
        } finally {
          button.disabled = false
        }
      })

      if (typeof MutationObserver === "function") {
        var observer = new MutationObserver(function () {
          button.hidden = !hasShareableResult()
          if (button.hidden) status.textContent = ""
        })
        observer.observe(result, { childList: true, subtree: true, characterData: true })
      }
    })
  }


  /* Zakat: each school uses its own supported calculation path. */
  function initZakat () {
    var form = $("zakat-form")
    if (!form) return
    var assetFields = [
      ["cash", "z-cash"], ["bank", "z-bank"], ["wallet", "z-wallet"], ["savings", "z-savings"],
      ["gold", "z-gold"], ["silver", "z-silver"], ["jewellery", "z-jewellery"],
      ["businessCash", "z-businesscash"], ["stock", "z-stock"],
      ["receivables", "z-recv"], ["property", "z-property"]
    ]
    var schoolField = $("z-school-of-thought")
    var nisabField = $("z-nisab-method")
    var unitField = $("z-metal-price-unit")
    var sunniFields = $("z-sunni-fields")
    var hanafiSetupNote = $("zakat-hanafi-setup-note")
    var sunniAssetFields = $("z-sunni-asset-fields")
    var jafariFields = $("z-jafari-fields")
    var jafariNisabPrimary = $("z-jafari-nisab-primary")
    var coinMoneyField = $("z-jafari-coins-used-as-money")
    var coinInputs = $("z-jafari-coin-inputs")
    function money(value, currency) {
      return new Intl.NumberFormat(lang() === "ur" ? "ur-PK" : "en-US", {
        style: "currency", currency: currency, maximumFractionDigits: 2
      }).format(value)
    }
    function updateCoinUI() {
      if (coinInputs) coinInputs.hidden = !(coinMoneyField && coinMoneyField.checked)
    }
    if (coinMoneyField) coinMoneyField.addEventListener("change", updateCoinUI)
    updateCoinUI()
    function updateMethodUI(resetNisab) {
      var school = schoolField ? schoolField.value : "sunni-hanafi"
      var isJafari = school === "jafari-sistani"
      if (sunniFields) sunniFields.hidden = isJafari
      if (sunniAssetFields) sunniAssetFields.hidden = isJafari
      if (jafariFields) jafariFields.hidden = !isJafari
      if (jafariNisabPrimary) jafariNisabPrimary.hidden = !isJafari
      if (resetNisab && nisabField && !isJafari) {
        nisabField.value = "silver"
      }
    }
    var submitButton = $("zakat-submit")
    var quickPanel = $("z-quick-panel")
    var quickCash = $("z-quick-cash")
    var quickSilver = $("z-quick-silver")
    var quickHawl = $("z-quick-hawl")
    var quickRateStatus = $("z-quick-rate-status")
    var currencyField = $("z-currency")
    var silverField = $("z-silverprice")
    var goldField = $("z-goldprice")
    var hawlField = $("z-hawl")
    var rateNote = $("zakat-rate-note")
    var rateStatus = $("zakat-rate-status")
    var rateApply = $("zakat-rate-apply")
    var rateChips = typeof form.querySelectorAll === "function"
      ? Array.prototype.slice.call(form.querySelectorAll("[data-zakat-rate]"))
      : []
    var modeButtons = typeof form.querySelectorAll === "function"
      ? Array.prototype.slice.call(form.querySelectorAll("[data-zakat-mode]"))
      : []
    var estimateMode = "detailed"
    var rateSnapshot = null
    function unitGrams() {
      var engine = window.ZakatCalculator || {}
      var unit = unitField ? unitField.value : "gram"
      if (unit === "tola") return engine.sindhStandardTolaGrams || 11.6638
      if (unit === "ounce") return engine.troyOunceGrams || 31.1034768
      return 1
    }
    function rateNumber(value) {
      return new Intl.NumberFormat(lang() === "ur" ? "ur-PK" : "en-US", { maximumFractionDigits: 2 }).format(value)
    }
    function rateValue(value) {
      return String(Math.round(value * 100) / 100)
    }
    function activeCurrency() {
      return ((currencyField && currencyField.value) || "PKR").trim().toUpperCase()
    }
    function rateText(code) {
      var entry = rateSnapshot && rateSnapshot.rates && rateSnapshot.rates[code]
      if (!entry) return ""
      return t("zakatRateNote", {
        date: rateSnapshot.updated || "",
        currency: code,
        gold: rateNumber(entry.gold),
        silver: rateNumber(entry.silver)
      })
    }
    function refreshRateText() {
      var code = activeCurrency()
      var text = rateText(code)
      if (rateNote) rateNote.textContent = text
      if (quickRateStatus) quickRateStatus.textContent = text
      rateChips.forEach(function (chip) {
        chip.setAttribute("aria-pressed", chip.getAttribute("data-zakat-rate") === code ? "true" : "false")
      })
    }
    function applySnapshotRate(code) {
      var entry = rateSnapshot && rateSnapshot.rates && rateSnapshot.rates[code]
      if (!entry) {
        if (rateStatus) rateStatus.textContent = t("zakatRateMissing", { currency: code })
        return false
      }
      if (currencyField) currencyField.value = code
      var grams = unitGrams()
      if (silverField) silverField.value = rateValue(entry.silver * grams)
      if (goldField) goldField.value = rateValue(entry.gold * grams)
      if (quickSilver) quickSilver.value = rateValue(entry.silver)
      refreshRateText()
      if (rateStatus) rateStatus.textContent = t("zakatRateApplied", { currency: code })
      return true
    }
    function applyMode() {
      var isJafari = !!(schoolField && schoolField.value === "jafari-sistani")
      var quick = estimateMode === "quick" && !isJafari
      if (quickPanel) quickPanel.hidden = !quick
      var advanced = typeof form.querySelector === "function" ? form.querySelector("details") : null
      if (advanced) advanced.hidden = quick
      if (quick) {
        if (sunniFields) sunniFields.hidden = true
        if (nisabField) nisabField.value = "silver"
        if (unitField) unitField.value = "gram"
        if (quickHawl && hawlField) quickHawl.checked = hawlField.checked
        if (quickSilver && !quickSilver.value) {
          var entry = rateSnapshot && rateSnapshot.rates && rateSnapshot.rates[activeCurrency()]
          if (entry) quickSilver.value = rateValue(entry.silver)
        }
      }
      modeButtons.forEach(function (button) {
        var name = button.getAttribute("data-zakat-mode")
        var pressed = quick ? name === "quick" : name === "detailed"
        button.setAttribute("aria-pressed", pressed ? "true" : "false")
      })
    }
    function linkFields(first, second, eventName) {
      if (!first || !second) return
      first.addEventListener(eventName, function () {
        if (second.value !== first.value) second.value = first.value
      })
      second.addEventListener(eventName, function () {
        if (first.value !== second.value) first.value = second.value
      })
    }
    linkFields(quickCash, $("z-cash"), "input")
    linkFields(quickSilver, silverField, "input")
    if (quickHawl && hawlField) {
      quickHawl.addEventListener("change", function () { hawlField.checked = quickHawl.checked })
      hawlField.addEventListener("change", function () { quickHawl.checked = hawlField.checked })
    }
    modeButtons.forEach(function (button) {
      button.addEventListener("click", function () {
        estimateMode = button.getAttribute("data-zakat-mode") === "quick" ? "quick" : "detailed"
        applyMode()
        refreshRateText()
      })
    })
    rateChips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        applySnapshotRate(chip.getAttribute("data-zakat-rate"))
      })
    })
    if (rateApply) rateApply.addEventListener("click", function () { applySnapshotRate(activeCurrency()) })
    if (currencyField) {
      currencyField.addEventListener("change", refreshRateText)
      currencyField.addEventListener("input", refreshRateText)
    }
    if (typeof window.fetch === "function") {
      window.fetch("/assets/zakat-rates.json", { credentials: "same-origin" })
        .then(function (response) { return response.ok ? response.json() : null })
        .then(function (data) {
          if (!data || !data.rates) return
          rateSnapshot = data
          refreshRateText()
          if (estimateMode === "quick" && quickSilver && !quickSilver.value) applyMode()
        })
        .catch(function () {})
    }
    function zakatResultRow(labelKey, value) {
      var row = document.createElement("div")
      row.className = "zakat-result-row"
      var key = document.createElement("dt")
      key.className = "zakat-result-key"
      key.textContent = t(labelKey)
      var amount = document.createElement("dd")
      amount.className = "zakat-result-value"
      amount.textContent = value
      row.appendChild(key)
      row.appendChild(amount)
      return row
    }
    function zakatResultCard(state, parts) {
      var card = document.createElement("div")
      card.className = "zakat-result-card"
      card.setAttribute("data-zakat-state", state)
      var kicker = document.createElement("p")
      kicker.className = "zakat-result-kicker"
      kicker.textContent = parts.kicker
      card.appendChild(kicker)
      if (parts.amount) {
        var label = document.createElement("p")
        label.className = "zakat-result-label"
        label.textContent = t("zakatBalance")
        var value = document.createElement("p")
        value.className = "zakat-result-amount"
        value.setAttribute("data-zakat-amount", "")
        value.textContent = parts.amount
        card.appendChild(label)
        card.appendChild(value)
      }
      if (parts.rows && parts.rows.length) {
        var rows = document.createElement("dl")
        rows.className = "zakat-result-rows"
        parts.rows.forEach(function (row) {
          rows.appendChild(zakatResultRow(row[0], row[1]))
        })
        card.appendChild(rows)
      }
      if (parts.note) {
        var note = document.createElement("p")
        note.className = "zakat-result-note"
        note.textContent = parts.note
        card.appendChild(note)
      }
      return card
    }
    function zakatRows(formatted, includePayments) {
      var rows = [
        ["zakatAssets", formatted.assets],
        ["zakatLiabilities", formatted.liabilities],
        ["zakatNet", formatted.net],
        ["zakatNisab", formatted.nisab]
      ]
      if (includePayments) {
        rows.push(["zakatGross", formatted.gross], ["zakatPaid", formatted.paid])
      }
      return rows
    }
    function sayZakatError(key) {
      say("zakat-result", t(key))
      var panel = $("zakat-result")
      if (panel) panel.setAttribute("data-zakat-state", "error")
    }
    function showCalculatedResult(card) {
      var resultPanel = $("zakat-result")
      if (!resultPanel) return
      while (resultPanel.firstChild) resultPanel.removeChild(resultPanel.firstChild)
      resultPanel.removeAttribute("data-zakat-state")
      resultPanel.appendChild(card)
      resultPanel.hidden = false
      function scrollResultIntoView() {
        if (!resultPanel.isConnected || !resultPanel.textContent.trim()) return
        var prefersReducedMotion = !!(window.matchMedia &&
          window.matchMedia("(prefers-reduced-motion: reduce)").matches)
        var stickyHeader = document.querySelector("header")
        if (stickyHeader && typeof window.getComputedStyle === "function") {
          var headerPosition = window.getComputedStyle(stickyHeader).position
          if (headerPosition === "sticky" || headerPosition === "fixed") {
            resultPanel.style.scrollMarginTop =
              Math.ceil(stickyHeader.getBoundingClientRect().height + 16) + "px"
          }
        }
        resultPanel.scrollIntoView({
          behavior: prefersReducedMotion ? "auto" : "smooth",
          block: "start"
        })
      }
      if (typeof window.requestAnimationFrame === "function") {
        window.requestAnimationFrame(function () {
          window.requestAnimationFrame(scrollResultIntoView)
        })
      } else {
        scrollResultIntoView()
      }
    }
    function renderStep() {
      var isJafari = schoolField && schoolField.value === "jafari-sistani"
      if (hanafiSetupNote) hanafiSetupNote.hidden = isJafari
      if (sunniFields) sunniFields.hidden = isJafari
      if (sunniAssetFields) sunniAssetFields.hidden = isJafari
      if (jafariFields) jafariFields.hidden = !isJafari
      if (jafariNisabPrimary) jafariNisabPrimary.hidden = !isJafari
      if (submitButton) {
        submitButton.hidden = false
        submitButton.textContent = lang() === "ur" ? "زکوٰۃ کا حساب کریں" : "Calculate Zakat"
      }
      if (typeof form.querySelectorAll !== "function") return
      form.querySelectorAll(".zakat-section").forEach(function (panel) {
        var inSunni = !!panel.closest("#z-sunni-fields, #z-sunni-asset-fields")
        var inJafari = !!panel.closest("#z-jafari-fields")
        panel.hidden = isJafari ? inSunni : inJafari
      })
    }
    if (schoolField) schoolField.addEventListener("change", function () {
      updateMethodUI(true)
      renderStep()
      applyMode()
    })
    updateMethodUI(false)
    renderStep()
    applyMode()
    form.addEventListener("submit", function (e) {
      e.preventDefault()
      if (!window.ZakatCalculator || typeof window.ZakatCalculator.calculate !== "function") {
        sayZakatError("zakatEngineError")
        return
      }
      var school = schoolField ? schoolField.value : "sunni-hanafi"
      var currency = ($("z-currency") && $("z-currency").value || "PKR").trim().toUpperCase()
      var input = {
        currency: currency,
        schoolOfThought: school,
        metalPriceUnit: unitField ? unitField.value : "gram",
        silverPricePerGram: num("z-silverprice"),
        goldPricePerGram: num("z-goldprice")
      }
      if (school === "jafari-sistani") {
        input.jafariNisabMethod = $("z-jafari-nisab-method") ? $("z-jafari-nisab-method").value : "gold"
        input.tradeGoodsValue = num("z-jafari-trade-value")
        input.ownerAdultAndSane = !!($("z-jafari-owner") && $("z-jafari-owner").checked)
        input.tradeGoodsAcquiredByExchange = !!($("z-jafari-acquired") && $("z-jafari-acquired").checked)
        input.tradeGoodsHawlComplete = !!($("z-jafari-hawl") && $("z-jafari-hawl").checked)
        input.tradeGoodsProfitIntentContinuous = !!($("z-jafari-intent") && $("z-jafari-intent").checked)
        input.tradeGoodsAccessContinuous = !!($("z-jafari-access") && $("z-jafari-access").checked)
        input.tradeGoodsMarketValueAtLeastCost = !!($("z-jafari-market") && $("z-jafari-market").checked)
        input.jafariCoinsUsedAsMoney = !!(coinMoneyField && coinMoneyField.checked)
        input.jafariCoinsAccessContinuous = !!($("z-jafari-coins-access") && $("z-jafari-coins-access").checked)
        input.jafariGoldCoinsWeight = num("z-jafari-gold-coins-weight")
        input.jafariSilverCoinsWeight = num("z-jafari-silver-coins-weight")
        input.jafariGoldCoinsHawlComplete = !!($("z-jafari-gold-coins-hawl") && $("z-jafari-gold-coins-hawl").checked)
        input.jafariSilverCoinsHawlComplete = !!($("z-jafari-silver-coins-hawl") && $("z-jafari-silver-coins-hawl").checked)
      } else {
        var assets = {}
        assetFields.forEach(function (entry) { assets[entry[0]] = num(entry[1]) })
        input.nisabMethod = nisabField ? nisabField.value : "silver"
        input.assets = assets
        input.liabilities = num("z-debts")
        input.zakatPaid = num("z-paid")
        input.hawlComplete = !!($("z-hawl") && $("z-hawl").checked)
      }
      try {
        var result = window.ZakatCalculator.calculate(input)
        var formatted = {
          assets: money(result.totalAssets, result.currency),
          liabilities: money(result.totalLiabilities, result.currency),
          net: money(result.netAssets, result.currency),
          nisab: school === "jafari-sistani" && result.tradeGoodsStatus === "not_applicable"
            ? (lang() === "ur" ? "لاگو نہیں" : "Not applicable")
            : money(result.nisabThreshold, result.currency),
          gross: money(result.zakatBeforePaid, result.currency),
          paid: money(result.zakatPaid, result.currency),
          amount: money(result.balanceDue, result.currency),
          tradeGoodsBase: money(result.tradeGoodsZakatBase || 0, result.currency),
          goldCoinsBase: money(result.goldCoinsZakatBase || 0, result.currency),
          silverCoinsBase: money(result.silverCoinsZakatBase || 0, result.currency)
        }
        if (school === "jafari-sistani") {
          if (result.status === "conditions_incomplete") {
            showCalculatedResult(zakatResultCard("info", {
              kicker: t("zakatSistaniConditions")
            }))
            return
          }
          if (result.status === "below_nisab") {
            showCalculatedResult(zakatResultCard("info", {
              kicker: t("zakatSistaniBelow", formatted)
            }))
            return
          }
          showCalculatedResult(zakatResultCard("due", {
            kicker: t("zakatDue"),
            amount: formatted.amount,
            rows: [
              ["zakatTradeBase", formatted.tradeGoodsBase],
              ["zakatGoldCoinBase", formatted.goldCoinsBase],
              ["zakatSilverCoinBase", formatted.silverCoinsBase]
            ],
            note: t("zakatSistaniDue")
          }))
          return
        }
        if (result.status === "below_nisab") {
          showCalculatedResult(zakatResultCard("below", {
            kicker: t("zakatBelow"),
            rows: zakatRows(formatted, false)
          }))
          return
        }
        if (result.status === "hawl_incomplete") {
          showCalculatedResult(zakatResultCard("below", {
            kicker: t("zakatHawl"),
            rows: zakatRows(formatted, false)
          }))
          return
        }
        var note = t("zakatResultNote")
        if (result.overpayment > 0) note += " " + t("zakatOverpaid")
        showCalculatedResult(zakatResultCard("due", {
          kicker: t("zakatDue"),
          amount: formatted.amount,
          rows: zakatRows(formatted, true),
          note: note
        }))
      } catch (error) {
        var reason = String(error && error.message || "")
        if (/metal price/i.test(reason)) sayZakatError("zakatNoPrice")
        else if (/currency|finite|amount|Nisab method|Jafari Nisab|metal price unit|school of thought|supported range/i.test(reason)) sayZakatError("zakatInput")
        else sayZakatError("zakatEngineError")
      }
    })
  }

  /* BMI: WHO adult ranges. Imperial inches must be 0 to 11.9. */
  function initBMI () {
    var form = $("bmi-form")
    if (!form) return
    var heightCmRadio = $("bmi-height-cm")
    var heightFtInRadio = $("bmi-height-ftin")
    var weightKgRadio = $("bmi-weight-kg")
    var weightLbRadio = $("bmi-weight-lb")
    if (heightCmRadio && heightFtInRadio && weightKgRadio && weightLbRadio) {
      var metricGroup = $("bmi-metric")
      var imperialGroup = $("bmi-imperial")
      var kgGroup = $("bmi-weight-kg-group")
      var lbGroup = $("bmi-weight-lb-group")
      var kgInput = $("b-kg")
      var lbInput = $("b-lb")
      var cmInput = $("b-cm")
      var ftInput = $("b-ft")
      var inInput = $("b-in")
      var fields = [
        ["b-kg", "b-kg-error", "bmiWeightError", 20, 300, false],
        ["b-lb", "b-lb-error", "bmiWeightLbError", 44.1, 661.3, false],
        ["b-cm", "b-cm-error", "bmiCmError", 50, 260, false],
        ["b-ft", "b-ft-error", "bmiFtError", 1, 8, true],
        ["b-in", "b-in-error", "bmiInError", 0, 11.99, false]
      ]
      function clearError(field) {
        var input = $(field[0])
        var error = $(field[1])
        if (error) error.textContent = ""
        if (input && input.removeAttribute) input.removeAttribute("aria-invalid")
      }
      function clearErrors() { fields.forEach(clearError) }
      function clearResult() { say("bmi-result", "") }
      function toggleWeightUnit() {
        var kilograms = weightKgRadio.checked
        if (kgGroup) {
          kgGroup.classList.toggle("!hidden", !kilograms)
          kgGroup.setAttribute("aria-hidden", String(!kilograms))
        }
        if (lbGroup) {
          lbGroup.classList.toggle("!hidden", kilograms)
          lbGroup.setAttribute("aria-hidden", String(kilograms))
        }
        if (kgInput) kgInput.disabled = !kilograms
        if (lbInput) lbInput.disabled = kilograms
        clearErrors()
        clearResult()
      }
      function toggleHeightUnit() {
        var metric = heightCmRadio.checked
        if (metricGroup) {
          metricGroup.classList.toggle("!hidden", !metric)
          metricGroup.setAttribute("aria-hidden", String(!metric))
        }
        if (imperialGroup) {
          imperialGroup.classList.toggle("!hidden", metric)
          imperialGroup.setAttribute("aria-hidden", String(metric))
        }
        if (cmInput) cmInput.disabled = !metric
        if (ftInput) ftInput.disabled = metric
        if (inInput) inInput.disabled = metric
        clearErrors()
        clearResult()
      }
      function readField(field) {
        var input = $(field[0])
        var error = $(field[1])
        if (!input || input.disabled) return null
        var raw = String(input.value == null ? "" : input.value).trim()
        var value = null
        if (raw !== "" && /^\d+(?:\.\d+)?$/.test(raw)) value = Number(raw)
        var invalid = value === null || !isFinite(value) || value < field[3] || value > field[4] ||
          (field[5] && !Number.isInteger(value))
        if (invalid) {
          if (error) error.textContent = t(field[2])
          if (input.setAttribute) input.setAttribute("aria-invalid", "true")
          return null
        }
        if (error) error.textContent = ""
        if (input.removeAttribute) input.removeAttribute("aria-invalid")
        return value
      }
      heightCmRadio.addEventListener("change", toggleHeightUnit)
      heightFtInRadio.addEventListener("change", toggleHeightUnit)
      weightKgRadio.addEventListener("change", toggleWeightUnit)
      weightLbRadio.addEventListener("change", toggleWeightUnit)
      fields.forEach(function (field) {
        var input = $(field[0])
        if (input) input.addEventListener("input", function () {
          clearError(field)
          clearResult()
        })
      })
      toggleWeightUnit()
      toggleHeightUnit()
      form.addEventListener("submit", function (e) {
        e.preventDefault()
        clearErrors()
        var kg = null
        if (weightKgRadio.checked) {
          kg = readField(fields[0])
        } else {
          var pounds = readField(fields[1])
          if (pounds !== null) kg = pounds * 0.45359237
        }
        var heightCm = null
        if (heightCmRadio.checked) {
          heightCm = readField(fields[2])
        } else {
          var ft = readField(fields[3])
          var inches = readField(fields[4])
          if (ft !== null && inches !== null) heightCm = (ft * 12 + inches) * 2.54
        }
        if (kg === null || heightCm === null || !isFinite(heightCm) || heightCm <= 0) {
          clearResult()
          return
        }
        var meters = heightCm / 100
        var bmi = kg / (meters * meters)
        if (!isFinite(bmi) || bmi <= 0) {
          say("bmi-result", t("bmiCalcError"))
          return
        }
        var roundedBMI = Number(bmi.toFixed(1))
        var label = bmi < 18.5 ? t("bmiUnder") :
          bmi < 25 ? t("bmiNormal") :
          bmi < 30 ? t("bmiOver") : t("bmiObese")
        say("bmi-result", t("bmiStrictResult", { bmi: roundedBMI.toFixed(1), label: label }) + " " + t("bmiDisclaimer"))
      })
      return
    }
    // Legacy path for other localized pages, whose UI is unchanged.
    var unit = $("bmi-unit")
    function toggle() {
      var metric = unit.value === "metric"
      $("bmi-metric").classList.toggle("hidden", !metric)
      $("bmi-imperial").classList.toggle("hidden", metric)
    }
    unit.addEventListener("change", toggle)
    toggle()
    form.addEventListener("submit", function (e) {
      e.preventDefault()
      var bmi = 0
      if (unit.value === "metric") {
        var kg = num("b-kg")
        var cm = num("b-cm")
        if (kg === null || cm === null || kg < 2 || kg > 500 || cm < 50 || cm > 300) {
          say("bmi-result", t("bmiInput"))
          return
        }
        bmi = kg / Math.pow(cm / 100, 2)
      } else {
        var lb = num("b-lb")
        var ft = num("b-ft")
        var inch = num("b-in") || 0
        if (lb === null || lb < 4 || lb > 1100 || ft === null || ft < 1 || ft > 9 || inch < 0 || inch >= 12) {
          say("bmi-result", t("bmiInputImp"))
          return
        }
        bmi = 703 * lb / Math.pow(ft * 12 + inch, 2)
      }
      var label = bmi < 18.5 ? t("bmiUnder") : bmi < 25 ? t("bmiNormal") : bmi < 30 ? t("bmiOver") : t("bmiObese")
      say("bmi-result", t("bmiResult", { bmi: bmi.toFixed(1), label: label }))
    })
  }

  function initProfit () {
    var form = $("pl-form")
    if (!form) return
    var businessFields = $("pl-business-fields")
    var productFields = $("pl-product-fields")
    var modes = document.querySelectorAll('input[name="pl-mode"]')
    function currentMode () {
      for (var i = 0; i < modes.length; i++) {
        if (modes[i].checked) return modes[i].value
      }
      return "product"
    }
    function updateMode () {
      var business = currentMode() === "business"
      if (businessFields) businessFields.hidden = !business
      if (productFields) productFields.hidden = business
      say("pl-result", "")
    }
    Array.prototype.forEach.call(modes, function (radio) {
      radio.addEventListener("change", updateMode)
    })
    updateMode()
    form.addEventListener("submit", function (e) {
      e.preventDefault()
      if (currentMode() === "business") {
        var revenue = num("p-revenue")
        var cogs = num("p-cogs")
        var expenses = num("p-expenses")
        if (revenue === null || cogs === null || expenses === null ||
            !Number.isFinite(revenue) || !Number.isFinite(cogs) || !Number.isFinite(expenses) ||
            revenue < 0 || cogs < 0 || expenses < 0) {
          say("pl-result", "Enter zero or positive numbers for revenue, cost of goods sold and other expenses.")
          return
        }
        var gross = revenue - cogs
        var net = gross - expenses
        var margin = revenue === 0 ? "N/A (revenue is zero)" : (net / revenue * 100).toFixed(2) + "%"
        say("pl-result", "Gross profit/loss: " + fmt(gross) + ". Net operating profit/loss: " +
          fmt(net) + ". Net operating margin: " + margin + ".")
        return
      }
      var cost = num("p-cost")
      var sell = num("p-sell")
      if (cost === null || sell === null || !Number.isFinite(cost) || !Number.isFinite(sell) || cost < 0 || sell < 0) {
        say("pl-result", t("profitEnter"))
        return
      }
      var diff = sell - cost
      var word = diff >= 0 ? t("profitWord") : t("lossWord")
      var amount = fmt(Math.abs(diff))
      // Margin uses selling price, while markup uses cost. Neither denominator may be zero.
      var margin = sell === 0 ? "N/A" : (diff / sell * 100).toFixed(2) + "%"
      var marginResult = " " + t("profitMargin") + ": " + margin + "."
      if (cost === 0) {
        say("pl-result", word + ": " + amount + ". " + t("profitNA") + marginResult)
        return
      }
      var pct = (diff / cost) * 100
      say("pl-result", word + ": " + amount + " (" + Math.abs(pct).toFixed(2) + " " + t("profitPct") + ")." + marginResult)
    })
  }

  function initAge () {
    var form = $("age-form")
    if (!form) return
    form.addEventListener("submit", function (e) {
      e.preventDefault()
      var value = $("a-dob").value
      if (!value) {
        say("age-result", t("ageEnter"))
        return
      }
      var parts = value.split("-").map(Number)
      if (!/^\d{4}-\d{2}-\d{2}$/.test(value) || parts.length !== 3 ||
          parts[0] < 100 || parts[1] < 1 || parts[1] > 12 ||
          parts[2] < 1 || parts[2] > new Date(Date.UTC(parts[0], parts[1], 0)).getUTCDate()) {
        say("age-result", t("ageCheck"))
        return
      }
      var now = new Date()
      var todayUtc = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate())
      var bornUtc = Date.UTC(parts[0], parts[1] - 1, parts[2])
      if (bornUtc > todayUtc) {
        say("age-result", t("ageFuture"))
        return
      }
      var total = Math.round((todayUtc - bornUtc) / 86400000)
      var years = now.getFullYear() - parts[0]
      var months = now.getMonth() - (parts[1] - 1)
      var completedMonths = years * 12 + months
      function anniversaryUtc (count) {
        var index = (parts[1] - 1) + count
        var year = parts[0] + Math.floor(index / 12)
        var month = ((index % 12) + 12) % 12
        var maxDay = new Date(Date.UTC(year, month + 1, 0)).getUTCDate()
        return Date.UTC(year, month, Math.min(parts[2], maxDay))
      }
      if (anniversaryUtc(completedMonths) > todayUtc) completedMonths--
      if (completedMonths < 0) completedMonths = 0
      years = Math.floor(completedMonths / 12)
      months = completedMonths % 12
      var days = Math.round((todayUtc - anniversaryUtc(completedMonths)) / 86400000)
      if (years > 150) {
        say("age-result", t("ageCheck"))
        return
      }
      say("age-result", t("ageResult", { y: years, m: months, d: days, t: fmt(total) }))
    })
  }

  function initDiscount () {
    var form = $("disc-form")
    if (!form) return
    form.addEventListener("submit", function (e) {
      e.preventDefault()
      var price = num("d-price")
      var pct = num("d-pct")
      if (price === null || pct === null || price < 0 || pct < 0 || pct > 100) {
        say("disc-result", t("discInput"))
        return
      }
      var saved = Math.round(price * pct) / 100
      var final = Math.round((price - saved) * 100) / 100
      say("disc-result", t("discResult", { saved: fmt(saved), final: fmt(final) }))
    })
  }

  function unitName (key) {
    return MSG[lang()].units[key]
  }

  function fillUnits () {
    var cat = $("u-cat").value
    var from = $("u-from")
    var to = $("u-to")
    from.innerHTML = ""
    to.innerHTML = ""
    UNITS[cat].keys.forEach(function (key) {
      var a = document.createElement("option")
      a.value = key
      a.textContent = unitName(key)
      from.appendChild(a)
      var b = document.createElement("option")
      b.value = key
      b.textContent = unitName(key)
      to.appendChild(b)
    })
    to.selectedIndex = 1
  }

  function toCelsius (v, unit) {
    if (unit === "C") return v
    if (unit === "F") return (v - 32) * (5 / 9)
    return v - 273.15
  }

  function fromCelsius (c, unit) {
    if (unit === "C") return c
    if (unit === "F") return c * (9 / 5) + 32
    return c + 273.15
  }

  function initConverter () {
    var form = $("conv-form")
    if (!form) return
    $("u-cat").addEventListener("change", fillUnits)
    fillUnits()
    form.addEventListener("submit", function (e) {
      e.preventDefault()
      var cat = $("u-cat").value
      var v = num("u-val")
      var from = $("u-from").value
      var to = $("u-to").value
      if (v === null) {
        say("conv-result", t("convEnter"))
        return
      }
      if (cat === "temp") {
        if (from === "K" && v < 0) {
          say("conv-result", t("convKelvin"))
          return
        }
        if ((from === "C" && v < -273.15) || (from === "F" && v < -459.67)) {
          say("conv-result", t("convAbsoluteZero"))
          return
        }
        var celsius = toCelsius(v, from)
        if (celsius < -273.1500001) {
          say("conv-result", t("convAbsoluteZero"))
          return
        }
        var converted = fromCelsius(celsius, to)
        if (!isFinite(converted)) {
          say("conv-result", t("convRange"))
          return
        }
        say("conv-result", t("convResult", { v: fmt(v), from: unitName(from), out: converted.toFixed(2), to: unitName(to) }))
        return
      }
      if (v < 0) {
        say("conv-result", t("convNeg", { cat: MSG[lang()].cats[cat] }))
        return
      }
      var base = UNITS[cat].base
      var out = v * (base[from] / base[to])
      if (!isFinite(out)) {
        say("conv-result", t("convRange"))
        return
      }
      var shown = Number(out.toPrecision(6)).toLocaleString(MSG[lang()].numeric, { maximumFractionDigits: 6 })
      say("conv-result", t("convResult", { v: fmt(v), from: unitName(from), out: shown, to: unitName(to) }))
    })
  }

  /* Standard calculator: recursive descent parser with parentheses. No eval, no Function constructor. */
  function evaluate (expr) {
    var tokens = expr.match(/(?:\d+(?:\.\d*)?|\.\d+)|[+\-*\/()]/g)
    if (!tokens) throw new Error("incomplete")
    var pos = 0

    function peek () {
      return tokens[pos]
    }

    function next () {
      pos += 1
      return tokens[pos - 1]
    }

    function factor () {
      var tok = next()
      if (tok === undefined) throw new Error("incomplete")
      if (tok === "-") return -factor()
      if (tok === "(") {
        var inner = sum()
        if (next() !== ")") throw new Error("incomplete")
        return inner
      }
      var n = Number(tok)
      if (!isFinite(n)) throw new Error("invalid")
      return n
    }

    function product () {
      var value = factor()
      while (peek() === "*" || peek() === "/") {
        var op = next()
        var right = factor()
        if (op === "/") {
          if (right === 0) throw new Error("divzero")
          value = value / right
        } else {
          value = value * right
        }
      }
      return value
    }

    function sum () {
      var value = product()
      while (peek() === "+" || peek() === "-") {
        var op = next()
        var right = product()
        value = op === "+" ? value + right : value - right
      }
      return value
    }

    var result = sum()
    if (pos !== tokens.length) throw new Error("incomplete")
    if (!isFinite(result)) throw new Error("invalid")
    return result
  }

  function evaluateScientific (expr, angleMode, ansValue) {
    var source = String(expr || "").replace(/\s+/g, "")
    if (!source) throw new Error("incomplete")
    if (source.length > 1000) throw new Error("invalid")
    var tokenPattern = /(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?|[A-Za-z]+|[+\-*\/^(),!%]/g
    var tokens = []
    var match
    var consumed = ""
    while ((match = tokenPattern.exec(source)) !== null) {
      tokens.push(match[0])
      consumed += match[0]
    }
    if (consumed !== source || !tokens.length || tokens.length > 256) throw new Error("invalid")
    var openDepth = 0
    for (var bi = 0; bi < tokens.length; bi += 1) {
      if (tokens[bi] === "(") openDepth += 1
      else if (tokens[bi] === ")") openDepth -= 1
    }
    while (openDepth > 0) { tokens.push(")"); openDepth -= 1 }
    var pos = 0
    function peek () { return tokens[pos] }
    function next () { return tokens[pos++] }
    function requireFinite (value) {
      if (!isFinite(value)) throw new Error("invalid")
      return value
    }
    function factorial (value) {
      if (!isFinite(value) || value < 0 || Math.floor(value) !== value || value > 170) throw new Error("domain")
      var out = 1
      for (var k = 2; k <= value; k += 1) out *= k
      return out
    }
    function choose (n, r, permutation) {
      if (!isFinite(n) || !isFinite(r) || Math.floor(n) !== n || Math.floor(r) !== r || n < 0 || r < 0 || r > n || n > 170) throw new Error("domain")
      var out = 1
      for (var k = 0; k < r; k += 1) out *= n - k
      return permutation ? out : out / factorial(r)
    }
    function callFunction (name, args) {
      var x = args[0]
      if (["mean", "median", "min", "max", "sum", "stdev", "stdevp", "var", "varp", "gcd", "lcm"].indexOf(name) !== -1) {
        if (!args.length || (["stdev", "var"].indexOf(name) !== -1 && args.length < 2)) throw new Error("domain")
        var values = args.slice()
        if (name === "sum") return values.reduce(function (a, b) { return a + b }, 0)
        if (name === "mean") return values.reduce(function (a, b) { return a + b }, 0) / values.length
        if (name === "min") return Math.min.apply(Math, values)
        if (name === "max") return Math.max.apply(Math, values)
        if (name === "median") {
          values.sort(function (a, b) { return a - b })
          var mid = Math.floor(values.length / 2)
          return values.length % 2 ? values[mid] : (values[mid - 1] + values[mid]) / 2
        }
        if (name === "gcd" || name === "lcm") {
          var resultInt = Math.abs(values[0])
          for (var gi = 0; gi < values.length; gi += 1) {
            if (Math.floor(values[gi]) !== values[gi] || Math.abs(values[gi]) > 1e9) throw new Error("domain")
          }
          for (var g = 1; g < values.length; g += 1) {
            var aInt = resultInt, bInt = Math.abs(values[g])
            while (bInt) { var tempInt = bInt; bInt = aInt % bInt; aInt = tempInt }
            resultInt = name === "gcd" ? aInt : (resultInt === 0 || values[g] === 0 ? 0 : Math.abs(resultInt * values[g]) / aInt)
          }
          return resultInt
        }
        var avg = values.reduce(function (a, b) { return a + b }, 0) / values.length
        var squares = values.reduce(function (total, n) { return total + Math.pow(n - avg, 2) }, 0)
        var divisor = (name === "stdev" || name === "var") ? values.length - 1 : values.length
        var variance = squares / divisor
        return (name === "stdev" || name === "stdevp") ? Math.sqrt(variance) : variance
      }
      if (name === "log" && args.length === 2) {
        if (args[0] <= 0 || args[1] <= 0 || args[1] === 1) throw new Error("domain")
        return requireFinite(Math.log(args[0]) / Math.log(args[1]))
      }
      if (name === "root") {
        if (args.length !== 2 || args[0] === 0) throw new Error("domain")
        var degree = args[0], radicand = args[1]
        if (radicand < 0 && (Math.floor(degree) !== degree || Math.abs(degree % 2) !== 1)) throw new Error("domain")
        return requireFinite(radicand < 0 ? -Math.pow(-radicand, 1 / degree) : Math.pow(radicand, 1 / degree))
      }
      if (name === "npr" || name === "ncr" || name === "mod") {
        if (args.length !== 2) throw new Error("domain")
        if (name === "npr") return choose(args[0], args[1], true)
        if (name === "ncr") return choose(args[0], args[1], false)
        if (args[1] === 0) throw new Error("divzero")
        return args[0] % args[1]
      }
      if (args.length !== 1) throw new Error("domain")
      var radians = angleMode === "DEG" ? x * Math.PI / 180 : x
      var value
      switch (name) {
        case "sin": value = Math.sin(radians); break
        case "cos": value = Math.cos(radians); break
        case "tan":
          if (Math.abs(Math.cos(radians)) < 1e-12) throw new Error("domain")
          value = Math.tan(radians); break
        case "asin": case "arcsin":
          if (x < -1 || x > 1) throw new Error("domain")
          value = Math.asin(x); if (angleMode === "DEG") value *= 180 / Math.PI; break
        case "acos": case "arccos":
          if (x < -1 || x > 1) throw new Error("domain")
          value = Math.acos(x); if (angleMode === "DEG") value *= 180 / Math.PI; break
        case "atan": case "arctan":
          value = Math.atan(x); if (angleMode === "DEG") value *= 180 / Math.PI; break
        case "acsc": if (Math.abs(x) < 1 || x === 0) throw new Error("domain"); value = Math.asin(1 / x); if (angleMode === "DEG") value *= 180 / Math.PI; break
        case "asec": if (Math.abs(x) < 1) throw new Error("domain"); value = Math.acos(1 / x); if (angleMode === "DEG") value *= 180 / Math.PI; break
        case "acot": value = Math.atan2(1, x); if (angleMode === "DEG") value *= 180 / Math.PI; break
        case "sinh": value = Math.sinh(x); break
        case "cosh": value = Math.cosh(x); break
        case "tanh": value = Math.tanh(x); break
        case "csch": if (x === 0) throw new Error("domain"); value = 1 / Math.sinh(x); break
        case "sech": value = 1 / Math.cosh(x); break
        case "coth": if (x === 0) throw new Error("domain"); value = 1 / Math.tanh(x); break
        case "asinh": value = Math.asinh(x); break
        case "acosh": if (x < 1) throw new Error("domain"); value = Math.acosh(x); break
        case "atanh": if (x <= -1 || x >= 1) throw new Error("domain"); value = Math.atanh(x); break
        case "sqrt": if (x < 0) throw new Error("domain"); value = Math.sqrt(x); break
        case "cbrt": value = Math.cbrt(x); break
        case "abs": value = Math.abs(x); break
        case "log": if (x <= 0) throw new Error("domain"); value = Math.log(x) / Math.LN10; break
        case "ln": if (x <= 0) throw new Error("domain"); value = Math.log(x); break
        case "exp": value = Math.exp(x); break
        case "floor": value = Math.floor(x); break
        case "ceil": value = Math.ceil(x); break
        case "round": value = Math.round(x); break
        case "fact": case "factorial": value = factorial(x); break
        case "sec": if (Math.abs(Math.cos(radians)) < 1e-12) throw new Error("domain"); value = 1 / Math.cos(radians); break
        case "csc": if (Math.abs(Math.sin(radians)) < 1e-12) throw new Error("domain"); value = 1 / Math.sin(radians); break
        case "cot": if (Math.abs(Math.sin(radians)) < 1e-12) throw new Error("domain"); value = 1 / Math.tan(radians); break
        default: throw new Error("invalid")
      }
      return requireFinite(value)
    }
    function primary () {
      var tok = next()
      if (tok === undefined) throw new Error("incomplete")
      if (tok === "(") {
        var inner = sum()
        if (next() !== ")") throw new Error("incomplete")
        return inner
      }
      if (/^(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/.test(tok)) return requireFinite(Number(tok))
      if (/^[A-Za-z]+$/.test(tok)) {
        var name = tok.toLowerCase()
        if (peek() === "(") {
          next()
          var args = []
          if (peek() !== ")") {
            args.push(sum())
            while (peek() === ",") { next(); args.push(sum()) }
          }
          if (next() !== ")") throw new Error("incomplete")
          return requireFinite(callFunction(name, args))
        }
        if (name === "pi") return Math.PI
        if (name === "e") return Math.E
        if (name === "ans") return requireFinite(ansValue)
        throw new Error("invalid")
      }
      throw new Error("invalid")
    }
    function postfix () {
      var value = primary()
      while (peek() === "!" || peek() === "%") {
        var op = next()
        value = op === "!" ? factorial(value) : value / 100
      }
      return requireFinite(value)
    }
    function power () {
      var value = postfix()
      if (peek() === "^") {
        next()
        value = Math.pow(value, unary())
      }
      return requireFinite(value)
    }
    function unary () {
      if (peek() === "+") { next(); return unary() }
      if (peek() === "-") { next(); return -unary() }
      return power()
    }
    function product () {
      var value = unary()
      while (peek() === "*" || peek() === "/") {
        var op = next()
        var right = unary()
        if (op === "/" && right === 0) throw new Error("divzero")
        value = op === "*" ? value * right : value / right
        requireFinite(value)
      }
      return value
    }
    function sum () {
      var value = product()
      while (peek() === "+" || peek() === "-") {
        var op = next()
        var right = product()
        value = op === "+" ? value + right : value - right
        requireFinite(value)
      }
      return value
    }
    var result = sum()
    if (pos !== tokens.length) throw new Error("incomplete")
    return requireFinite(result)
  }

  function initCalculator () {
    var pad = $("calc-pad")
    if (!pad) return
    var display = $("calc-display")
    var sciPad = $("scientific-pad")
    var modeToggle = $("calc-mode-toggle")
    var historyEl = $("calc-history")
    var expr = ""
    var scientific = false
    var angleMode = "DEG"
    var ansValue = 0
    var memory = 0
    var history = []
    if (sciPad) sciPad.hidden = true
    if (modeToggle) {
      modeToggle.textContent = t("calcScientificMode")
      modeToggle.setAttribute("aria-pressed", "false")
    }
    function format (value) {
      if (!isFinite(value)) throw new Error("invalid")
      var rounded = Math.abs(value) < 1e12 ? Math.round(value * 1e12) / 1e12 : value
      return String(rounded)
    }
    function render (text) {
      display.textContent = text === "" ? "0" : text.replace(/\*/g, "×").replace(/\//g, "÷").replace(/-/g, "−")
    }
    function errorText (err) {
      if (err.message === "divzero") return t("calcDiv")
      if (err.message === "domain") return t("calcDomainError")
      if (err.message === "incomplete") return t("calcError")
      return t("calcError")
    }
    function paintHistory () {
      if (!historyEl) return
      historyEl.textContent = history.slice(-5).reverse().join("  ·  ")
    }
    function clear () {
      expr = ""
      render("")
    }
    function press (key) {
      if (key === "angle-toggle") {
        angleMode = angleMode === "DEG" ? "RAD" : "DEG"
        var angleBtn = $("calc-angle-toggle")
        if (angleBtn) {
          angleBtn.textContent = angleMode
          angleBtn.setAttribute("aria-pressed", angleMode === "RAD" ? "true" : "false")
        }
        return
      }
      if (key === "C") { clear(); return }
      if (key === "BS") { expr = expr.slice(0, -1); render(expr); return }
      if (key === "M+") {
        try { memory = scientific ? evaluateScientific(expr, angleMode, ansValue) : evaluate(expr) } catch (err) { return }
        return
      }
      if (key === "MR") { expr += format(memory); render(expr); return }
      if (key === "MC") { memory = 0; return }
      if (key === "Ans") { expr += "ans"; render(expr); return }
      if (key === "pi" || key === "e") { expr += key; render(expr); return }
      if ((key === "square" || key === "cube") && scientific) { expr += key === "square" ? "^2" : "^3"; render(expr); return }
      if (key === "tenpow" && scientific) { expr += "10^("; render(expr); return }
      if (key === "reciprocal" && scientific) { expr += "1/("; render(expr); return }
      if (key === "sqrt" && !scientific) {
        if (expr.trim() === "") { display.textContent = t("calcNeedValue"); return }
        try {
          var radicand = evaluate(expr)
          if (radicand < 0) { expr = ""; display.textContent = t("calcSqrtNegative"); return }
          expr = format(Math.sqrt(radicand)); render(expr)
        } catch (err) { expr = ""; display.textContent = errorText(err) }
        return
      }
      if (key === "sqrt" || key === "cbrt" || key === "sin" || key === "cos" || key === "tan" ||
          key === "asin" || key === "acos" || key === "atan" || key === "sinh" || key === "cosh" ||
          key === "tanh" || key === "csch" || key === "sech" || key === "coth" || key === "asinh" || key === "acosh" || key === "atanh" || key === "acsc" || key === "asec" || key === "acot" || key === "root" || key === "abs" ||
          key === "log" || key === "ln" || key === "exp" || key === "floor" || key === "ceil" ||
          key === "round" || key === "sec" || key === "csc" || key === "cot" || key === "nPr" ||
          key === "nCr" || key === "mod" || key === "mean" || key === "median" || key === "min" || key === "max" || key === "sum" || key === "stdev" || key === "stdevp" || key === "var" || key === "varp" || key === "gcd" || key === "lcm") {
        expr += key + "("
        render(expr)
        return
      }
      if (key === "=") {
        try {
          var value = scientific ? evaluateScientific(expr, angleMode, ansValue) : evaluate(expr)
          ansValue = value
          var result = format(value)
          history.push(expr + " = " + result)
          if (history.length > 20) history.shift()
          paintHistory()
          expr = result
          render(expr)
        } catch (err) {
          display.textContent = errorText(err)
          expr = ""
        }
        return
      }
      if (key === "%") {
        if (scientific) { expr += "%"; render(expr) }
        else {
          expr = expr.replace(/(\d+\.?\d*)$/, function (m) { return String(Number(m) / 100) })
          render(expr)
        }
        return
      }
      if (scientific && key === "-" && /[+*\/^]$/.test(expr)) { expr += key; render(expr); return }
      if (/^[+\-*\/^]$/.test(key)) {
        if (expr === "" && key !== "-") return
        if (/[+\-*\/^]$/.test(expr) && expr.length > 1) expr = expr.slice(0, -1)
        expr += key
        render(expr)
        return
      }
      if (key === "!" || key === "(" || key === ")" || key === ",") {
        expr += key
        render(expr)
        return
      }
      if (key === "0" && expr === "") { expr = "0"; render(expr); return }
      expr += key
      render(expr)
    }
    pad.addEventListener("click", function (e) {
      var btn = e.target.closest("button")
      if (!btn) return
      press(btn.getAttribute("data-key"))
    })
    if (sciPad) sciPad.addEventListener("click", function (e) {
      var btn = e.target.closest("button")
      if (!btn) return
      press(btn.getAttribute("data-key"))
    })
    document.addEventListener("keydown", function (e) {
      var target = e.target || {}
      var tag = String(target.tagName || "").toLowerCase()
      if (tag === "input" || tag === "textarea" || tag === "select" || target.isContentEditable) return
      if (e.key === "Enter" || e.key === "=") { press("="); e.preventDefault(); return }
      if (e.key === "Backspace") { press("BS"); e.preventDefault(); return }
      if (e.key === "Escape") { press("C"); e.preventDefault(); return }
      if (/^[0-9.]$/.test(e.key) || "+-*/^(),!%".indexOf(e.key) !== -1) { press(e.key); e.preventDefault() }
    })
    if (modeToggle) modeToggle.addEventListener("click", function () {
      scientific = !scientific
      expr = ""
      render("")
      if (sciPad) sciPad.hidden = !scientific
      pad.hidden = scientific
      modeToggle.textContent = scientific ? t("calcStandardMode") : t("calcScientificMode")
      modeToggle.setAttribute("aria-pressed", scientific ? "true" : "false")
      var angleBtn = $("calc-angle-toggle")
      if (angleBtn) angleBtn.textContent = angleMode
    })
  }

  function initTasbih () {
    var countEl = $("t-count")
    if (!countEl) return
    var target = $("t-target")
    var customTarget = $("t-custom-target")
    var customTargetWrap = $("t-custom-target-wrap")
    var targetError = $("t-target-error")
    var phrase = $("t-phrase")
    var customPhrase = $("t-custom-phrase")
    var phraseError = $("t-phrase-error")
    var progress = $("t-progress")
    if (!target || !progress) return
    // Keep the older simple counter interface working for existing test fixtures or cached markup.
    if (!phrase || !customPhrase || !customTarget || !targetError || !phraseError) {
      var legacyCount = 0
      try { legacyCount = Number(window.localStorage.getItem("tasbih-count")) || 0 } catch (err) { legacyCount = 0 }
      function legacySave () {
        try { window.localStorage.setItem("tasbih-count", String(legacyCount)) } catch (err) { return }
      }
      function legacyPaint () {
        countEl.textContent = String(legacyCount)
        var legacyGoal = Number(target.value)
        if (legacyGoal === 0) progress.textContent = t("tasbihNone")
        else if (legacyCount >= legacyGoal) progress.textContent = t("tasbihReached", { goal: legacyGoal })
        else progress.textContent = t("tasbihLeft", { left: legacyGoal - legacyCount, goal: legacyGoal })
      }
      $("t-tap").addEventListener("click", function () { legacyCount += 1; legacySave(); legacyPaint() })
      $("t-reset").addEventListener("click", function () { legacyCount = 0; legacySave(); legacyPaint() })
      target.addEventListener("change", legacyPaint)
      legacyPaint()
      return
    }
    var lifetimeEl = $("t-lifetime")
    var storageNote = $("t-storage-note")
    var count = 0
    var lifetime = 0
    var phraseValue = "SubhanAllah"
    var storageAvailable = true
    var lastTargetReached = false

    function readStored (key) {
      try {
        return window.localStorage.getItem(key)
      } catch (err) {
        storageAvailable = false
        return null
      }
    }
    function writeStored (key, value) {
      try {
        window.localStorage.setItem(key, String(value))
      } catch (err) {
        storageAvailable = false
      }
    }
    function showStorageState () {
      if (storageNote) storageNote.hidden = storageAvailable
    }
    function activePhrase () {
      if (phrase.value === "custom") return customPhrase.value.trim()
      return phrase.value
    }
    function activeTarget () {
      if (target.value !== "custom") return Number(target.value)
      var raw = customTarget.value.trim()
      if (!/^[0-9]+$/.test(raw)) return null
      var n = Number(raw)
      return Number.isSafeInteger(n) && n >= 1 && n <= 10000 ? n : null
    }
    function saveCount () { writeStored("tasbih.count", count); showStorageState() }
    function savePhrase () { writeStored("tasbih.phrase", phrase.value === "custom" ? "custom:" + customPhrase.value.trim() : phrase.value); showStorageState() }
    function saveLifetime () { writeStored("tasbih.lifetime", lifetime); showStorageState() }
    function saveTarget () {
      writeStored("tasbih.target", target.value)
      writeStored("tasbih.customTarget", customTarget.value.trim().slice(0, 20))
      showStorageState()
    }
    function paint (allowVibration) {
      countEl.textContent = String(count)
      if (lifetimeEl) lifetimeEl.textContent = String(lifetime)
      var goal = activeTarget()
      if (target.value === "custom" && goal === null) {
        targetError.textContent = customTarget.value.trim() ? "Enter a whole number from 1 to 10,000." : ""
        progress.textContent = "Set a valid target to see progress."
        lastTargetReached = false
        return
      }
      targetError.textContent = ""
      if (goal !== null && count >= goal) {
        progress.textContent = t("tasbihReached", { goal: goal, count: Math.min(count, goal) })
        if (allowVibration && !lastTargetReached && typeof navigator !== "undefined" && typeof navigator.vibrate === "function") {
          try { navigator.vibrate(80) } catch (err) { /* vibration is optional */ }
        }
        lastTargetReached = true
      } else {
        progress.textContent = goal === null ? "Set a valid target to see progress." : t("tasbihLeft", { left: goal - count, goal: goal })
        lastTargetReached = false
      }
    }
    function increment () {
      var goal = activeTarget()
      if (goal === null) {
        targetError.textContent = "Enter a whole number from 1 to 10,000."
        customTarget.focus()
        return
      }
      if (phrase.value === "custom" && !activePhrase()) {
        phraseError.textContent = "Enter a custom phrase up to 40 characters."
        customPhrase.focus()
        return
      }
      phraseError.textContent = ""
      count += 1
      lifetime += 1
      saveCount()
      saveLifetime()
      paint(true)
    }
    var storedCount = readStored("tasbih.count")
    var storedPhrase = readStored("tasbih.phrase")
    var storedLifetime = readStored("tasbih.lifetime")
    var storedTarget = readStored("tasbih.target")
    var storedCustomTarget = readStored("tasbih.customTarget")
    if (storedCount === null) {
      // Migrate the previous counter key so existing visitors keep their saved count.
      var legacyCount = readStored("tasbih-count")
      if (legacyCount !== null && /^[0-9]+$/.test(legacyCount) && Number.isSafeInteger(Number(legacyCount))) {
        count = Number(legacyCount)
        writeStored("tasbih.count", count)
      }
    } else if (/^[0-9]+$/.test(storedCount) && Number.isSafeInteger(Number(storedCount))) {
      count = Number(storedCount)
    }
    if (storedPhrase !== null && ["SubhanAllah", "Alhamdulillah", "Allahu Akbar", "Astaghfirullah", "La ilaha illallah"].indexOf(storedPhrase) !== -1) phraseValue = storedPhrase
    else if (storedPhrase !== null && storedPhrase.indexOf("custom:") === 0) phraseValue = storedPhrase.slice(7)
    if (storedLifetime !== null && /^[0-9]+$/.test(storedLifetime) && Number.isSafeInteger(Number(storedLifetime))) lifetime = Number(storedLifetime)
    else lifetime = count
    phrase.value = storedPhrase !== null && storedPhrase.indexOf("custom:") === 0 ? "custom" : phraseValue
    if (phrase.value === "custom") customPhrase.value = phraseValue
    if (storedCustomTarget !== null) customTarget.value = storedCustomTarget.slice(0, 20)
    if (storedTarget === "custom" || ["33", "99", "100"].indexOf(storedTarget) !== -1) target.value = storedTarget
    customTargetWrap.hidden = target.value !== "custom"
    customPhrase.disabled = phrase.value !== "custom"
    phrase.addEventListener("change", function () {
      customPhrase.disabled = phrase.value !== "custom"
      if (phrase.value === "custom") customPhrase.focus()
      phraseError.textContent = ""
      phraseValue = phrase.value === "custom" ? customPhrase.value.trim() : phrase.value
      savePhrase()
      paint()
    })
    customPhrase.addEventListener("input", function () {
      if (customPhrase.value.length > 40) customPhrase.value = customPhrase.value.slice(0, 40)
      phraseError.textContent = ""
      if (phrase.value === "custom") {
        phraseValue = customPhrase.value.trim()
        savePhrase()
      }
      showStorageState()
    })
    target.addEventListener("change", function () {
      customTargetWrap.hidden = target.value !== "custom"
      targetError.textContent = ""
      lastTargetReached = false
      saveTarget()
      paint()
    })
    customTarget.addEventListener("input", function () {
      targetError.textContent = ""
      lastTargetReached = false
      saveTarget()
      paint()
    })
    $("t-tap").addEventListener("click", increment)
    $("t-undo").addEventListener("click", function () {
      if (count > 0) count -= 1
      saveCount()
      paint()
    })
    $("t-reset").addEventListener("click", function () {
      if (!window.confirm("Reset the current count to zero?")) return
      count = 0
      lastTargetReached = false
      saveCount()
      paint()
    })
    document.addEventListener("keydown", function (event) {
      if (event.defaultPrevented || event.ctrlKey || event.metaKey || event.altKey) return
      var el = event.target
      if (el && (el.isContentEditable || /^(INPUT|TEXTAREA|SELECT|BUTTON|A|SUMMARY)$/.test(el.tagName))) return
      if (event.code === "Space" || event.key === "Enter") {
        event.preventDefault()
        increment()
      }
    })
    showStorageState()
    paint()
  }

  function initStopwatch () {
    var display = $("sw-display")
    if (!display) return
    var startedAt = 0
    var elapsed = 0
    var timer = null
    function pad (n) {
      return String(n).padStart(2, "0")
    }
    function paint () {
      var ms = elapsed
      var h = Math.floor(ms / 3600000)
      var m = Math.floor(ms / 60000) % 60
      var s = Math.floor(ms / 1000) % 60
      var cs = Math.floor(ms / 10) % 100
      display.textContent = pad(h) + ":" + pad(m) + ":" + pad(s) + "." + pad(cs)
    }
    function tick () {
      var now = performance.now()
      elapsed += now - startedAt
      startedAt = now
      paint()
    }
    $("sw-start").addEventListener("click", function () {
      if (timer) return
      startedAt = performance.now()
      timer = setInterval(tick, 50)
    })
    $("sw-stop").addEventListener("click", function () {
      if (!timer) return
      tick()
      clearInterval(timer)
      timer = null
    })
    $("sw-reset").addEventListener("click", function () {
      if (timer) clearInterval(timer)
      timer = null
      elapsed = 0
      paint()
    })
    paint()
  }

  /* Dark mode: the class is set before first paint in the page head. This only switches it and remembers the choice. */
  function initTheme () {
    var btn = $("theme-toggle")
    if (!btn) return
    function isDark () {
      return document.documentElement.classList.contains("dark")
    }
    function label () {
      btn.textContent = isDark() ? t("themeLight") : t("themeDark")
      btn.setAttribute("aria-pressed", isDark() ? "true" : "false")
    }
    btn.addEventListener("click", function () {
      var dark = !isDark()
      document.documentElement.classList.toggle("dark", dark)
      try {
        window.localStorage.setItem("theme", dark ? "dark" : "light")
      } catch (err) {
        return
      }
      label()
    })
    label()
  }

  function initAds () {
    var slots = document.querySelectorAll(".adsbygoogle")
    if (!slots.length) return
    slots.forEach(function () {
      try {
        (window.adsbygoogle = window.adsbygoogle || []).push({})
      } catch (err) {
        return
      }
    })
  }


  /* Deterministic time conversions, without eval or external requests. */
  function timeConversionNumber (value) {
    var n = Number(value)
    return value.trim() !== "" && Number.isFinite(n) && n >= 0 && n <= 1000000 ? n : null
  }

  function normalizeYearsDaysQuestion (raw) {
    var digitSets = ["٠١٢٣٤٥٦٧٨٩", "۰۱۲۳۴۵۶۷۸۹", "०१२३४५६७८९"]
    var text = Array.from(String(raw || "").toLowerCase()).map(function (character) {
      for (var index = 0; index < digitSets.length; index++) {
        var digit = digitSets[index].indexOf(character)
        if (digit !== -1) return String(digit)
      }
      return character
    }).join("")
    var spokenNumbers = {
      zero: "0", oh: "0", a: "1", an: "1", one: "1", two: "2", three: "3",
      four: "4", five: "5", six: "6", seven: "7", eight: "8", nine: "9",
      ten: "10", eleven: "11", twelve: "12", thirteen: "13", fourteen: "14",
      fifteen: "15", sixteen: "16", seventeen: "17", eighteen: "18", nineteen: "19",
      twenty: "20", thirty: "30", forty: "40", fifty: "50", sixty: "60",
      seventy: "70", eighty: "80", ninety: "90"
    }
    return text
      .replace(/\b\d{1,3}(?:\s+\d{3}){1,2}\b/g, function (grouped) {
        return grouped.replace(/\s+/g, "")
      })
      .replace(/\b(\d+(?:\.\d+)?)\s*(?:thousand|k)\b/gi, function (match, amount) {
        return String(Number(amount) * 1000)
      })
      .replace(/\b(\d+(?:\.\d+)?)\s*million\b/gi, function (match, amount) {
        return String(Number(amount) * 1000000)
      })
      .replace(/\b(\d+(?:\.\d+)?)\s*billion\b/gi, function (match, amount) {
        return String(Number(amount) * 1000000000)
      })
      .replace(/\b(\d+(?:\.\d+)?)\s*trillion\b/gi, function (match, amount) {
        return String(Number(amount) * 1000000000000)
      })
      .replace(/\b(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)[ -]+(one|two|three|four|five|six|seven|eight|nine)\b/g, function (match, tens, units) {
        return String(Number(spokenNumbers[tens]) + Number(spokenNumbers[units]))
      })
      .replace(/\b(zero|oh|a|an|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)\b/g, function (word) {
        return spokenNumbers[word]
      })
      .replace(/\b(\d+(?:\.\d+)?)\s*hundred\b/gi, function (match, amount) {
        return String(Number(amount) * 100)
      })
      .replace(/\b(\d+(?:\.\d+)?)\s*(?:thousand|k)\b/gi, function (match, amount) {
        return String(Number(amount) * 1000)
      })
      .replace(/\b(\d+(?:\.\d+)?)\s*million\b/gi, function (match, amount) {
        return String(Number(amount) * 1000000)
      })
      .replace(/\b(\d+(?:\.\d+)?)\s*billion\b/gi, function (match, amount) {
        return String(Number(amount) * 1000000000)
      })
      .replace(/\b(\d+(?:\.\d+)?)\s*trillion\b/gi, function (match, amount) {
        return String(Number(amount) * 1000000000000)
      })
      .replace(/سال(?:وں)?|سنوات?|سنة/g, " years ")
      .replace(/مہینے|مہینہ|مہینوں|أشهر|شهر/g, " months ")
      .replace(/دن|أيام|يوم/g, " days ")
      .replace(/साल|वर्ष/g, " years ")
      .replace(/महीने|महीना|महीनों/g, " months ")
      .replace(/दिन/g, " days ")
      .replace(/में/g, " in ")
      .replace(/कितने|कितनी|कितना/g, " how many ")
      .replace(/और/g, " and ")
      .replace(/होते हैं|होते|होती|होता है|हैं|है/g, " ")
      .replace(/کتنے|کتنی|کتنا|كم عدد|كم/g, " how many ")
      .replace(/میں|في/g, " in ")
      .replace(/اور/g, " and ")
      .replace(/ہوتے ہیں|ہوتے|ہوتی|ہوتا ہے|ہیں|ہے/g, " ")
      .replace(/\b(?:saal|sal|yrs?|yr)\b/g, " years ")
      .replace(/\b(?:mahine|mahinay|mahina|mahinon|maheene|mahino)\b/g, " months ")
      .replace(/\b(?:mos?|mo)\b/g, " months ")
      .replace(/\b(?:din)\b/g, " days ")
      .replace(/\b(?:haftay|hafta)\b/g, " weeks ")
      .replace(/\b(?:ghantay|ghanta)\b/g, " hours ")
      .replace(/\b(?:kitnay|kitny|kitne|kitni|kitna)\b/g, " how many ")
      .replace(/\b(?:aur)\b/g, " and ")
      .replace(/\b(?:mn|mein|me)\b/g, " in ")
      .replace(/\b(?:hoty|hote|hota|hotay|hain|hn|hai|hy)\b/g, " ")
      .replace(/منفی|سالب/g, " minus ")
      .replace(/[−–—]/g, "-")
      .replace(/[؟?،]/g, " ")
      .replace(/\s+/g, " ").trim()
  }

  function parseTimeConversionInput (raw, direction) {
    if (typeof raw !== "string") return null
    var text = normalizeYearsDaysQuestion(raw)
    if (!text || /-(?=\s*\d)/.test(text)) return null
    var plain = text.replace(/,/g, "")
    if (/^\d+(?:\.\d+)?$/.test(plain) &&
        /^(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d+)?$/.test(text)) {
      return timeConversionNumber(plain)
    }
    var numbers = text.match(/\d+(?:,\d{3})*(?:\.\d+)?/g) || []
    if (numbers.length !== 1) return null
    var token = numbers[0]
    if (!/^(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d+)?$/.test(token)) return null
    var forward = direction === "years-to-days"
    var sourceUnit = forward ? "years?" : "days?"
    var sourceMatches = text.match(new RegExp(sourceUnit + "\\b", "g")) || []
    if (sourceMatches.length !== 1) return null
    if (/\bmonths?\b/.test(text)) return null
    if (/\b(?:half|quarter|plus|minus|more|less|between|from|after|before|until|since|ago|later|today|tomorrow|yesterday)\b/.test(text)) return null
    var escapedToken = token.replace(/\./g, "\\.")
    var quantityAndUnit = new RegExp("(?:^|[^\\w.])" + escapedToken + "\\s*" + sourceUnit + "\\b")
    if (!quantityAndUnit.test(text)) return null
    return timeConversionNumber(token.replace(/,/g, ""))
  }

  function timeConversionFormat (value) {
    if (!Number.isFinite(value)) return "Out of range"
    return value.toLocaleString("en-US", { maximumFractionDigits: 8 })
  }

  function timeConversionUnit (value, singular, plural) {
    var formatted = timeConversionFormat(value)
    var displayedValue = Number(formatted.replace(/,/g, ""))
    return formatted + " " + (displayedValue === 1 ? singular : plural)
  }

  function timeConversionDerivedUnitsFromDays (days) {
    return timeConversionUnit(days / 7, "week", "weeks") + "; " +
      timeConversionUnit(days * 24, "hour", "hours") + "; " +
      timeConversionUnit(days * 1440, "minute", "minutes") + "; " +
      timeConversionUnit(days * 86400, "second", "seconds") + "."
  }

  function exactCalendarYearDays (startValue, years) {
    if (typeof startValue !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(startValue) ||
        !Number.isSafeInteger(years) || years < 0) return null
    var parts = startValue.split("-").map(Number)
    var year = parts[0], month = parts[1], day = parts[2]
    if (year < 1 || year + years > 9999) return null
    var start = new Date(0)
    start.setUTCHours(0, 0, 0, 0)
    start.setUTCFullYear(year, month - 1, day)
    if (start.getUTCFullYear() !== year || start.getUTCMonth() !== month - 1 ||
        start.getUTCDate() !== day) return null
    var end = new Date(start.getTime())
    end.setUTCFullYear(year + years)
    var days = Math.round((end.getTime() - start.getTime()) / 86400000)
    return { days: days, leapDays: days - years * 365, endDate: end.toISOString().slice(0, 10) }
  }

  function exactCalendarMonthDays (startValue, months) {
    if (typeof startValue !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(startValue) ||
        !Number.isSafeInteger(months) || months < 0) return null
    var parts = startValue.split("-").map(Number)
    var year = parts[0], month = parts[1], day = parts[2]
    if (year < 1 || year > 9999) return null
    var start = new Date(0)
    start.setUTCHours(0, 0, 0, 0)
    start.setUTCFullYear(year, month - 1, day)
    if (start.getUTCFullYear() !== year || start.getUTCMonth() !== month - 1 ||
        start.getUTCDate() !== day) return null
    var targetMonthIndex = year * 12 + (month - 1) + months
    var targetYear = Math.floor(targetMonthIndex / 12)
    var targetMonth = targetMonthIndex % 12
    if (targetYear > 9999) return null
    var lastDay = new Date(0)
    lastDay.setUTCHours(0, 0, 0, 0)
    lastDay.setUTCFullYear(targetYear, targetMonth + 1, 0)
    var targetDay = Math.min(day, lastDay.getUTCDate())
    var end = new Date(0)
    end.setUTCHours(0, 0, 0, 0)
    end.setUTCFullYear(targetYear, targetMonth, targetDay)
    var days = Math.round((end.getTime() - start.getTime()) / 86400000)
    return { days: days, endDate: end.toISOString().slice(0, 10) }
  }

  function exactCalendarAddDays (startValue, days) {
    if (typeof startValue !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(startValue) ||
        !Number.isSafeInteger(days) || days < 0) return null
    var parts = startValue.split("-").map(Number)
    var start = new Date(0)
    start.setUTCHours(0, 0, 0, 0)
    start.setUTCFullYear(parts[0], parts[1] - 1, parts[2])
    if (start.getUTCFullYear() !== parts[0] || start.getUTCMonth() !== parts[1] - 1 ||
        start.getUTCDate() !== parts[2]) return null
    var end = new Date(start.getTime())
    end.setUTCDate(end.getUTCDate() + days)
    if (end.getUTCFullYear() < 1 || end.getUTCFullYear() > 9999) return null
    return { days: days, endDate: end.toISOString().slice(0, 10) }
  }

  function initYearsDays () {
    var form = $("years-days-form")
    if (!form) return
    var direction = $("yd-direction")
    var method = $("yd-method")
    var calendarOption = $("yd-calendar-option")
    var valueLabel = $("yd-value-label")
    var valueInput = $("yd-value")
    var submitButton = $("yd-submit")
    var dateInput = $("yd-start-date")
    var dateFields = $("yd-exact-fields")
    function setDateVisibility () {
      var exact = direction.value === "years-to-days" && method.value === "calendar"
      dateFields.hidden = !exact
      dateInput.disabled = !exact
    }
    function setDirection () {
      var reverse = direction.value === "days-to-years"
      calendarOption.disabled = reverse
      if (reverse && method.value === "calendar") method.value = "365.2425"
      valueLabel.textContent = reverse ? "Number of days" : "Number of years"
      submitButton.textContent = reverse ? "Convert Days" : "Convert Years"
      setDateVisibility()
    }
    var today = new Date()
    dateInput.value = String(today.getFullYear()).padStart(4, "0") + "-" +
      String(today.getMonth() + 1).padStart(2, "0") + "-" +
      String(today.getDate()).padStart(2, "0")
    direction.addEventListener("change", setDirection)
    method.addEventListener("change", setDateVisibility)
    setDirection()
    form.addEventListener("submit", function (event) {
      event.preventDefault()
      var normalizedQuestion = normalizeYearsDaysQuestion(valueInput.value)
      if (normalizedQuestion === "365.2425") {
        say("yd-result", "365.2425 days is the Gregorian mean length of a year. It is an average that accounts for the 400-year leap-year cycle, not the exact length of every calendar year. Enter a duration with a unit to convert it.")
        return
      }
      if (/\b(?:formula|equation)\b/.test(normalizedQuestion) &&
          !/\d+(?:,\d{3})*(?:\.\d+)?/.test(normalizedQuestion)) {
        say("yd-result", "The conversion formula is days = years × selected days per year. Use 365 for a fixed-year estimate, 365.25 for a Julian average, 365.2425 for a Gregorian mean, or Exact calendar years with a start date for an actual anniversary span.")
        return
      }
      if (/\b(?:age|birthday|birth date|date of birth|dob|born|alive|old)\b/.test(normalizedQuestion)) {
        say("yd-result", "This is an age or birthday question. Use the Age Calculator with the actual date of birth; this duration converter cannot infer a birth date.")
        return
      }
      if (/\blight[- ]?years?\b/.test(normalizedQuestion)) {
        say("yd-result", "A light-year is a unit of distance, not a calendar year. This calculator only converts calendar durations.")
        return
      }
      if (/\b(?:how many|count|number of)\s+leap years?\b|\bleap years?\s+(?:in|within|over)\b/.test(normalizedQuestion)) {
        say("yd-result", "Counting leap years requires a defined start year and end year. This converter calculates duration days, not the number of leap-year occurrences.")
        return
      }
      if (/\b(?:business days?|working days?|weekdays?|holidays?)\b/.test(normalizedQuestion)) {
        say("yd-result", "Business-day and holiday counts need a date range plus weekend and holiday rules. This converter calculates elapsed calendar durations only.")
        return
      }
      if (/\b(?:excel|spreadsheet)\b/.test(normalizedQuestion)) {
        say("yd-result", "This is an Excel or spreadsheet-formula request, not only a numeric conversion. This calculator returns duration results, not spreadsheet formulas.")
        return
      }
      if (/\b(?:bc|bce|ad|ce)\b/.test(normalizedQuestion)) {
        say("yd-result", "BC, BCE, AD and CE are historical year-numbering systems. This calculator converts elapsed calendar durations, not historical year labels.")
        return
      }
      if (/\b(?:salary|payroll|zodiac|work years?)\b/.test(normalizedQuestion)) {
        say("yd-result", "This is a salary, work-year or zodiac query, not a calendar-duration conversion. Use the calculator designed for that specific task.")
        return
      }
      if (/[+*/×÷]/.test(normalizedQuestion) || /\b(?:plus|minus|times|divided by|multiplied by)\b/.test(normalizedQuestion)) {
        say("yd-result", "This input contains an arithmetic expression. Use the Standard Calculator or Query Calculator for expression evaluation; this page converts one duration at a time.")
        return
      }
      if (/\b(?:from today|from now|from date|to today|to date|between|since|ago|later|today|tomorrow|yesterday|until|after|before|prior to|date calculator|date addition|addition calculator|year month day)\b/.test(normalizedQuestion) ||
          /\b\d{4}\s+(?:to|se)\s+\d{4}\b/.test(normalizedQuestion) ||
          /\b\d{4}\s+سے\s+\d{4}\b/.test(valueInput.value)) {
        say("yd-result", "This asks for a date-based interval or a future/past date. Use the Date Difference Calculator with the actual calendar dates; a fixed-year conversion cannot determine an exact date span.")
        return
      }
      if (/\b(?:exact|exactly|calendar|leap year|leap days?|actual elapsed|anniversary)\b/.test(normalizedQuestion) && method.value !== "calendar") {
        say("yd-result", "An exact calendar-day answer depends on the start date and leap-day placement. Select Exact calendar years and enter or confirm the start date; the other methods are averages.")
        return
      }
      var otherTimeSource = normalizedQuestion.match(/(?:^|[^\w.])\d+(?:,\d{3})*(?:\.\d+)?\s*(weeks?|hours?|minutes?|seconds?)\b/)
      var beginsWithOtherTimeSource = /^(?:convert\s+)?(?:weeks?|hours?|minutes?|seconds?)\b/.test(normalizedQuestion)
      if (otherTimeSource || beginsWithOtherTimeSource) {
        say("yd-result", "This question starts with weeks, hours, minutes or seconds. Use the Query Calculator for these other source units; this page is focused on years, days and months.")
        return
      }
      if (/\bmonths?\b/.test(normalizedQuestion) &&
          (/(?:^|[^\w.])[-−]\s*\d/.test(normalizedQuestion) ||
           /\b(?:half|quarter|plus|minus|more|less|between|from|after|before|until|since|ago|later|today|tomorrow|yesterday)\b/.test(normalizedQuestion))) {
        say("yd-result", "This calculator converts one nonnegative duration at a time. Enter a positive or zero quantity with its unit; use the Date Difference Calculator for date-relative intervals or the Query Calculator for arithmetic expressions.")
        return
      }
      var sourceQuantityUnit = normalizedQuestion.match(/(?:^|[^\w.])(\d+(?:,\d{3})*(?:\.\d+)?)\s*(years?|days?)\b/)
      var hasMonthSource = /(?:^|[^\w.])\d+(?:,\d{3})*(?:\.\d+)?\s*months?\b/.test(normalizedQuestion)
      if (sourceQuantityUnit || hasMonthSource) {
        var inferredDirection = hasMonthSource
          ? "years-to-days"
          : sourceQuantityUnit && /^days?$/i.test(sourceQuantityUnit[2])
            ? "days-to-years" : "years-to-days"
        if (direction.value !== inferredDirection) {
          direction.value = inferredDirection
          setDirection()
        }
      }
      var asksForMonths = /\bmonths?\b/.test(normalizedQuestion)
      var asksForDaysInQuestion = /\bdays?\b/.test(normalizedQuestion)
      var asksForWeeks = /\bweeks?\b/.test(normalizedQuestion)
      var asksForHours = /\bhours?\b/.test(normalizedQuestion)
      var asksForSmallerUnits = /\b(?:minutes?|seconds?)\b/.test(normalizedQuestion)
      var hasAdditionalTimeTarget = asksForDaysInQuestion || asksForWeeks || asksForHours || asksForSmallerUnits
      var yearMultiSource = normalizedQuestion.match(/(?:^|[^\w.])(\d+(?:,\d{3})*(?:\.\d+)?)\s*years?\b/)
      if (yearMultiSource && (normalizedQuestion.match(/\d+(?:,\d{3})*(?:\.\d+)?/g) || []).length === 1 && asksForMonths && hasAdditionalTimeTarget) {
        var multiYearValue = timeConversionNumber(yearMultiSource[1].replace(/,/g, ""))
        if (multiYearValue === null) {
          say("yd-result", "Enter a nonnegative number of years from 0 to 1,000,000.")
          return
        }
        if (method.value === "calendar") {
          if (!Number.isSafeInteger(multiYearValue)) {
            say("yd-result", "Exact calendar mode requires a whole number of years. Choose an average method for fractional years.")
            return
          }
          var multiYearCalendar = exactCalendarYearDays(dateInput.value, multiYearValue)
          if (!multiYearCalendar) {
            say("yd-result", "Enter a valid start date and a duration that ends in Gregorian year 9999 or earlier.")
            return
          }
          say("yd-result", timeConversionUnit(multiYearValue, "calendar year", "calendar years") + " = " +
            timeConversionUnit(multiYearCalendar.days, "day", "days") + " and " +
            timeConversionUnit(multiYearValue * 12, "month", "months") + "; " +
            timeConversionDerivedUnitsFromDays(multiYearCalendar.days) + " Start: " + dateInput.value +
            ". End (exclusive): " + multiYearCalendar.endDate +
            ". Leap days included: " + multiYearCalendar.leapDays + ".")
          return
        }
        var multiYearFactor = Number(method.value)
        if ([365, 365.25, 365.2425].indexOf(multiYearFactor) === -1) {
          say("yd-result", "Choose a supported year-length method before converting this duration.")
          return
        }
        var multiYearDays = multiYearValue * multiYearFactor
        say("yd-result", timeConversionUnit(multiYearValue, "year", "years") + " = " +
          timeConversionUnit(multiYearDays, "day", "days") + " and " +
          timeConversionUnit(multiYearValue * 12, "month", "months") + "; " +
          timeConversionDerivedUnitsFromDays(multiYearDays) + " Uses " +
          multiYearFactor + " days per year. The month count uses 12 months per year.")
        return
      }
      var monthQuestion = normalizedQuestion.match(/^(?:how many )?(\d+(?:,\d{3})*(?:\.\d+)?)\s+years?\s+(?:in|to|into)\s+(?:how many )?months?$/) || normalizedQuestion.match(/^how many months? (?:are )?in (\d+(?:,\d{3})*(?:\.\d+)?)\s+years?$/)
      if (monthQuestion) {
        var yearQuantity = timeConversionNumber(monthQuestion[1].replace(/,/g, ""))
        if (yearQuantity === null) {
          say("yd-result", "Enter a nonnegative number of years from 0 to 1,000,000.")
          return
        }
        var monthTotal = yearQuantity * 12
        say("yd-result", timeConversionUnit(yearQuantity, "year", "years") + " = " +
          timeConversionUnit(monthTotal, "month", "months") + ". Uses the exact calendar-unit relationship of 12 months per year; this is a unit conversion, not a count of days.")
        return
      }
      // Parse month-only and compound durations before the years-only parser.
      // Never discard one component of a compound input.
      var durationNumbers = normalizedQuestion.match(/\d+(?:,\d{3})*(?:\.\d+)?/g) || []
      var compoundYearMonthDay = normalizedQuestion.match(/(?:^|[^\w.])(\d+(?:,\d{3})*(?:\.\d+)?)\s*years?\s*(?:and\s*)?(\d+(?:,\d{3})*(?:\.\d+)?)\s*months?\s*(?:and\s*)?(\d+(?:,\d{3})*(?:\.\d+)?)\s*days?\b/)
      var compoundMonthDay = normalizedQuestion.match(/(?:^|[^\w.])(\d+(?:,\d{3})*(?:\.\d+)?)\s*months?\s*(?:and\s*)?(\d+(?:,\d{3})*(?:\.\d+)?)\s*days?\b/)
      var reverseCompoundMonthDay = normalizedQuestion.match(/(?:^|[^\w.])(\d+(?:,\d{3})*(?:\.\d+)?)\s*days?\s*(?:and\s*)?(\d+(?:,\d{3})*(?:\.\d+)?)\s*months?\b/)
      if (!compoundMonthDay && reverseCompoundMonthDay) {
        compoundMonthDay = [reverseCompoundMonthDay[0], reverseCompoundMonthDay[2], reverseCompoundMonthDay[1]]
      }
      if (compoundYearMonthDay && durationNumbers.length === 3 && !hasDateRelativeIntent) {
        var threePartYears = timeConversionNumber(compoundYearMonthDay[1].replace(/,/g, ""))
        var threePartMonths = timeConversionNumber(compoundYearMonthDay[2].replace(/,/g, ""))
        var threePartDays = timeConversionNumber(compoundYearMonthDay[3].replace(/,/g, ""))
        if (threePartYears === null || threePartMonths === null || threePartDays === null) {
          say("yd-result", "Enter nonnegative years, months and days, each from 0 to 1,000,000.")
          return
        }
        var threePartTotalMonths = threePartYears * 12 + threePartMonths
        if (method.value === "calendar") {
          if (!Number.isSafeInteger(threePartTotalMonths) || !Number.isSafeInteger(threePartDays)) {
            say("yd-result", "Exact calendar mode requires whole years, months and days. Choose an average method for fractional durations.")
            return
          }
          var threePartCalendarMonths = exactCalendarMonthDays(dateInput.value, threePartTotalMonths)
          var threePartCalendarEnd = threePartCalendarMonths && exactCalendarAddDays(threePartCalendarMonths.endDate, threePartDays)
          if (!threePartCalendarMonths || !threePartCalendarEnd) {
            say("yd-result", "Enter a valid start date and a duration that ends in Gregorian year 9999 or earlier.")
            return
          }
          var threePartCalendarDays = threePartCalendarMonths.days + threePartDays
          say("yd-result", timeConversionUnit(threePartYears, "year", "years") + ", " +
            timeConversionUnit(threePartMonths, "month", "months") + " and " +
            timeConversionUnit(threePartDays, "day", "days") + " = " +
            timeConversionUnit(threePartCalendarDays, "calendar day", "calendar days") + "; " +
            timeConversionDerivedUnitsFromDays(threePartCalendarDays) + " Start: " +
            dateInput.value + ". End (exclusive): " + threePartCalendarEnd.endDate + ".")
          return
        }
        var threePartFactor = Number(method.value)
        if ([365, 365.25, 365.2425].indexOf(threePartFactor) === -1) {
          say("yd-result", "Choose a supported year-length method before converting this duration.")
          return
        }
        var threePartTotalDays = threePartTotalMonths * threePartFactor / 12 + threePartDays
        say("yd-result", timeConversionUnit(threePartYears, "year", "years") + ", " +
          timeConversionUnit(threePartMonths, "month", "months") + " and " +
          timeConversionUnit(threePartDays, "day", "days") + " = " +
          timeConversionUnit(threePartTotalDays, "day", "days") + "; equivalent to " +
          timeConversionUnit(threePartTotalDays / threePartFactor, "average year", "average years") + "; " +
          timeConversionDerivedUnitsFromDays(threePartTotalDays) + " Uses " +
          threePartFactor + " days per year and " +
          timeConversionFormat(threePartFactor / 12) + " average days per month.")
        return
      }
      if (compoundMonthDay && durationNumbers.length === 2 && !hasDateRelativeIntent) {
        var monthDayMonths = timeConversionNumber(compoundMonthDay[1].replace(/,/g, ""))
        var monthDayDays = timeConversionNumber(compoundMonthDay[2].replace(/,/g, ""))
        if (monthDayMonths === null || monthDayDays === null) {
          say("yd-result", "Enter nonnegative months and days, each from 0 to 1,000,000.")
          return
        }
        if (method.value === "calendar") {
          if (!Number.isSafeInteger(monthDayMonths) || !Number.isSafeInteger(monthDayDays)) {
            say("yd-result", "Exact calendar mode requires whole months and days. Choose an average method for fractional durations.")
            return
          }
          var monthDayCalendarMonths = exactCalendarMonthDays(dateInput.value, monthDayMonths)
          var monthDayCalendarEnd = monthDayCalendarMonths && exactCalendarAddDays(monthDayCalendarMonths.endDate, monthDayDays)
          if (!monthDayCalendarMonths || !monthDayCalendarEnd) {
            say("yd-result", "Enter a valid start date and a duration that ends in Gregorian year 9999 or earlier.")
            return
          }
          var monthDayCalendarTotal = monthDayCalendarMonths.days + monthDayDays
          say("yd-result", timeConversionUnit(monthDayMonths, "calendar month", "calendar months") + " and " +
            timeConversionUnit(monthDayDays, "day", "days") + " = " +
            timeConversionUnit(monthDayCalendarTotal, "calendar day", "calendar days") + "; " +
            timeConversionDerivedUnitsFromDays(monthDayCalendarTotal) + " Start: " +
            dateInput.value + ". End (exclusive): " + monthDayCalendarEnd.endDate + ".")
          return
        }
        var monthDayFactor = Number(method.value)
        if ([365, 365.25, 365.2425].indexOf(monthDayFactor) === -1) {
          say("yd-result", "Choose a supported year-length method before converting this duration.")
          return
        }
        var monthDayTotal = monthDayMonths * monthDayFactor / 12 + monthDayDays
        say("yd-result", timeConversionUnit(monthDayMonths, "month", "months") + " and " +
          timeConversionUnit(monthDayDays, "day", "days") + " = " +
          timeConversionUnit(monthDayTotal, "day", "days") + "; equivalent to " +
          timeConversionUnit(monthDayTotal / monthDayFactor, "average year", "average years") + "; " +
          timeConversionDerivedUnitsFromDays(monthDayTotal) + " Uses " +
          monthDayFactor + " days per year and " +
          timeConversionFormat(monthDayFactor / 12) + " average days per month. Calendar months vary, so this is an average estimate.")
        return
      }
      var compoundDuration = normalizedQuestion.match(/(?:^|[^\w.])(\d+(?:,\d{3})*(?:\.\d+)?)\s*years?\s*(?:and\s*)?(\d+(?:,\d{3})*(?:\.\d+)?)\s*months?\b/)
      var reverseCompoundDuration = normalizedQuestion.match(/(?:^|[^\w.])(\d+(?:,\d{3})*(?:\.\d+)?)\s*months?\s*(?:and\s*)?(\d+(?:,\d{3})*(?:\.\d+)?)\s*years?\b/)
      if (!compoundDuration && reverseCompoundDuration) {
        compoundDuration = [reverseCompoundDuration[0], reverseCompoundDuration[2], reverseCompoundDuration[1]]
      }
      var monthOnlyDuration = normalizedQuestion.match(/(?:^|[^\w.])(\d+(?:,\d{3})*(?:\.\d+)?)\s*months?\b/)
      var asksForDays = /\bdays?\b/.test(normalizedQuestion)
      var asksForYears = /\byears?\b/.test(normalizedQuestion) && !compoundDuration
      var hasDateRelativeIntent = /\b(?:from|starting|since|ago|later|today|tomorrow|yesterday|until|after|before)\b/.test(normalizedQuestion)
      if (compoundDuration && durationNumbers.length === 2 && !hasDateRelativeIntent) {
        var compoundYearValue = timeConversionNumber(compoundDuration[1].replace(/,/g, ""))
        var compoundMonthValue = timeConversionNumber(compoundDuration[2].replace(/,/g, ""))
        if (compoundYearValue === null || compoundMonthValue === null) {
          say("yd-result", "Enter nonnegative years and months, each from 0 to 1,000,000.")
          return
        }
        var compoundTotalMonths = compoundYearValue * 12 + compoundMonthValue
        if (method.value === "calendar") {
          if (!Number.isSafeInteger(compoundTotalMonths)) {
            say("yd-result", "Exact calendar mode requires a whole number of months. Choose an average method for fractional durations.")
            return
          }
          var compoundCalendar = exactCalendarMonthDays(dateInput.value, compoundTotalMonths)
          if (!compoundCalendar) {
            say("yd-result", "Enter a valid start date and a duration that ends in Gregorian year 9999 or earlier.")
            return
          }
          say("yd-result", timeConversionUnit(compoundTotalMonths, "calendar month", "calendar months") + " = " +
            timeConversionUnit(compoundCalendar.days, "day", "days") + "; equivalent to " +
            timeConversionUnit(compoundYearValue, "year", "years") + " and " +
            timeConversionUnit(compoundMonthValue, "month", "months") + "; " +
            timeConversionDerivedUnitsFromDays(compoundCalendar.days) + " Start: " + dateInput.value +
            ". End (exclusive): " + compoundCalendar.endDate +
            ". If the target month is shorter, the date is clipped to that month's final day.")
          return
        }
        var compoundFactor = Number(method.value)
        if ([365, 365.25, 365.2425].indexOf(compoundFactor) === -1) {
          say("yd-result", "Choose a supported year-length method before converting this duration.")
          return
        }
        var compoundDays = compoundTotalMonths * compoundFactor / 12
        say("yd-result", timeConversionUnit(compoundYearValue, "year", "years") + " and " +
          timeConversionUnit(compoundMonthValue, "month", "months") + " = " +
          timeConversionUnit(compoundDays, "day", "days") + "; equivalent to " +
          timeConversionUnit(compoundTotalMonths, "month", "months") + " or " +
          timeConversionUnit(compoundTotalMonths / 12, "average year", "average years") + "; " +
          timeConversionDerivedUnitsFromDays(compoundDays) + " Uses " + compoundFactor +
          " days per year (" + timeConversionFormat(compoundFactor / 12) +
          " average days per month). Calendar months vary, so this is an average estimate.")
        return
      }
      if (monthOnlyDuration && durationNumbers.length === 1 && !hasDateRelativeIntent) {
        var monthValue = timeConversionNumber(monthOnlyDuration[1].replace(/,/g, ""))
        if (monthValue === null) {
          say("yd-result", "Enter a nonnegative number of months from 0 to 1,000,000.")
          return
        }
        if (asksForYears && hasAdditionalTimeTarget) {
          if (method.value === "calendar") {
            if (!Number.isSafeInteger(monthValue)) {
              say("yd-result", "Exact calendar mode requires a whole number of months. Choose an average method for fractional durations.")
              return
            }
            var monthCalendarMulti = exactCalendarMonthDays(dateInput.value, monthValue)
            if (!monthCalendarMulti) {
              say("yd-result", "Enter a valid start date and a duration that ends in Gregorian year 9999 or earlier.")
              return
            }
            say("yd-result", timeConversionUnit(monthValue, "calendar month", "calendar months") + " = " +
              timeConversionUnit(monthCalendarMulti.days, "day", "days") + " and " +
              timeConversionUnit(monthValue / 12, "year", "years") + "; " +
              timeConversionDerivedUnitsFromDays(monthCalendarMulti.days) + " Start: " + dateInput.value +
              ". End (exclusive): " + monthCalendarMulti.endDate +
              ". If the target month is shorter, the date is clipped to that month's final day.")
            return
          }
          var monthMultiFactor = Number(method.value)
          if ([365, 365.25, 365.2425].indexOf(monthMultiFactor) === -1) {
            say("yd-result", "Choose a supported year-length method before converting this duration.")
            return
          }
          var monthMultiDays = monthValue * monthMultiFactor / 12
          say("yd-result", timeConversionUnit(monthValue, "month", "months") + " = " +
            timeConversionUnit(monthValue / 12, "year", "years") + " and " +
            timeConversionUnit(monthMultiDays, "day", "days") + "; " +
            timeConversionDerivedUnitsFromDays(monthMultiDays) + " Uses " +
            monthMultiFactor + " days per year (" +
            timeConversionFormat(monthMultiFactor / 12) + " average days per month).")
          return
        }
        if (asksForYears && !asksForDays) {
          say("yd-result", timeConversionUnit(monthValue, "month", "months") + " = " +
            timeConversionUnit(monthValue / 12, "year", "years") + ". Uses the exact relationship of 12 months per year.")
          return
        }
        if (method.value === "calendar") {
          if (!Number.isSafeInteger(monthValue)) {
            say("yd-result", "Exact calendar mode requires a whole number of months. Choose an average method for fractional durations.")
            return
          }
          var monthCalendar = exactCalendarMonthDays(dateInput.value, monthValue)
          if (!monthCalendar) {
            say("yd-result", "Enter a valid start date and a duration that ends in Gregorian year 9999 or earlier.")
            return
          }
          say("yd-result", timeConversionUnit(monthValue, "calendar month", "calendar months") + " = " +
            timeConversionUnit(monthCalendar.days, "day", "days") + "; " +
            timeConversionDerivedUnitsFromDays(monthCalendar.days) + " Start: " + dateInput.value +
            ". End (exclusive): " + monthCalendar.endDate +
            ". If the target month is shorter, the date is clipped to that month's final day.")
          return
        }
        var monthFactor = Number(method.value)
        if ([365, 365.25, 365.2425].indexOf(monthFactor) === -1) {
          say("yd-result", "Choose a supported year-length method before converting months.")
          return
        }
        var monthDays = monthValue * monthFactor / 12
        var thirtyDayDays = monthValue * 30
        say("yd-result", timeConversionUnit(monthValue, "month", "months") + " = " +
          timeConversionUnit(monthDays, "day", "days") + "; " +
          timeConversionDerivedUnitsFromDays(monthDays) + " Uses " + monthFactor +
          " days per year (" + timeConversionFormat(monthFactor / 12) +
          " average days per month). A simplified 30-day-per-month estimate gives " +
          timeConversionUnit(thirtyDayDays, "day", "days") +
          ". Actual calendar months vary from 28 to 31 days; select Exact calendar years and enter a start date for a date-specific count.")
        return
      }
      if (/\bmonths?\b/.test(normalizedQuestion)) {
        say("yd-result", "I could not safely identify one unambiguous month duration. Enter one month quantity, or a clear combination such as 2 years and 10 months. For a date-relative question, provide the actual start date.")
        return
      }
      var value = parseTimeConversionInput(valueInput.value, direction.value)
      if (direction.value === "days-to-years") {
        var reverseFactor = Number(method.value)
        if (value === null || (reverseFactor !== 365 && reverseFactor !== 365.25 && reverseFactor !== 365.2425)) {
          say("yd-result", "Enter a number of days from 0 to 1,000,000 and choose a 365-day year, 365.25-day Julian average or Gregorian-average year. For a question, use one number and one days unit, e.g. How many years are in 1,825 days.")
          return
        }
        var decimalYears = value / reverseFactor
        var totalWholeMonths = Math.floor(decimalYears * 12 + 1e-10)
        var breakdownYears = Math.floor(totalWholeMonths / 12)
        var breakdownMonths = totalWholeMonths % 12
        var averageMonthDays = reverseFactor / 12
        var remainingDays = value - breakdownYears * reverseFactor - breakdownMonths * averageMonthDays
        if (remainingDays < 1e-10) remainingDays = 0
        var roundedRemainingDays = Math.round(remainingDays * 100) / 100
        say("yd-result", timeConversionUnit(value, "day", "days") + " = " +
          timeConversionUnit(decimalYears, "year", "years") + ". Method: " +
          reverseFactor + " days per year. Approximate breakdown: " +
          timeConversionUnit(breakdownYears, "year", "years") + ", " +
          timeConversionUnit(breakdownMonths, "month", "months") + " and " +
          timeConversionUnit(roundedRemainingDays, "day", "days") + " (average month: " + timeConversionFormat(averageMonthDays) +
          " days). Equivalent to " + timeConversionUnit(value / 7, "week", "weeks") + ", " +
          timeConversionUnit(value * 24, "hour", "hours") + ", " + timeConversionUnit(value * 1440, "minute", "minutes") +
          " and " + timeConversionUnit(value * 86400, "second", "seconds") +
          ". This is an estimate, not an exact calendar age. Exact calendar months require a start date.")
        return
      }
      if (method.value === "calendar") {
        if (value === null || !Number.isSafeInteger(value)) {
          say("yd-result", "Enter a whole number of years from 0 to 1,000,000 for exact calendar calculation.")
          return
        }
        var result = exactCalendarYearDays(dateInput.value, value)
        if (!result) {
          say("yd-result", "Enter a valid start date. The resulting calendar year must be 9999 or earlier.")
          return
        }
        var days = result.days
        say("yd-result", timeConversionUnit(value, "calendar year", "calendar years") + " = " +
          timeConversionUnit(days, "day", "days") + "; " +
          timeConversionUnit(Math.floor(days / 7), "week", "weeks") + " and " +
          timeConversionUnit(days % 7, "day", "days") + "; " +
          timeConversionUnit(days * 24, "hour", "hours") + "; " +
          timeConversionUnit(days * 1440, "minute", "minutes") + "; " +
          timeConversionUnit(days * 86400, "second", "seconds") + ". " +
          "Start: " + dateInput.value + ". End (exclusive): " + result.endDate +
          ". Leap days included: " + result.leapDays +
          ". For a February 29 start, a non-leap anniversary uses March 1.")
        return
      }
      var factor = Number(method.value)
      if (value === null || (factor !== 365 && factor !== 365.25 && factor !== 365.2425)) {
        say("yd-result", "Enter a number from 0 to 1,000,000 and choose a conversion method. For a question, use one number and one years unit, e.g. How many days are in 5 years.")
        return
      }
      var days = value * factor
      var readableResult = timeConversionUnit(days, "day", "days") + " for " +
        timeConversionUnit(value, "year", "years") +
        " (" + factor + "-day year)."
      say("yd-result", readableResult + " " +
        timeConversionDerivedUnitsFromDays(days) + " " +
        "Conversion method: " + factor + " days per year.")
    })
  }

  function initQueryTime () {
    var form = $("query-time-form")
    if (!form) return
    var factors = { year: 365.2425 * 86400, month: (365.2425 / 12) * 86400, day: 86400, week: 604800,
      hour: 3600, minute: 60, second: 1 }
    var aliases = { years: "year", year: "year", saal: "year", sal: "year", jaar: "year", jaren: "year",
      months: "month", month: "month", mahine: "month", mahinay: "month", mahina: "month", maheene: "month",
      days: "day", day: "day", din: "day", dag: "day", dagen: "day",
      weeks: "week", week: "week", haftay: "week", hafta: "week",
      hours: "hour", hour: "hour", ghantay: "hour", ghanta: "hour",
      minutes: "minute", minute: "minute", min: "minute",
      seconds: "second", second: "second", sec: "second" }
    function calculateQuery (event) {
      event.preventDefault()
      var question = $("qt-question").value.toLowerCase().trim()
      // Normalize Arabic-Indic and Devanagari digits, punctuation, and common
      // arithmetic verbs in the six published site languages.
      var digitSets = ["٠١٢٣٤٥٦٧٨٩", "۰۱۲۳۴۵۶۷۸۹", "०१२३४५६७८९"]
      question = Array.from(question).map(function (c) {
        for (var ds = 0; ds < digitSets.length; ds++) {
          var pos = digitSets[ds].indexOf(c)
          if (pos !== -1) return String(pos)
        }
        return c
      }).join("").replace(/[٫]/g, ".").replace(/[،]/g, ",")
      var multilingualTerms = [
        [/باقی|باقي|بچے|بچ گئے|بچیں|कितने बचे|कितना बचा|quedan|reste|remaining/g, " remaining "],
        [/تقسیم|توزيع|وزعت|موزعة|بانٹ|بانٹ دیے|वितरित|बाँट|बांट|distribuidos|distribué|distribués|répartis/g, " distributed "],
        [/چوری|چورى|سرقت|سرقة|चोरी|robados|robado|volés|volé|سرق|مسروق/g, " stolen "],
        [/خراب|खराब|perdidos|perdu|perdus|تلف|ضائع/g, " spoiled "],
        [/گئے|گیا|गए|गया/g, " "],
        [/جمع|जोड़|जोड़|más|mas|plus|ajouté|ajoutés|اضافہ|إضافة/g, " plus "],
        [/منفی|घटा|घटाए|menos|moins|طرح|ناقص/g, " minus "],
        [/سال|साल|वर्ष|años|año|ans|années|سنوات|سنة/g, " year "],
        [/مہینے|مہینہ|مہینوں|महीने|महीना|माह|meses|mes|mois|أشهر|شهر|mahine|mahinay|mahina|maheene/g, " month "],
        [/دن|दिन|días|día|jours|jour|أيام|يوم/g, " day "],
        [/ہفتے|ہفتہ|सप्ताह|semanas|semana|semaines|semaine|أسابيع|أسبوع/g, " week "],
        [/گھنٹے|گھنٹہ|घंटे|घंटा|horas|hora|heures|heure|ساعات|ساعة/g, " hour "],
        [/منٹ|मिनट|minutos|minuto|minutes|دقائق|دقيقة/g, " minute "],
        [/سیکنڈ|सेकंड|segundos|segundo|secondes|ثواني|ثانية/g, " second "]
      ]

      multilingualTerms.forEach(function (item) { question = question.replace(item[0], item[1]) })
      // Normalize explicit thousands notation in natural-language numeric input:
      // "14 thousand", "21k" and "1.3k" all represent numeric quantities.
      question = question.replace(/\b(\d+(?:\.\d+)?)\s*(?:thousand|k)\b/gi, function (match, amount) {
        return String(Number(amount) * 1000)
      })
      // Resolve fractional "and a half" wording before number-word parsing.
      // Otherwise the article "a" can be consumed as the number one.
      var fractionalNumberWords = {
        one:1, two:2, three:3, four:4, five:5, six:6,
        seven:7, eight:8, nine:9, ten:10, eleven:11, twelve:12
      }
      question = question.replace(/\b(\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\s+and\s+a\s+half(?=\s+(?:years?|months?|weeks?|days?)\b)/gi,
        function (match, amount) {
          var value = /^\d/.test(amount) ? Number(amount) : fractionalNumberWords[amount.toLowerCase()]
          return String(value + 0.5)
        })
      // Accept spoken cardinal numbers as well as numeric digits. Keep this
      // deterministic and dependency-free so the query tool works offline.
      var spokenNumberWords = {
        zero:0, oh:0, one:1, a:1, an:1, two:2, three:3, four:4, five:5, six:6,
        seven:7, eight:8, nine:9, ten:10, eleven:11, twelve:12, thirteen:13,
        fourteen:14, fifteen:15, sixteen:16, seventeen:17, eighteen:18, nineteen:19,
        twenty:20, thirty:30, forty:40, fourty:40, fifty:50, sixty:60,
        seventy:70, eighty:80, ninety:90,
        aik:1, ek:1, aikah:1, do:2, teen:3, tin:3, char:4, chaar:4, paanch:5,
        panch:5, cheh:6, chhay:6, saat:7, sat:7, aath:8, ath:8, nau:9,
        das:10, gyarah:11, barah:12, bara:12, terah:13, chaudah:14,
        pandrah:15, solah:16, satrah:17, atharah:18, unnees:19, bees:20,
        tees:30, chalees:40, chalis:40, pachaas:50, pachhas:50, pachis:25, pachees:25, saath:60,
        sattar:70, assi:80, nabbe:90,
        एक:1, दो:2, तीन:3, चार:4, पाँच:5, पांच:5, छह:6, छः:6, सात:7, आठ:8, नौ:9,
        दस:10, ग्यारह:11, बारह:12, तेरह:13, चौदह:14, पंद्रह:15, सोलह:16,
        सत्रह:17, अठारह:18, उन्नीस:19, बीस:20, तीस:30, चालीस:40, पचास:50,
        पच्चीस:25, साठ:60, सत्तर:70, अस्सी:80, नब्बे:90,
        ایک:1, دو:2, تین:3, چار:4, پانچ:5, چھ:6, سات:7, آٹھ:8, نو:9,
        دس:10, گیارہ:11, بارہ:12, تیرہ:13, چودہ:14, پندرہ:15, سولہ:16,
        سترہ:17, اٹھارہ:18, انیس:19, بیس:20, تیس:30, چالیس:40, پچاس:50,
        پچیس:25, ساٹھ:60, ستر:70, اسی:80, نوے:90
      }
      function spokenNumberValue (words) {
        var total = 0
        var group = 0
        var lastWasNumber = false
        for (var wi = 0; wi < words.length; wi++) {
          var word = words[wi]
          if (word === "and" || word === "و" || word === "اور") continue
          if (Object.prototype.hasOwnProperty.call(spokenNumberWords, word)) {
            var n = spokenNumberWords[word]
            group += n
            lastWasNumber = true
          } else if (word === "hundred" || word === "سو" || word === "सौ") {
            group = (group || 1) * 100
            lastWasNumber = true
          } else if (word === "thousand" || word === "ہزار") {
            total += (group || 1) * 1000
            group = 0
            lastWasNumber = true
          } else {
            return null
          }
        }
        return lastWasNumber ? total + group : null
      }
      var spokenAlternatives = Object.keys(spokenNumberWords).concat(["hundred", "thousand", "and", "ہزار", "سو", "सौ"])
        .sort(function (a, b) { return b.length - a.length })
      var spokenPattern = new RegExp("(^|[^\\p{L}])((?:" + spokenAlternatives.join("|") +
        ")(?:[\\s-]+(?:" + spokenAlternatives.join("|") + "))*)(?=$|[^\\p{L}])", "giu")
      question = question.replace(spokenPattern, function (match, before, phrase) {
        var value = spokenNumberValue(phrase.toLowerCase().split(/[\s-]+/))
        return before + (value === null ? phrase : String(value))
      })
      // Normalize comma- and space-grouped thousands before extracting quantities.
      // This supports grouped numeric input such as "1 125 days to years" and "36 500 days".
      question = question.replace(/(?<=\d),(?=\d{3}(?:\D|$))/g, "")
        .replace(/(?<=\d)\s+(?=\d{3}(?:\D|$))/g, "")


      // Calendar-date questions take priority over generic time-unit conversions.
      // Dates are interpreted as DD-MM-YYYY, DD/MM/YYYY or ISO YYYY-MM-DD.
      var dateMatch = question.match(/(?:^|[^0-9])([0-9]{1,4})[-/]([0-9]{1,2})[-/]([0-9]{1,4})(?![0-9])/)
      var namedMonths = { january: 1, jan: 1, february: 2, feb: 2,
        march: 3, mar: 3, april: 4, apr: 4, may: 5, june: 6, jun: 6,
        july: 7, jul: 7, august: 8, aug: 8, september: 9, sep: 9,
        october: 10, oct: 10, november: 11, nov: 11, december: 12, dec: 12 }
      var namedDate = question.match(/(?:^|[^0-9])([0-9]{1,2})[ ,.-]+(january|jan|february|feb|march|mar|april|apr|may|june|jun|july|jul|august|aug|september|sep|october|oct|november|nov|december|dec)[ ,.-]+([0-9]{4})(?![0-9])/)
      if (!dateMatch && namedDate) dateMatch = [namedDate[0], namedDate[1], String(namedMonths[namedDate[2]]), namedDate[3]]
      var pakistanIndependenceQuestion = /(?:pakistan|پاکستان)/.test(question) &&
        /(?:independence|independent|azadi|azaadi|آزادی|آزادي)/.test(question)
      if (!dateMatch && pakistanIndependenceQuestion) {
        var asksSinceIndependence = /(?:since|ago|days|years|months|kitne|kitna|guzar|guzaar|how many)/.test(question)
        if (asksSinceIndependence) {
          dateMatch = ["14-08-1947", "14", "8", "1947"]
        } else {
          say("qt-result", "Pakistan's Independence Day is 14 August 1947.")
          return
        }
      }
      var leapBirthday = /(?:29[ -]?(?:feb|february)|(?:feb|february)[ -]?29|29[ -]?(?:farwari|februari))/.test(question)
      var birthdayCountQuestion = /(?:birthday|birthdays|saalgirah|salgirah|bar|baar|times|kitni dafa)/.test(question)
      if (leapBirthday && dateMatch) {
        // dateMatch is normalized to [full match, first, second, third].
        // Named dates are normalized to DD-MM-YYYY, while ISO dates remain YYYY-MM-DD.
        var febDate = dateMatch[1].length === 4
          ? Number(dateMatch[2]) === 2 && Number(dateMatch[3]) === 29
          : Number(dateMatch[1]) === 29 && Number(dateMatch[2]) === 2
        if (!febDate) {
          say("qt-result", "Your question mentions 29 February but the supplied date is different. Please confirm the correct date of birth, for example 29-02-1984 or 29-07-1984.")
          return
        }
      }
      if (leapBirthday && !dateMatch) {
        say("qt-result", "For a 29 February birthday, please include the birth year, for example 29-02-1984. The date appears only in leap years, but age increases every year.")
        return
      }
      if (dateMatch) {
        var first = Number(dateMatch[1])
        var second = Number(dateMatch[2])
        var third = Number(dateMatch[3])
        var year = dateMatch[1].length === 4 ? first : third
        var month = second
        var day = dateMatch[1].length === 4 ? third : first
        var max = new Date(Date.UTC(year, month, 0)).getUTCDate()
        if (year < 100 || year > 9999 || month < 1 || month > 12 || day < 1 || day > max) {
          say("qt-result", "Invalid birth date. Use DD-MM-YYYY, for example 29-07-1984.")
          return
        }
        var now = new Date()
        var todayUtc = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate())
        var birthUtc = Date.UTC(year, month - 1, day)
        if (birthUtc > todayUtc) {
          say("qt-result", "Birth date cannot be in the future.")
          return
        }
        if (birthdayCountQuestion) {
          var completed = now.getFullYear() - year
          if (now.getMonth() + 1 < month || (now.getMonth() + 1 === month && now.getDate() < day)) completed--
          var count = 0
          if (month === 2 && day === 29) {
            for (var cy = year + 1; cy <= now.getFullYear(); cy++) {
              if ((cy % 4 === 0 && (cy % 100 !== 0 || cy % 400 === 0)) &&
                  (cy < now.getFullYear() || now.getMonth() + 1 > 2 ||
                   (now.getMonth() + 1 === 2 && now.getDate() >= 29))) count++
            }
            say("qt-result", "Age: " + completed + " completed years. Actual 29 February dates after birth: " + count +
              ". These are different counts. In non-leap years 29 February does not occur.")
          } else {
            say("qt-result", "Completed birthdays since birth: " + completed +
              ". Birth date: " + String(day).padStart(2, "0") + "-" +
              String(month).padStart(2, "0") + "-" + year + ".")
          }
          return
        }
        var totalDays = Math.round((todayUtc - birthUtc) / 86400000)
        var totalWeeks = Math.floor(totalDays / 7)
        var remainingDays = totalDays % 7
        var ageYears = now.getFullYear() - year
        if (now.getMonth() + 1 < month || (now.getMonth() + 1 === month && now.getDate() < day)) ageYears--
        var completedMonths = (now.getFullYear() - year) * 12 + (now.getMonth() + 1 - month)
        function monthAnniversary (count) {
          var index = month - 1 + count
          var y = year + Math.floor(index / 12)
          var m = ((index % 12) + 12) % 12
          return Date.UTC(y, m, Math.min(day, new Date(Date.UTC(y, m + 1, 0)).getUTCDate()))
        }
        if (monthAnniversary(completedMonths) > todayUtc) completedMonths--
        var calendarYears = Math.floor(completedMonths / 12)
        var calendarMonths = completedMonths % 12
        var calendarDays = Math.round((todayUtc - monthAnniversary(completedMonths)) / 86400000)
        var todayText = String(now.getDate()).padStart(2, "0") + "-" +
          String(now.getMonth() + 1).padStart(2, "0") + "-" + now.getFullYear()
        var eventIsBirth = /(^|[^a-z])(birth|born|dob|paida|birthday)([^a-z]|$)/.test(question)
        var eventIsPakistanIndependence = pakistanIndependenceQuestion
        var subject = /(?:pakistan|پاکستان)/.test(question) ? "Pakistan" : "The subject"
        var prefix = eventIsBirth ? "Birth date: " : eventIsPakistanIndependence ? "Independence date: " : "Start date: "
        var elapsedLabel = eventIsBirth ? " old" : " elapsed"
        say("qt-result", prefix + String(day).padStart(2, "0") + "-" +
          String(month).padStart(2, "0") + "-" + year +
          ". As of " + todayText + ": " + timeConversionFormat(totalDays) +
          " days" + elapsedLabel + " for " + subject + " (" + calendarYears + " years, " + calendarMonths + " months, " + calendarDays + " days; " + completedMonths + " completed months and " + calendarDays + " days; " +
          timeConversionFormat(totalWeeks) + " full weeks and " +
          remainingDays + " days). Exact Gregorian calendar days.")
        return
      }
      // Recover common conversational age questions before generic conversion parsing.
      // Never invent the second person's age when a comparison is incomplete.
      var ageIntent = /(?:\bage\b|ages|umar|عمر|उम्र|\byears?\s+old\b)/.test(question)
      var brotherIntent = /(?:brother|bhai|بھائی|भाई)/.test(question)
      var selfAgeIntent = /(?:my age|meri age|mery age|mera age|meri umar|mery umar|myself|i am|i'm|and i|aor meri|aur meri|اور میری|اور میری عمر|میری عمر)/.test(question)
      if (ageIntent && brotherIntent) {
        var ageValues = (question.match(/(?:[0-9]+(?:[.][0-9]+)?|[.][0-9]+)/g) || []).map(Number)
        if (ageValues.length >= 2 && ageValues.every(function (n) { return Number.isFinite(n) && n >= 0 && n <= 130 })) {
          var firstAge = ageValues[0]
          var secondAge = ageValues[1]
          var difference = Math.abs(firstAge - secondAge)
          say("qt-result", "Age difference = " + timeConversionFormat(difference) +
            " years. The two ages provided are " + timeConversionFormat(firstAge) +
            " and " + timeConversionFormat(secondAge) + " years.")
          return
        }
        if (ageValues.length === 1 && selfAgeIntent) {
          say("qt-result", "Your brother is " + timeConversionFormat(ageValues[0]) +
            " years old. What is your age? I need it to calculate the age difference.")
          return
        }
        if (ageValues.length === 1) {
          say("qt-result", "Your brother is " + timeConversionFormat(ageValues[0]) +
            " years old. Are you asking for the age difference? If so, please provide your age.")
          return
        }
      }

      // Gracefully handle unfinished conversion requests instead of a generic error.
      var partialNumbers = question.match(/(?:[0-9]+(?:[.][0-9]+)?|[.][0-9]+)/g) || []
      var partialTokens = question.match(/[a-z]+/g) || []
      var partialUnits = partialTokens.filter(function (word) { return !!aliases[word] })
      // A bare numeric value is valid input, but it does not identify an
      // operation or unit. Acknowledge it and ask for the missing context
      // rather than returning the generic unsupported-question message or
      // guessing what the user intended.
      if (partialNumbers.length === 1 && partialUnits.length === 0 &&
          /^[0-9]+(?:[.][0-9]+)?$/.test(question)) {
        var bareValue = timeConversionNumber(partialNumbers[0])
        if (bareValue === null) {
          say("qt-result", "Enter a nonnegative number up to 1,000,000.")
        } else {
          say("qt-result", "You entered " + timeConversionFormat(bareValue) +
            ". Please add a time unit or an operation so I can calculate an answer.")
        }
        return
      }
      // A quantity plus its unit is meaningful input, but a conversion target
      // is still required. Never infer the requested target unit.
      if (partialNumbers.length === 1 && partialUnits.length === 1 &&
          !/(?:\bin\b|\bto\b|\binto\b|\bconvert\b|\bhow many\b|\bkitne\b|\bkitna\b)/.test(question)) {
        var quantityValue = timeConversionNumber(partialNumbers[0])
        if (quantityValue === null) {
          say("qt-result", "Enter a nonnegative number up to 1,000,000.")
        } else {
          var quantityUnit = aliases[partialUnits[0]]
          say("qt-result", "You entered " + timeConversionFormat(quantityValue) + " " +
            quantityUnit + (quantityValue === 1 ? "" : "s") +
            ". Which unit should I convert it into?")
        }
        return
      }
      if (partialNumbers.length === 1 && partialUnits.length === 1 &&
          /(?:\bin\b|\bto\b|\binto\b|\bconvert\b|\bhow many\b|\bkitne\b|\bkitna\b)/.test(question)) {
        var partialValue = timeConversionNumber(partialNumbers[0])
        var partialSource = aliases[partialUnits[0]]
        if (partialValue !== null && /(?:\bto\s*$|\binto\s*$|\bin\s*$)/.test(question)) {
          say("qt-result", "Which unit do you want to convert " + timeConversionFormat(partialValue) +
            " " + partialSource + (partialValue === 1 ? "" : "s") + " into?")
          return
        }
      }
      if (partialNumbers.length === 1 && partialUnits.length === 1 &&
          /(?:\bin\s+[0-9]+(?:[.][0-9]+)?\s*$|\bto\s+[0-9]+(?:[.][0-9]+)?\s*$)/.test(question)) {
        say("qt-result", "Which time unit is the quantity " + partialNumbers[0] +
          " measured in? For example, years, months, weeks or days.")
        return
      }
      if (partialNumbers.length === 1 && partialUnits.length === 0 &&
          /(?:\bhow many\b|\btotal\b|\bin\b|\bto\b|\bconvert\b|\bkitne\b|\bkitna\b)/.test(question)) {
        say("qt-result", "Which time unit is the quantity " + partialNumbers[0] + " measured in?")
        return
      }

      // Month-to-years-and-days keeps the clear calendar-style year/month split.
      // Other requested units are calculated from the unrounded Gregorian mean.
      // Exact calendar days still require a starting date.
      var monthAndYearsDays = question.match(/(?:^|\s)([0-9]+(?:[.][0-9]+)?|[.][0-9]+)\s+months?\b.*\byears?\b.*\bdays?\b/)
      if (monthAndYearsDays) {
        var monthValue = timeConversionNumber(monthAndYearsDays[1])
        if (monthValue === null) {
          say("qt-result", "Enter a nonnegative number of months up to 1,000,000.")
          return
        }
        var wholeYears = Math.floor(monthValue / 12)
        var remainingMonths = monthValue - wholeYears * 12
        var averageDays = monthValue * 365.2425 / 12
        var approximateDays = Math.round(averageDays * 100) / 100
        var monthBreakdown = wholeYears + " year" + (wholeYears === 1 ? "" : "s") +
          " and " + timeConversionFormat(remainingMonths) + " month" + (remainingMonths === 1 ? "" : "s")
        var monthAnswerParts = [monthBreakdown, timeConversionFormat(approximateDays) + " days"]
        if (/\bhours?\b/.test(question)) {
          monthAnswerParts.push(timeConversionFormat(Math.round(averageDays * 24 * 100) / 100) + " hours")
        }
        if (/\bminutes?\b/.test(question)) {
          monthAnswerParts.push(timeConversionFormat(Math.round(averageDays * 1440 * 100) / 100) + " minutes")
        }
        if (/\bseconds?\b/.test(question)) {
          monthAnswerParts.push(timeConversionFormat(Math.round(averageDays * 86400 * 100) / 100) + " seconds")
        }
        say("qt-result", timeConversionFormat(monthValue) + " months = " +
          monthAnswerParts.join("; ") +
          ". Uses the Gregorian average of 365.2425 days per year (30.436875 days per month). " +
          "Exact calendar days and hours depend on the starting date.")
        return
      }

      // Roman Urdu and English everyday arithmetic, evaluated left-to-right
      // only when each quantity's operation is explicit or contextually clear.
      var everydayNumbers = Array.from(question.matchAll(/(?:[0-9]+(?:[.][0-9]+)?|[.][0-9]+)/g))
      var hasEverydayWords = /(?:^|[^a-z])(?:pass|pas|have|had|bant|baant|diye|dia|diya|kharab|bach|bache|bachy|baqi|baki|remaining|left|gave|given|lost|spoiled|added|plus|minus|more|total|sum|spent|sold|used|kharch|aur|mazeed|distribut|chori|stolen|stole|theft|spoiled)(?:[^a-z]|$)/.test(question)
      if (hasEverydayWords && everydayNumbers.length >= 2 && everydayNumbers.length <= 20) {
        var arithmetic = Number(everydayNumbers[0][0])
        var validArithmetic = Number.isFinite(arithmetic) && arithmetic <= 1000000000000
        var arithmeticSteps = [timeConversionFormat(arithmetic)]
        for (var ai = 1; ai < everydayNumbers.length && validArithmetic; ai++) {
          var before = question.slice(everydayNumbers[ai - 1].index + everydayNumbers[ai - 1][0].length, everydayNumbers[ai].index)
          var after = question.slice(everydayNumbers[ai].index + everydayNumbers[ai][0].length, ai + 1 < everydayNumbers.length ? everydayNumbers[ai + 1].index : question.length)
          var subtract = /(?:bant|baant|diye|dia|diya|kharab|lost|gave|given|spoiled|spent|sold|used|kharch|minus|nikal|kam|distribut|chori|stolen|stole|theft)/.test(after)
          var add = /(?:added|plus|aur|mazeed|more|mila|milay|jama)/.test(after)
          if (!subtract && !add) {
            subtract = /(?:minus|subtract|less)/.test(before)
            add = /(?:plus|add)/.test(before)
          }
          if (subtract === add) { validArithmetic = false; break }
          var amount = Number(everydayNumbers[ai][0])
          if (!Number.isFinite(amount) || amount > 1000000000000) { validArithmetic = false; break }
          arithmetic = subtract ? arithmetic - amount : arithmetic + amount
          arithmeticSteps.push((subtract ? " - " : " + ") + timeConversionFormat(amount))
        }
        if (validArithmetic && Number.isFinite(arithmetic)) {
          say("qt-result", arithmeticSteps.join("") + " = " + timeConversionFormat(arithmetic) +
            ". Remaining answer: " + timeConversionFormat(arithmetic) + ".")
          return
        }
      }
      // Calendar-year questions use the Gregorian leap-year rule, not a fixed 365-day factor.
      var singleCalendarYear = question.match(/days?\s+in\s+(?:the\s+)?(?:year\s+)?(\d{4})/i)
      if (singleCalendarYear) {
        var calendarYear = Number(singleCalendarYear[1])
        var isLeapCalendarYear = calendarYear % 4 === 0 && (calendarYear % 100 !== 0 || calendarYear % 400 === 0)
        say("qt-result", calendarYear + (isLeapCalendarYear ? " is a leap year = 366 days." : " is not a leap year = 365 days."))
        return
      }
      var yearRange = question.match(/(\d+)\s+years?\s+(?:from|starting(?:\s+in)?)\s+(\d{4})(?:\s+(?:in\s+days?|to\s+days?))?/i)
      if (yearRange && /\bday(?:s)?\b/i.test(question)) {
        var yearCount = Number(yearRange[1])
        var firstYear = Number(yearRange[2])
        if (yearCount > 0 && yearCount <= 100000 && Number.isInteger(yearCount)) {
          var leapDays = 0
          for (var y = firstYear; y < firstYear + yearCount; y++) {
            if (y % 4 === 0 && (y % 100 !== 0 || y % 400 === 0)) leapDays++
          }
          say("qt-result", yearCount + " calendar years from 1 January " + firstYear + " = " +
            timeConversionFormat(yearCount * 365 + leapDays) + " days (" + leapDays +
            " leap day" + (leapDays === 1 ? "" : "s") + " counted).")
          return
        }
      }
      // Handle compound year-and-month durations as two source quantities.
      // These are average-duration conversions, not exact calendar intervals.
      var compoundDuration = question.match(/(\d+(?:\.\d+)?)\s+years?\s+and\s+(\d+(?:\.\d+)?)\s+months?/i)
      if (!compoundDuration) {
        var reverseCompound = question.match(/(\d+(?:\.\d+)?)\s+months?\s+and\s+(\d+(?:\.\d+)?)\s+years?/i)
        if (reverseCompound) compoundDuration = [reverseCompound[0], reverseCompound[2], reverseCompound[1]]
      }
      if (compoundDuration && /\bdays?\b/i.test(question)) {
        var compoundYears = Number(compoundDuration[1])
        var compoundMonths = Number(compoundDuration[2])
        if (Number.isFinite(compoundYears) && Number.isFinite(compoundMonths) &&
            compoundYears >= 0 && compoundMonths >= 0 &&
            compoundYears <= 1000000 && compoundMonths <= 12000000) {
          var compoundDays = Math.round((compoundYears * 365.2425 +
            compoundMonths * (365.2425 / 12)) * 100) / 100
          say("qt-result", timeConversionFormat(compoundYears) + " years and " +
            timeConversionFormat(compoundMonths) + " months ≈ " +
            timeConversionFormat(compoundDays) + " days. Uses the Gregorian average of " +
            "365.2425 days per year (30.436875 days per month); exact calendar totals depend on the dates.")
          return
        }
      }
      var numbers = question.match(/(?:[0-9]+(?:[.][0-9]+)?|[.][0-9]+)/g) || []
      var tokens = question.match(/[a-z]+/g) || []
      var units = tokens.filter(function (word) { return !!aliases[word] })
      // One quantity can request several output units (for example, 34 years in days, months and weeks).
      // The unit nearest the number is the source. If no source unit is supplied, ask instead of guessing.
      if (numbers.length === 1 && units.length >= 2) {
        var multiValue = timeConversionNumber(numbers[0])
        if (multiValue === null) {
          say("qt-result", "Enter a nonnegative number up to 1,000,000.")
          return
        }
        var multiMatches = Array.from(question.matchAll(/[a-z]+/g)).filter(function (match) {
          return !!aliases[match[0]]
        })
        var multiNumberIndex = question.indexOf(numbers[0])
        var afterQuantity = question.slice(multiNumberIndex + numbers[0].length).match(/^\s*([a-z]+)/)
        var multiSource = afterQuantity && aliases[afterQuantity[1]] ? aliases[afterQuantity[1]] : null
        var multiTargets = []
        multiMatches.forEach(function (match) {
          var unit = aliases[match[0]]
          if (unit !== multiSource && multiTargets.indexOf(unit) === -1) multiTargets.push(unit)
        })
        if (multiSource && multiTargets.length >= 2) {
          var multiBaseDays = multiValue
          if (multiSource === "year") multiBaseDays = multiValue * 365.2425
          else if (multiSource === "month") multiBaseDays = multiValue * (365.2425 / 12)
          else if (multiSource === "week") multiBaseDays = multiValue * 7
          else if (multiSource === "day") multiBaseDays = multiValue
          else if (multiSource === "hour") multiBaseDays = multiValue / 24
          else if (multiSource === "minute") multiBaseDays = multiValue / 1440
          else if (multiSource === "second") multiBaseDays = multiValue / 86400
          var multiFactors = { year: 365.2425, month: 365.2425 / 12, week: 7, day: 1,
            hour: 1 / 24, minute: 1 / 1440, second: 1 / 86400 }
          var multiLabels = { year: "years", month: "months", week: "weeks", day: "days",
            hour: "hours", minute: "minutes", second: "seconds" }
          var multiParts = []
          multiTargets.forEach(function (unit) {
            var amount = multiBaseDays / multiFactors[unit]
            var rounded = Math.round(amount * 100) / 100
            multiParts.push(timeConversionFormat(rounded) + " " + multiLabels[unit])
          })
          var locale = lang()
          var sourceUnitLabels = {
            ur: { year:"سال", month:"مہینے", week:"ہفتے", day:"دن", hour:"گھنٹے", minute:"منٹ", second:"سیکنڈ" },
            ar: { year:"سنوات", month:"أشهر", week:"أسابيع", day:"أيام", hour:"ساعات", minute:"دقائق", second:"ثوانٍ" },
            hi: { year:"वर्ष", month:"महीने", week:"सप्ताह", day:"दिन", hour:"घंटे", minute:"मिनट", second:"सेकंड" },
            es: { year:"años", month:"meses", week:"semanas", day:"días", hour:"horas", minute:"minutos", second:"segundos" },
            fr: { year:"ans", month:"mois", week:"semaines", day:"jours", hour:"heures", minute:"minutes", second:"secondes" }
          }
          var sourceLabel = sourceUnitLabels[locale] ? sourceUnitLabels[locale][multiSource] :
            multiSource + (multiValue === 1 ? "" : "s")
          var intro = {
            en: timeConversionFormat(multiValue) + " " + sourceLabel + " = ",
            ur: timeConversionFormat(multiValue) + " " + sourceLabel + " کے برابر ",
            ar: timeConversionFormat(multiValue) + " " + sourceLabel + " تساوي ",
            hi: timeConversionFormat(multiValue) + " " + sourceLabel + " = ",
            es: timeConversionFormat(multiValue) + " " + sourceLabel + " = ",
            fr: timeConversionFormat(multiValue) + " " + sourceLabel + " = "
          }
          var joiner = { en: "; ", ur: "؛ ", ar: "؛ ", hi: "؛ ", es: "; ", fr: "; " }
          var ending = {
            en: ". Uses the Gregorian average of 365.2425 days per year (30.436875 days per month). Exact calendar days depend on the starting date.",
            ur: "۔ گریگورین کیلنڈر کے اوسط 365.2425 دن فی سال کے مطابق۔ درست کیلنڈر دن آغاز کی تاریخ پر منحصر ہیں۔",
            ar: ". يستخدم متوسط التقويم الغريغوري البالغ 365.2425 يومًا في السنة. يعتمد العدد الدقيق للأيام على تاريخ البداية.",
            hi: "। ग्रेगोरियन कैलेंडर के औसत 365.2425 दिन प्रति वर्ष के आधार पर। सटीक कैलेंडर दिनों के लिए प्रारंभ तिथि आवश्यक है।",
            es: ". Usa el promedio gregoriano de 365,2425 días por año. Los días exactos dependen de la fecha inicial.",
            fr: ". Utilise la moyenne grégorienne de 365,2425 jours par an. Le nombre exact de jours dépend de la date de début."
          }
          var localizedUnits = {
            ur: { year:"سال", month:"مہینے", week:"ہفتے", day:"دن", hour:"گھنٹے", minute:"منٹ", second:"سیکنڈ" },
            ar: { year:"سنوات", month:"أشهر", week:"أسابيع", day:"أيام", hour:"ساعات", minute:"دقائق", second:"ثوانٍ" },
            hi: { year:"वर्ष", month:"महीने", week:"सप्ताह", day:"दिन", hour:"घंटे", minute:"मिनट", second:"सेकंड" },
            es: { year:"años", month:"meses", week:"semanas", day:"días", hour:"horas", minute:"minutos", second:"segundos" },
            fr: { year:"ans", month:"mois", week:"semaines", day:"jours", hour:"heures", minute:"minutes", second:"secondes" }
          }
          if (localizedUnits[locale]) {
            multiParts = multiTargets.map(function (unit) {
              var amount = Math.round((multiBaseDays / multiFactors[unit]) * 100) / 100
              return timeConversionFormat(amount) + " " + localizedUnits[locale][unit]
            })
          }
          say("qt-result", (intro[locale] || intro.en) + multiParts.join(joiner[locale] || joiner.en) +
            (ending[locale] || ending.en))
          return
        }
      }
      if (numbers.length === 1 && units.length >= 2 && !multiSource) {
        say("qt-result", "Which unit does " + numbers[0] +
          " refer to? Please specify years, months, weeks or days so I can calculate the requested conversions.")
        return
      }
      if (numbers.length !== 1 || units.length !== 2) {
        say("qt-result", "Please ask one supported time, date or arithmetic question, for example: 115 months in years and days, Pakistan independence date, or 80 years mein kitne din hote hain?")
        return
      }
      var value = timeConversionNumber(numbers[0])
      if (value === null) {
        say("qt-result", "Enter a nonnegative number up to 1,000,000.")
        return
      }
      // The source unit is the unit attached to the numeric quantity.
      // The target may appear earlier in natural questions ("days in 3 years").
      var numberIndex = question.indexOf(numbers[0])
      var unitMatches = Array.from(question.matchAll(/[a-z]+/g)).filter(function (match) {
        return !!aliases[match[0]]
      })
      var firstDistance = Math.abs(unitMatches[0].index - numberIndex)
      var secondDistance = Math.abs(unitMatches[1].index - numberIndex)
      if (firstDistance === secondDistance) {
        say("qt-result", "Please make the source quantity clear, for example: 3 years in days or 2,555 days in years.")
        return
      }
      var sourceIndex = firstDistance < secondDistance ? 0 : 1
      var source = aliases[unitMatches[sourceIndex][0]]
      var target = aliases[unitMatches[1 - sourceIndex][0]]
      if (source === "month" && target === "year") {
        var fullYears = Math.floor(value / 12)
        var leftoverMonths = value - fullYears * 12
        say("qt-result", timeConversionFormat(value) + " months = " +
          fullYears + " years and " + timeConversionFormat(leftoverMonths) +
          " months (" + timeConversionFormat(value / 12) + " years). Uses 12 months per year.")
        return
      }
      if (source === "year" && target === "month") {
        say("qt-result", timeConversionFormat(value) + " years = " +
          timeConversionFormat(value * 12) + " months. Uses 12 months per year.")
        return
      }
      if (source === "year" && target === "day") {
        var averageDays = Math.round(value * 365.2425 * 100) / 100
        say("qt-result", timeConversionFormat(value) + (value === 1 ? " year ≈ " : " years ≈ ") + timeConversionFormat(averageDays) +
          (averageDays === 1 ? " day. " : " days. ") + "Uses the Gregorian average of 365.2425 days per year. For an exact result, include a starting year or date so leap days can be counted.")
        return
      }
      if (source === "day" && target === "year") {
        var averageYears = Math.round(value / 365.2425 * 10000) / 10000
        say("qt-result", timeConversionFormat(value) + " days ≈ " + timeConversionFormat(averageYears) +
          " years. Uses the Gregorian average of 365.2425 days per year.")
        return
      }
      var result = value * factors[source] / factors[target]
      if (source === "month" || target === "month") {
        var averageResult = Math.round(result * 100) / 100
        var sourceLabel = source + (value === 1 ? "" : "s")
        var targetLabel = target + (averageResult === 1 ? "" : "s")
        say("qt-result", timeConversionFormat(value) + " " + sourceLabel +
          " ≈ " + timeConversionFormat(averageResult) + " " + targetLabel +
          ". Uses the Gregorian average of 365.2425 days per year (30.436875 days per month); exact calendar totals depend on the dates.")
        return
      }
      var sourceLabel = source + (value === 1 ? "" : "s")
      var targetLabel = target + (result === 1 ? "" : "s")
      var methodNote = source === "year" || target === "year"
        ? ". Uses the mean Gregorian year of 365.2425 days."
        : ". Uses fixed unit conversion factors."
      say("qt-result", timeConversionFormat(value) + " " + sourceLabel +
        " = " + timeConversionFormat(result) + " " + targetLabel + methodNote)
    }
    form.addEventListener("submit", calculateQuery)
    $("qt-question").addEventListener("change", calculateQuery)
    calculateQuery({ preventDefault: function () {} })
  }

  function initializeCalculators () {
    // Initialize the query answer independently before any other calculator.
    initResultSharing()
    try { initQueryTime() } catch (err) {
      say("qt-result", "Calculation failed to start. Please refresh this page.")
      if (typeof console !== "undefined") console.error("Query Calculator:", err)
    }
    var initializers = [initTheme, initZakat, initBMI, initProfit, initAge,
      initYearsDays, initDiscount, initConverter, initCalculator,
      initTasbih, initStopwatch, initAds]
    initializers.forEach(function (init) {
      try { init() } catch (err) {
        if (typeof console !== "undefined") console.error("Calculator initialization:", err)
      }
    })
  }
  if (!document.readyState || document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initializeCalculators)
  } else {
    initializeCalculators()
  }
})()
