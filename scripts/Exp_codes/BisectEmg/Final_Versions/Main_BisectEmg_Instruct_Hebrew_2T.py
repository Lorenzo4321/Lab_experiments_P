def exp_instructions_1(self):
    self.display_text_on_screen(
        text_str='זהו ניסוי פשוט ומרגיע.',
        text_str_2='ההוראות נמצאות בעמוד הבא.',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='1) שמור על ריכוז במסך לאורך כל תקופת הניסוי.',
        text_str_2='2) מה שאתה יכול לעשות זה לאחוז בחפץ לידך עם האגודל והאצבע הימנית שלך.',
        text_str_3='3)תוכל ללחוץ בכל רגע שתרצה ובעוצמה שמתאימה לך.',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='חכה שהנסיין ייצא מהחדר.',
        text_str_2='הניסוי יתחיל אחרי המסך הבא.',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(text_str='מוכן \ מוכנה?',
                                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()

def time_estimate_display(self):

    self.display_text_on_screen(text_str='כמה זמן נמשך פרק הזמן בין שני המעגלים האדומים?',
                                text_str_5='חכה לנסיין!')
    self.wait_for_press()

def end_instructions_1(self):

    self.display_text_on_screen(
        text_str='מעולה! סיימת את הניסוי הראשון.',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()


def opening_exp_2(self):

    # if lang[0] == 'E':
    self.display_text_on_screen(text_str='עכשיו נתחיל עם הניסוי השני.',
                                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()


# SCREENS OUTSIDE THE INSTRUCTIONS

self.display_text_on_screen(text_str='WRONG',
                            text_str_2='המרווח היה קצר יותר מהייחוס.')

self.display_text_on_screen(text_str='WRONG',
                            text_str_2='המרווח היה ארוך יותר מהייחוס.')

self.display_text_on_screen(text_str='CORRECT!!!')

self.display_text_on_screen(text_str='איטי מדי!',
                            text_str_2='הישאר בתוך חלון התגובה.')

self.display_text_on_screen(text_str='אל תלחץ על המקש מראש!')

Experiment.display_text_on_screen(
    text_str='לפני הבלוק החדש, תראה שוב את נקודות הייחוס החדשות.',
    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')

Experiment.display_text_on_screen(text_str='מעולה! קח הפסקה',
                                  text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                  text_str_4='חכה...')

Experiment.display_text_on_screen(text_str='מוכן להתחיל את הבלוק החדש?',
                                  text_str_5='להמשך, לחץ על מקש הרווח SPACE.')

Experiment.display_text_on_screen(
    text_str='אם אתה מרגיש שאתה צריך להירגע יותר, קח את הזמן שלך.',
    text_str_2='הנח את אצבעותיך על הכפתורים האדום והירוק.',
    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')

if practice_part == 3:
    self.display_text_on_screen(
        text_str='נחמד, אתה באמצע הניסוי!',
        text_str_2='עכשיו נחזור על תרגול קצר לפני שנמשיך למחצית השנייה של הניסוי.',
        text_str_3='זה אומר שעכשיו תראה שוב את המשובים לתגובות שלך',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='לאחר תגובתך, תראה מילה על המסך שמייצגת את המשוב שלך.',
        text_str_2='במקרה של טעות, תראה את המילה "WRONG", ולאחריה את התשובה הנכונה.',
        text_str_3='אחרת, תראה את המילה "CORRECT".',
        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()
    self.display_text_on_screen(text_str='מוכן \ מוכנה?',
                                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
    self.wait_for_press()

Experiment.display_text_on_screen(
    text_str='מעולה! עכשיו תוכל להמשיך עם הניסוי המרכזי.',
    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
