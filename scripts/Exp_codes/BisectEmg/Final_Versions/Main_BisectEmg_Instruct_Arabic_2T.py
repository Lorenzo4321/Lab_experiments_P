def exp_instructions_1(self):
    self.display_text_on_screen(
        text_str='هذه تجربة خفيفة وممتعة.',
        text_str_2='التعليمات موجودة في الصفحة التالية.',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='1) حافظ على التركيز على الشاشة طوال فترة التجربة.',
        text_str_2='2)يمكنك القيام بذلك عن طريق إمساك جسم معين بإصبعك السبابة والإبهام من اليد اليمنى.',
        text_str_3='3) لا تتردد في الضغط متى شئت وبالقوة التي تفضلها.',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='انتظر حتى يغادر المجرب الغرفة.',
        text_str_2='ستبدأ التجربة بعد الشاشة التالية.',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(text_str='جاهز\ة؟',
                                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()

def time_estimate_display(self):

    self.display_text_on_screen(text_str='كم كانت مدة الفترة الزمنية بين الدائرتين الحمراوين?',
                                text_str_5='انتظر المجرب!')
    self.wait_for_press()

def end_instructions_1(self):
    self.display_text_on_screen(
        text_str='رائع! لقد أنهيت التجربة الأولى.',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()


def opening_exp_2(self):

    # if lang[0] == 'E':
    self.display_text_on_screen(text_str='الآن سنبدأ بالتجربة الثانية.',
                                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()

# SCREENS OUTSIDE THE INSTRUCTIONS

self.display_text_on_screen(text_str='WRONG',
                            text_str_2='الفاصل الزمني كان أقصر من المرجع.')

self.display_text_on_screen(text_str='WRONG',
                            text_str_2='الفاصل الزمني كان أطول من المرجع.')

self.display_text_on_screen(text_str='CORRECT!!!')

self.display_text_on_screen(text_str='بطيء جدًا!',
                            text_str_2='ابق ضمن اطار المدة الزمنية للاستجابة')

self.display_text_on_screen(text_str='لا تضغط على المفتاح مسبقًا!')

Experiment.display_text_on_screen(
    text_str='قبل المجموعة الجديدة، سترى مرة أخرى المراجع الجديدة.',
    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')

Experiment.display_text_on_screen(text_str='جيد! خذ استراحة',
                                  text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                  text_str_4='انتظر...')

Experiment.display_text_on_screen(text_str='جاهز لبدء المجموعة الجديدة؟ ',
                                  text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')

Experiment.display_text_on_screen(
    text_str='إذا شعرت أنك بحاجة إلى المزيد من الاسترخاء، خذ وقتك.',
    text_str_2='ضع كل من سبابتيك على الزرين الأحمر والأخضر.',
    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')

if practice_part == 3:
    self.display_text_on_screen(
        text_str='جيد، أنت الآن في منتصف التجربة!',
        text_str_2='والآن سنكرر تمرينًا قصيرًا قبل المضي قدمًا في النصف الثاني من التجربة.',
        text_str_3='هذا يعني أنك سترى الآن مرة أخرى ملاحظات حول استجاباتك.',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='بعد استجابتك، ستظهر كلمة على الشاشة تمثل ملاحظاتك.',
        text_str_2='في حالة حدوث خطأ، سترى الكلمة WRONG، ومن ثم سترى الإجابة الصحيحة الفعلية.',
        text_str_3='خلاف ذلك، سترى الكلمة CORRECT.',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(text_str='جاهز\ة؟',
                                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()

Experiment.display_text_on_screen(
    text_str='جيد! الآن يمكنك متابعة التجربة الرئيسية.',
    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
