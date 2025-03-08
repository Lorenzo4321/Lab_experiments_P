
""" INSTRUCTIONS """

def opening_exp(self):
    self.display_text_on_screen(text_str='مرحبًا بكم في تجربتنا!!!',
                                text_str_3='انتظر المُجرِّب!')
    self.wait_for_press()

def MVC_instructions(self):
    self.display_text_on_screen(text_str='في هذا الجزء، سنقوم بحساب الحد الأقصى لانقباضك الإرادي (MVC).',
                                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(text_str='ستظهر امامك شاشة تحتوي على كلمة "READY?" تتبعها كلمة "PRESS!".',
                                text_str_2='عندما ترى كلمة "PRESS!"، يجب أن تمسك المكعب البلاستيكي الصغير بأقصى قوة ممكنة.',
                                text_str_3='اضغط بيدك حتى تختفي كلمة "PRESS!" من الشاشة.',
                                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='بعد ذلك، سيكون لديك 7 ثوانٍ من الاسترخاء، ثم سيبدأ اختبار جديد.',
        text_str_2='سوف تقوم باجراء 3 اختبارات في المجموع',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(text_str='تذكر، اضغط طوال المدة التي ستظهر فيها الكلمة على الشاشة.',
                                text_str_5='لبدء الاختبار اضغط SPACE')
    self.wait_for_press()

def practice_inst(self, practice_part):

    if practice_part == 1:
        self.display_text_on_screen(text_str='رائع! الان سنبدأ بتمرين قصير',
                                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='سترى الآن سلسلة من الدوائر السوداء المفصولة بفوارق زمنية',
            text_str_2='ما عليك فعله هو النظر إليها ومحاولة حفظ كم من الوقت تبقى هذه الدوائر على الشاشة',
            text_str_3='إنها الدوائر المرجعية، وستكون مهمة فيما بعد.',
            text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
        self.wait_for_press()
    if practice_part == 2:
        self.display_text_on_screen(text_str='رائع!',
                                    text_str_2='الآن سنستمر في الجزء الثاني من التمرين.',
                                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='ضع كل من أصابع السبابة على الأزرار "D" و "K".',
            text_str_2='في بداية كل اختبار، ستشاهد علامة + فاصلة لفترة قصيرة من الوقت.',
            text_str_3='بعد علامة + الفاصلة، اضغط كلا الزرين.',
            text_str_4='مهم: سيبدأ الاختبار في اللحظة التي تضغط فيها على الأزرار',
            text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='عند البدء في الضغط، ستظهر دائرة سوداء على الشاشة.',
            text_str_2='مهم: لا ترفع أصابعك عن الأزرار الآن (اضغط باستمرار).',
            text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='في لحظة معينة، ستختفي الدائرة السوداء السميكة.',
            text_str_2='في هذه اللحظة يجب أن تستجيب بترك زر واحد فقط.',
            text_str_5='لللمتابعة، اضغط على مفتاح المسافة SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='اترك الزر D إذا كانت الدائرة على الشاشة أقصر من الدوائر المرجعية.',
            text_str_2='اترك الزر K إذا كانت الدائرة على الشاشة أطول من الدوائر المرجعية.',
            text_str_3='بعد إطلاق الإصبع الأول (الاستجابة)، ستطلق أيضًا الإصبع الآخر.',
            text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='بعد استجابتك، سترى كلمة على الشاشة، تدل على ادائك.',
            text_str_2='في حالة حدوث خطأ، سترى الكلمة WRONG، ومن ثم سترى الإجابة الصحيحة الفعلية.',
            text_str_3='خلاف ذلك، سترى الكلمة CORRECT',
            text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='مهم!',
            text_str_2='1) يجب عليك الحفاظ على الضغط على الأزرار حتى الاستجابة (وإلا، أعد المحاولة).',
            text_str_3='2) ابدأ بالضغط بينما تكون الكلمة "PRESS" لا تزال على الشاشة.',
            text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
        self.wait_for_press()
        self.display_text_on_screen(text_str='جاهز\ة؟',
                                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
        self.wait_for_press()

    '''
    ######################## 
    Experiment instructions
    ########################
    '''

def exp_instructions(self):
    self.display_text_on_screen(
        text_str='رائع!',
        text_str_2='أنت مستعد الآن للجزء الرئيسي!',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='الآن ستؤدي نفس الاختبارات التي قمت بها من قبل',
        text_str_2='لكن، الآن لن تحصل على ملاحظات في نهاية كل اختبار (CORRECT/WRONG).',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='سيتم تقسيم الاختبارات في التجربة إلى مجموعات منفصلة (Blocks).',
        text_str_2='في بداية كل مجموعة (Block)، ستظهر لديك مرة أخرى نفس المراجع الأساسية لتذكرها.',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='بين المجموعات (Blocks)، ستحصل على فترات راحة.',
        text_str_2='لا يمكنك بدء مجموعة (Block) جديدة من الاختبارات قبل مرور 15 ثانية من المجموعة (Block) السابقة.',
        text_str_3='بعد مرور 15 ثانية، يمكنك بدء مجموعة جديدة تلقائيًا بالضغط على مفتاح المسافة SPACE.',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='النقطتان المهمتان الأخيرتان:',
        text_str_2='1) حاول ألا تعدّ أثناء الاختبارات، أو ان تستخدم استراتيجيات أخرى (مثل النقر بأقدامك أو باستخدام اليد الأخرى).',
        text_str_3='2) اترك ذراعيك بشكل ثابت على مساند الذراعين خلال فترة كل مجموعة (Block). يمكنك الاستراحة خلال فترات الراحة.',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='يمكنك استدعاء المجرب في أي لحظة خلال التجربة.',
        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()
    self.display_text_on_screen(text_str='جاهز\ة؟',
                                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
    self.wait_for_press()

