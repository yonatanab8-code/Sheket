# תבנית מודעות Sheket

מבנה קבוע לכל מודעה (1080×1350):
- "יונתן ע." מאונך למעלה משמאל (קרדיט משרד הפרסום). `credit_dark: true` לרקע בהיר.
- סלוגן למטה מימין ("חופשה בראש שקט"), עם קו ורוד.
- לוגו + "Sheket" + "רשימת אריזה חכמה" למטה משמאל.
- הרקע: הוויזואל של הבעיה. כותרת (`headline`) או בועת מחשבה (`bubble`).

הרקעים נוצרים ב־Higgsfield (gpt_image_2_6, 4:5, בלי טקסט).
ההרכבה רצה בסביבת ה־sandbox של Higgsfield: `python3 make_html.py spec.json | node render.js`
(צריך Heebo.ttf ליד הסקריפט: https://github.com/google/fonts/raw/main/ofl/heebo/Heebo%5Bwght%5D.ttf).

פרסום לאינסטגרם דרך Meta Business Suite: התמונות עולות ל־public/social/ באתר,
והדף public/social/relay.html מעביר אותן לעורך הפוסטים (ראו היסטוריית השיחה).
