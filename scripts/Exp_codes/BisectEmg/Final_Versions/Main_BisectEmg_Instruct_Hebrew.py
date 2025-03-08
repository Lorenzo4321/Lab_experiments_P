
# class Instructions:
#     """ INSTRUCTIONS """

def opening_exp_2(self):
    self.display_text_on_screen(text_str='שלום וברוכים הבאים לניסוי שלנו!!!',
                                text_str_3='חכה לנסיין!')
    self.wait_for_press()

def MVC_instructions(self):
    self.display_text_on_screen(text_str='בחלק זה, נחשב את הכיווץ הרצוני המקסימלי שלך (MVC).',
                                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(text_str='תראה מסך עם המילה "READY?" ולאחריה המילה "PRESS!"',
                                text_str_2='כאשר אתה רואה את המילה "PRESS!", עליך ללחוץ בכוח מרבי על הקובייה הפלסטית הקטנה.',
                                text_str_3='לחץ עד שתראה את המילה "PRESS!" נעלמת מהמסך.',
                                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='לאחר מכן, תהיה לך 7 שניות של הרפיה ואז יתחיל ניסוי חדש.',
        text_str_2='עליך לבצע 3 ניסויים בסך הכול.',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(text_str='זכור, לחץ כל הזמן שהמילה מופיעה על המסך.',
                                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()

def practice_inst(self, practice_part):

    if practice_part == 1:
        self.display_text_on_screen(text_str='מעולה! עכשיו נתחיל עם תרגול קצר.',
                                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='עכשיו תראה רצף של עיגולים שחורים עבים המופרדים על ידי תקופות הפסקה.',
            text_str_2='מה שעליך לעשות הוא להסתכל עליהם ולנסות לזכור כמה זמן הם נשארים על המסך.',
            text_str_3='אלה הם עיגולי הייחוס, והם יהיו חשובים לאחר מכן.',
            text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
        self.wait_for_press()
    if practice_part == 2:
        self.display_text_on_screen(text_str='מעולה!',
                                    text_str_2='עכשיו נמשיך עם החלק השני של התרגול.',
                                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='הנח את אצבעות האצבע שלך על הלחצנים "D" ו-"K".',
            text_str_2='בתחילת כל ניסוי תראה צלב קיבוע למשך זמן קצר.',
            text_str_3='לאחר צלב הקיבוע, לחץ על שני הכפתורים.',
            text_str_4='חשוב: הניסוי יתחיל ברגע שתלחץ על הכפתורים.',
            text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='כאשר תתחיל ללחוץ, תראה עיגול שחור מופיע על המסך.',
            text_str_2='חשוב: אין לשחרר את הכפתורים עכשיו (לחיצה רצופה).',
            text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='ברגע מסוים, העיגול השחור העבה ייעלם.',
            text_str_2='בשלב זה עליך לתת תשובה על ידי שחרור רק של אחד מהכפתורים.',
            text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='שחרר את הכפתור "D" אם העיגול על המסך היה קצר יותר מעיגולי הייחוס.',
            text_str_2='שחרר את הכפתור "K" אם העיגול על המסך היה ארוך יותר מעיגולי הייחוס.',
            text_str_3='לאחר שחרור האצבע הראשון (התשובה), עליך לשחרר גם את האצבע השנייה.',
            text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='לאחר התשובה שלך, תראה מילה על המסך המייצגת את המשוב שלך.',
            text_str_2='במקרה של טעות, תראה את המילה "WRONG", ולאחריה את התשובה הנכונה.',
            text_str_3='אחרת, תראה את המילה "CORRECT".',
            text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='חשוב!',
            text_str_2='1) עליך לשמור על הכפתורים לחוצים עד לקבלת התשובה (אחרת, תחזור על הניסוי).',
            text_str_3='2) התחל בלחיצה בעוד המילה "PRESS" עדיין מופיעה על המסך.',
            text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
        self.wait_for_press()
        self.display_text_on_screen(text_str='מוכן \ מוכנה?',
                                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
        self.wait_for_press()

    '''
    ########################
    Experiment instructions
    ########################
    '''

def exp_instructions(self):
    self.display_text_on_screen(
        text_str='נפלא!',
        text_str_2='אתה מוכן לחלק העיקרי!',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='עכשיו תבצע את אותם ניסויים שעשית קודם.',
        text_str_2='אולם, עכשיו לא יהיו לך משובים בסוף כל ניסוי (CORRECT/WRONG).',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='הניסויים יתחלקו לבלוקים שונים.',
        text_str_2='בתחילת כל בלוק יהה לך אותו ייחוס שהופיע בהתחלה כדי לשנן',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='בין הבלוקים יהיו לך הפסקות.',
        text_str_2='אינך יכול להתחיל בלוק ניסויים חדש לפני שיעברו 15 שניות מהבלוק הקודם.',
        text_str_3='לאחר 15 שניות, תוכל להתחיל מחדש בלוק חדש של ניסויים על ידי לחיצה על המקש הרווח SPACE.',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='שתי נקודות אחרונות חשובות:',
        text_str_2='1) נסה לא לספור במהלך הניסויים, או לא להשתמש באסטרטגיות אחרות (לדוגמה, לתופף עם הרגליים או עם היד השנייה).',
        text_str_3='2) השאר את ידיך על ידיות הכיסא בתוך תקופת הבלוק. תוכל לנוח במהלך ההפסקות.',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='אתה יכול לקרוא לנסיין בכל רגע במהלך הניסוי.',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(text_str='מוכן \ מוכנה?',
                                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()

