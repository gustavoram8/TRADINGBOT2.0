/* ──────────────────────────────────────────────────────────────────────────
   Mentorship funnel ("Find New Ways to Improve") — i18n for the standalone
   /improve pages. Reads the same localStorage key as the main app
   (`scalpel_lang`) so the language choice stays consistent across the site,
   and exposes a small EN/ES/FR/PT switcher in the page header.
   Strings with inline markup use [data-i18n-html]; everything else [data-i18n].
   ────────────────────────────────────────────────────────────────────────── */
(function () {
  var T = {
    en: {
      // /improve/plans estilo Aurora (2026-12-18)
      "pa.gCap": "This is what a 1-on-1 session looks like",
      "pa.gHead": "1-on-1 session · your charts",
      "pa.gMin": "60 MIN",
      "pa.c1": "Your zone",
      "pa.c2": "Your entry",
      "pa.c3": "Your stop",
      "pa.c4": "Why here?",
      "pa.zone": "YOUR ZONE",
      "pa.entry": "ENTRY",
      "pa.stop": "STOP",
      "pa.who": "MENTOR",
      "pa.q": "Why did you enter here?",
      "pa.cta1": "Choose where to start",
      "pa.note": "Recorded course or 1-on-1 session, <b>$99.99</b> each.",
      "pa.s1l": "minutes per session",
      "pa.s1s": "One hour with you and your charts",
      "pa.s2n": "1-on-1",
      "pa.s2l": "private video call",
      "pa.s2s": "With Gabriel or Mauro",
      "pa.s3l": "languages",
      "pa.s3s": "Spanish and English",
      "pa.s4l": "course access",
      "pa.s4s": "For life, including new classes",
      "pa.forH": "You do not need to be struggling to want to improve.",
      "pa.forL": "It is for any trader who wants to keep growing:",
      "pa.progE": "Programs",
      "pa.progL": "A one-time payment for the course, a payment per session for 1-on-1. No subscriptions.",
      "pa.howE": "How it works",
      "pa.howH": "What happens after you pay.",
      "pa.hB": "1-on-1 mentoring",
      "pa.a1t": "You pay once",
      "pa.a1d": "No subscription and no recurring charges.",
      "pa.a2t": "You enter your members area",
      "pa.a2d": "The classes are available right away, to watch at your own pace.",
      "pa.a3t": "Questions under each class",
      "pa.a3d": "We answer you right there, and you join the private community.",
      "pa.b1t": "You choose the day and time",
      "pa.b1d": "Within the month’s session week, with limited slots.",
      "pa.b2t": "One hour by video call",
      "pa.b2d": "We work on your trades and your charts, in Spanish or English.",
      "pa.b3t": "Cancel 24 hours ahead if you need to",
      "pa.b3d": "And we refund the full amount of the session.",
      "pa.whoH": "Two traders, two ways of explaining it.",
      "pa.finH": "Build your own judgement.",
      "pa.finL": "Start at your own pace with the course, or bring your charts to a one-on-one session.",
      "pa.finB": "Choose the course",
      "pa.finG": "See the 1-on-1 session",
      "p10.forLead": "You do not need to be struggling to want to improve. It is for any trader who wants to keep growing:",
      "p10.notLine": "<b>It is not for you</b> if you are looking for signals or for someone to trade for you.",
      "p7.aBadge": "Immediate access",
      "p7.bBadge": "Limited slots",
      "p10.metSub": "Their background, their specialty and the language each one teaches in.",
      "p9.sub": "Includes the course refund policy and the cancellation policy for 1-on-1 sessions.",
      "p10.f1t": "Just starting out",
      "p10.f1d": "You want to learn on solid foundations from day one.",
      "p10.f2t": "Trading for a while",
      "p10.f2d": "You have experience and want to refine your method.",
      "p10.f3t": "Going through a rough patch",
      "p10.f3d": "You want to understand what is not working and how to fix it.",
      "p10.f4t": "Doing well",
      "p10.f4d": "You want to consolidate what works and take it further.",
      "p10.f5t": "Looking for more precise entries",
      "p10.f5d": "You want to understand what separates your winning trades from your losing ones.",
      "p10.f6t": "Working on risk management",
      "p10.f6d": "You want to manage risk with a clear, consistent plan.",
      "p10.f7t": "Looking for a community",
      "p10.f7d": "You want to be part of an active community of traders.",
      "p10.f8t": "Open to other perspectives",
      "p10.f8d": "You want to meet other traders and compare how you trade.",
      "p10.i1a": "Understanding a strategy is one thing. <span>Applying it consistently, trade after trade, is something else entirely.</span>",
      "p10.i1b": "Whether you are just starting out, going through a rough patch or getting good results you want to take further, the difference almost always comes down to the same three areas:",
      "p10.c1": "How you execute",
      "p10.c2": "How you manage risk",
      "p10.c3": "How you respond to pressure",
      "p10.i1": "Understanding a strategy is one thing; applying it consistently, trade after trade, is something else entirely. When your results do not reflect what you know, the cause is rarely something you have yet to learn: it usually lies in how you execute, how you manage risk or how you respond to pressure in the moment.",
      "p10.i2": "Closing that gap takes <b>years of study, testing and mistakes</b>, and most traders do it on their own. We decided to <b>document our path</b>: the strategy we apply, how we manage risk, how we work on mindset and the reasoning behind every decision, explained from start to finish.",
      "p10.i3": "<b>The point is not to copy how we trade, but to understand why we trade that way.</b> In the recorded course we explain it at your own pace; in one-on-one sessions we work on it with your own charts, so that you build your own judgement.",
      "p10.forT": "Who it is for",
      "p10.for1": "You already know the basics and still repeat the same mistakes.",
      "p10.for2": "You know what to do, but when it is time to execute you hesitate or break your own rules.",
      "p10.for3": "You want to understand the reasoning behind each decision, not copy someone else’s.",
      "p10.notT": "It is not for you if…",
      "p10.not1": "You are looking for signals or for someone to trade for you.",
      "p10.not2": "You expect guaranteed results or a shortcut.",
      "p10.not3": "You are not willing to review your own trades honestly.",
      "p5.clEs": "Spanish",
      "p5.clEn": "English",
      "p10.eyebrow": "Tradeable mentoring",
      "p10.title": "Knowing what to do is not the same as <span class=\"accent\">doing it.</span>",
      "p10.lead": "Choose where to start.",
      "p10.metTitle": "Who teaches?",
      "p10.metBtn": "Meet Gabriel and Mauro",
      "p7.a6": "Non-refundable: access is immediate.",
      "p7.b6": "Cancel at least 24 hours in advance and you get your money back.",
      "p11.eyebrow": "Tradeable mentoring",
      "p11.title": "Who <span class=\"accent\">teaches.</span>",
      "p11.formLead": "Interested in a 1-on-1 session? This helps us prepare it for your level. The course does not require it.",
      "p11.doneTitle": "Application received.",
      "p11.doneBody": "We review every application personally and will reply by email.",
      "p11.doneBack": "Back to the programs",
      "p7.b5": "In Spanish or English, depending on who leads the session.", "p9.lang": "<b>Languages.</b> 1-on-1 sessions are delivered only in Spanish or English, in the language shown on the profile of the person leading the session you book. The language of a session is not grounds for a refund. The course and the community are in Spanish and/or English.", "p9.life": "<b>What “lifetime” means.</b> Access lasts for as long as your account remains active and Tradeable operates the course or the community. If either is permanently discontinued, you will be notified at least 30 days in advance.", 
      "mco2.waiver": "I request immediate access to the course and acknowledge that, once access is granted, I lose any right of withdrawal and the payment is non-refundable, to the extent permitted by applicable law.",
      "p9.title": "Key conditions — please read before purchasing", "p9.course": "<b>Recorded course.</b> Access is personal and non-transferable, and the content is available for viewing on the platform only. Downloading, recording, reproducing or sharing it is not permitted.", "p9.scope": "<b>Course scope.</b> The payment covers this course and the classes added to it on the same subject matter. Tradeable determines which content constitutes a new course or programme on a different subject; such products are independent and may be sold separately. Content already included in your purchase is never withdrawn in order to be sold again.", "p9.refund": "<b>The course is non-refundable.</b> Because access is granted immediately upon payment, the course payment is non-refundable, to the extent permitted by applicable law. Please review the description of the course content before purchasing.", "p9.length": "<b>Length of a 1-on-1 session.</b> Each session lasts up to 60 minutes. If the topics raised are covered sooner, the session ends at that point and is deemed delivered in full: the unused time is neither refunded nor carried over to another session, and the person leading it is under no obligation to extend it.", "p9.cancel": "<b>Cancellation by the student.</b> If you cancel at least 24 hours before the scheduled start, the amount paid for the session is refunded in full. If you cancel later, or do not attend without notice, the session is deemed delivered; Tradeable may, at its sole discretion and on an exceptional basis, grant a refund.", "p9.late": "<b>Late arrival.</b> The person leading the session will wait up to 15 minutes. After that, the session is treated as a non-attendance without notice. If you join within those 15 minutes, the session still ends at its scheduled time.", "p9.mcancel": "<b>Cancellation on our side.</b> If the person leading the session cancels it, the amount paid for it is refunded in full.", "p9.tech": "<b>Technical issues.</b> Problems with your own connection or equipment give rise to neither a refund nor an extension. If the issue is attributable to Tradeable or to the person leading the session, Tradeable will refund or reschedule the session.", "p9.sess": "<b>Nature of the sessions.</b> Whoever leads each session teaches from their own experience. No signals are provided, no specific trades are recommended, no one trades on your behalf or manages accounts, and the session may be ended if any of these is insisted upon.", "p9.rec": "<b>Recording.</b> Tradeable does not record sessions as standard and will do so only with your prior consent. You may not record a session without the consent of the person leading it.", "p9.comm": "<b>Community.</b> Access is granted for life, subject to the community rules. Breaching them may result in the withdrawal of access without refund.", "p9.dispute": "<b>Payment disputes.</b> Opening a chargeback or payment dispute suspends access to all purchased benefits until the matter is resolved.", "p9.noprom": "<b>No promise of results.</b> Sessions and classes are educational. Neither Tradeable nor the people who lead the sessions and classes guarantee any result, profit, or the passing of any evaluation.", "p9.more": "These conditions summarise the Terms and Conditions, which govern in the event of any discrepancy.", "p9.link": "Read the Terms and Conditions", 
      "p8.label": "Who teaches", "p8.gLang": "English · Spanish", "p8.gSpec": "ICT · OTE (Optimal Trade Entry)", "p8.g1": "Five years in the markets.", "p8.g2": "Started in Forex; today trades the Nasdaq and the S&P 500.", "p8.g3": "Teaches the 1-on-1 sessions in English and Spanish.", "p8.mLang": "Spanish", "p8.mSpec": "ICT · IFVG (Inversion Fair Value Gaps)", "p8.m1": "A year and a half in the markets.", "p8.m2": "Trades the Nasdaq and the S&P 500.", "p8.m3": "Teaches the 1-on-1 sessions in Spanish.", "p8.note": "This is their personal background, not a promise: it does not guarantee results, theirs or the students’.", 
      "mlock.title": "Mentoring under construction", "mlock.body": "Purchases and bookings are not open yet, but you can already see how the programs work.", "mlock.btn": "🔒 Under construction", "mlock.admin": "Admin view · sales are closed to the public: visitors see this section as “under construction”.", 
      "p7.aLabel": "Program 01 · Recorded course", "p7.aTag": "How we trade, explained from start to finish.", "p7.once": "one-time payment", "p7.a1": "Our strategy, our mindset and our risk management, in recorded classes.", "p7.a2": "Real trades on video, with the reasoning behind every decision.", "p7.a3": "Lifetime access, including the new classes we add on this subject.", "p7.a4": "Includes the private Tradeable community.", "p7.a5": "Leave your questions under each class and we will answer them.", "p7.aName": "Recorded course", "p7.bLabel": "Program 02 · 1-on-1 mentoring", "p7.bTag": "One hour with you and your charts.", "p7.perSession": "per 1-hour session", "p7.b1": "A private one-hour video call with Gabriel or Mauro.", "p7.b2": "We review your trades, your charts and your questions together.", "p7.b3": "One week a month, with limited slots: you choose the day and time.", "p7.b4": "Includes the private Tradeable community.", "p7.soon": "Calendar coming soon", "p7.reassure": "This is an educational program: it is not financial advice or a signal service, and it does not promise results. Trading involves a risk of loss.", 
      'ma.lockT': 'The recorded course is a separate purchase', 'ma.lockB': 'Your 1-on-1 gives you lifetime access to the private community. The recorded classes come with the course.', 'ma.lockCta': 'Get the course',
      'ma.imgBig': 'Image too large (max 8 MB).', 'ma.imgNotChart': 'Only trading-related images (charts, setups) can be shared here.', 'ma.imgFormat': 'Use a PNG, JPG or WEBP image.', 'ma.imgBlocked': 'This image can’t be shared here.', 'ma.imgUp': 'Uploading…',
      'mco2.rail_paypal': 'PayPal or card', 'mco2.rail_crypto': 'USDT (crypto)', 'mco2.rail_stripe': 'Card', 'mco.waitTitle': 'Waiting for your payment.', 'mco.waitBody': 'We haven’t received the confirmation yet. If you already paid, this page updates itself in a few seconds. Crypto payments can take a few minutes to confirm on the network.',
      'doctitle': 'Find New Ways to Improve',
      'nav.backApp': '← Back to app',
      'nav.back': '← Back',
      'legal': 'Educational content only. Nothing here is financial advice, a recommendation, a signal, or a guarantee of results. Trading involves substantial risk of loss. Any progress depends entirely on your own effort, decisions and circumstances.',
      // Page 1 — intro
      
      
      
      // Page 2 — mindset
      
      
      
      // Page 3 — the gap
      
      
      
      
      // Page 4 — inside
      
      
      
      
      
      
      // Page 5 — how it works + the filter (application)
      
      
      
      
      
      
      
      
      'p5.formlabel': 'The application',
      'p5.formtitle': 'Tell us where you are.',
      
      'p5.fprog': 'What are you interested in?',
      'p5.progRec': "Recorded course",
      'p5.progCalls': "1-on-1 mentoring",
      'p5.progBoth': 'Both',
      'p5.fusername': 'Username',
      'p5.fname': 'Full name',
      'p5.femail': 'Email',
      'p5.fexp': 'Time trading',
      'p5.select': 'Select…',
      'p5.expLt1': 'Less than a year',
      'p5.exp13': '1–3 years',
      'p5.exp3p': '3+ years',
      'p5.fsit': 'Where you are now',
      'p5.sitDemo': 'Demo / paper only',
      'p5.sitLive': 'Live, small size',
      'p5.sitFunded': 'Funded / prop account',
      'p5.sitInc': 'Live but inconsistent',
      
      'p5.fgoals': 'What do you want to achieve? (pick all that apply)',
      'p5.g1': 'Study with real structure',
      'p5.g2': 'Fix recurring mistakes',
      'p5.g3': 'Get closer to consistency',
      'p5.g4': 'Build my trading plan',
      'p5.g5': 'Master trading psychology',
      'p5.g6': 'Validate my strategy',
      'p5.fstrength': 'Your biggest strength',
      'p5.fweak': 'Your biggest weakness',
      'p5.sk1': 'Strategy',
      'p5.sk2': 'Technical analysis',
      'p5.sk3': 'Trading psychology',
      'p5.sk4': 'Risk management',
      'p5.sk5': 'Theory & concepts',
      'p5.sk6': 'Discipline & consistency',
      'p5.fassets': 'What do you trade? (pick all that apply)',
      'p5.as1': 'Futures (indices)',
      'p5.as2': 'Forex',
      'p5.fcountry': 'Country',
      'p5.phCountry': 'e.g. United States',
      'p5.fage': 'Age range',
      'p5.fclang': 'Language for classes & meetings',
      'p5.fclangCalls': 'Language for one-to-one meetings',
      "p5.fclangRec": "Language for the recorded course",
      'p5.clBoth': 'Both',
      'p5.fslot': 'Best time of day for meetings',
      'p5.sl1': 'Morning',
      'p5.sl2': 'Afternoon',
      'p5.sl3': 'Evening',
      'p5.fsource': 'How did you find us?',
      'p5.soFriend': 'A friend / referral',
      'p5.soGoogle': 'Google search',
      'p5.soOther': 'Other',
      'p5.adult': 'I confirm that I am 18 years of age or older.',
      'p5.fhours': 'Time you can commit weekly',
      'p5.hLt5': 'Under 5 hours',
      'p5.h510': '5–10 hours',
      'p5.h10p': '10+ hours',
      'p5.waiver': 'I understand this is an educational program. Nothing in it is financial advice, a signal service, or a promise of profit. Any results depend entirely on my own decisions, effort and circumstances, and trading involves substantial risk of loss.',
      'p5.error': 'Please complete every field and accept the acknowledgement.',
      'p5.throttled': 'You have already sent an application. To keep the queue clean, each person can send one every 24 hours — you can try again in about {h} h. If it is urgent, write to us from the contact page.',
      'p5.cta': 'Submit application',
      "p5.reassure": "We read every application personally. We will only ever contact you by email.",
      // Page 6 — the offer (/improve/plans)
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      'mcart.selected': 'Selected',
      'mcart.pay': 'Go to checkout',
      'mcart.login': 'Log in to pay',
      'mcart.choose': 'Choose',
      'mcart.hint': 'Tap a package to choose it.',
      'mco.eyebrow': 'Mentorship',
      'mco.successTitle': 'You’re in.',
      'mco.successBody': 'We received your payment. We’ll reach out shortly with your next steps.',
      'mco.enterArea': 'Enter the members area →',
      'mco.doneTitle': 'Selection saved.',
      'mco.doneBody': 'Your selection is registered. Secure card payment is being enabled — we’ll be in touch to complete it.',
      'mco.backPlans': '← Back to plans',
      'mco2.eyebrow': 'Checkout',
      'mco2.title': 'Review your order',
      'mco2.lede': 'One step left. Check the details below and continue to secure payment.',
      'mco2.included': 'What’s included',
      'mco2.total': 'Total',
      'mco2.oneTime': 'one-time payment',
      'mco2.pay': 'Continue to payment',
      'mco2.change': '← Change selection',
      'mco2.terms': 'I have read and accept the <a href="/terms" target="_blank" rel="noopener">Terms &amp; Conditions</a>, including the Mentorship Program terms.',
      'ma.eyebrow': 'Members area',
      'ma.title': 'Your <span class="accent">academy.</span>',
      'ma.watchLive': 'Watch live →',
      'ma.tabHome': 'Home',
      'ma.tabClasses': 'Classes',
      'ma.tabCommunity': 'Community',
      'ma.tabQuestions': "Ask a question",
      'ma.latest': 'Latest uploads',
      'ma.voidModT': 'No modules yet',
      'ma.voidModB': "The material has not been published yet. The first class will show up here.",
      'ma.voidNewT': 'No classes published yet',
      'ma.voidNewB': "As soon as the first class is uploaded it will appear here.",
      'ma.voidFoldT': 'This module is empty',
      'ma.voidFoldB': "No classes have been added to this module yet.",
      'ma.voidChT': 'No channels yet',
      'ma.voidChB': "The community channels have not been opened yet.",
      'ma.classesWord': 'classes',
      'ma.allModules': 'All modules',
      'ma.path': 'Your path',
      'ma.notes': 'My notes',
      'ma.material': 'Material',
      'ma.atMin': 'Minute',
      'ma.useNow': 'Use current',
      'ma.notesHelp': "Private to you — nobody else sees them.",
      'ma.notesPh': 'Your notes on this class…',
      'ma.save': 'Save',
      'ma.stamp': 'Insert minute',
      'ma.saved': 'Saved',
      'ma.progress': 'progress',
      'ma.hi': 'Hi',
      'ma.classesDone': 'classes completed',
      'ma.noneYet': 'Your material will show up here.',
      'ma.stModules': 'modules',
      'ma.stClasses': 'classes',
      'ma.stHours': 'material',
      'ma.stNew': 'new this week',
      'ma.yourQ': 'Your question',
      'ma.noMaterial': 'No support material for this class.',
      'ma.open': 'Open',
      'ma.get': 'Download',
      'ma.toBoard': 'Copy to my Chalkboard',
      'ma.boardOk': 'Copied to your Chalkboard as new slides. Open it now?',
      'ma.boardFail': 'The board could not be loaded.',
      'ma.boardFull': 'There is no space left in this browser to copy the board.',
      'ma.noAuto': 'Type the minute by hand — the external player does not report its position.',
      'ma.modules': 'Modules',
      'ma.continue': 'Continue watching',
      'ma.channels': 'Channels',
      'ma.pickChannel': 'Pick a channel to start chatting.',
      'ma.msgPh': 'Write a message…',
      'ma.send': 'Send',
      'ma.askTitle': 'Question box',
      'ma.qPh': "Ask anything about the material…",
      'ma.qSend': 'Submit question',
      'ma.qList': 'Questions & answers',
      'ma.mentorAnswer': "TRADEABLE",
      'ma.waiting': "Waiting for an answer…",
      'ma.noQuestions': 'No questions yet.',
      'ma.close': 'Close',
      'ma.comments': 'Comments',
      'ma.cmtPh': 'Add a comment…',
      'ma.firstComment': 'Be the first to comment.',
      'ma.noVideos': 'No videos yet — the first classes are on their way.',
      'ma.noModules': 'Modules will appear here.',
      'ma.noChannels': "No channels have been opened yet.",
      
      },
    es: {
      // /improve/plans estilo Aurora (2026-12-18)
      "pa.gCap": "Así se ve una sesión 1/1",
      "pa.gHead": "Sesión 1/1 · tus gráficos",
      "pa.gMin": "60 MIN",
      "pa.c1": "Tu zona",
      "pa.c2": "Tu entrada",
      "pa.c3": "Tu stop",
      "pa.c4": "¿Por qué aquí?",
      "pa.zone": "TU ZONA",
      "pa.entry": "ENTRADA",
      "pa.stop": "STOP",
      "pa.who": "MENTOR",
      "pa.q": "¿Por qué entraste aquí?",
      "pa.cta1": "Elegir por dónde empezar",
      "pa.note": "Curso grabado o sesión 1/1, <b>$99.99</b> cada uno.",
      "pa.s1l": "minutos por sesión",
      "pa.s1s": "Una hora contigo y tus gráficos",
      "pa.s2n": "1 a 1",
      "pa.s2l": "videollamada privada",
      "pa.s2s": "Con Gabriel o con Mauro",
      "pa.s3l": "idiomas",
      "pa.s3s": "Español e inglés",
      "pa.s4l": "acceso al curso",
      "pa.s4s": "De por vida, con las clases nuevas",
      "pa.forH": "No hace falta que te vaya mal para querer mejorar.",
      "pa.forL": "Es para cualquier trader que quiera seguir creciendo:",
      "pa.progE": "Programas",
      "pa.progL": "Pago único por el curso, pago por sesión en el 1/1. Sin suscripciones.",
      "pa.howE": "Cómo funciona",
      "pa.howH": "Qué pasa después de pagar.",
      "pa.hB": "Mentoría 1/1",
      "pa.a1t": "Pagas una sola vez",
      "pa.a1d": "Sin suscripción ni cobros recurrentes.",
      "pa.a2t": "Entras a tu área de miembros",
      "pa.a2d": "Las clases están disponibles al momento, para verlas a tu ritmo.",
      "pa.a3t": "Preguntas debajo de cada clase",
      "pa.a3d": "Te respondemos ahí mismo, y entras a la comunidad privada.",
      "pa.b1t": "Eliges día y hora",
      "pa.b1d": "Dentro de la semana de sesiones del mes, con cupos limitados.",
      "pa.b2t": "Una hora por videollamada",
      "pa.b2d": "Trabajamos sobre tus trades y tus gráficos, en español o en inglés.",
      "pa.b3t": "Cancelas con 24 horas si lo necesitas",
      "pa.b3d": "Y te devolvemos el importe completo de la sesión.",
      "pa.whoH": "Dos traders, dos formas de explicarlo.",
      "pa.finH": "Construye tu propio criterio.",
      "pa.finL": "Empieza a tu ritmo con el curso, o trae tus gráficos a una sesión uno a uno.",
      "pa.finB": "Elegir el curso",
      "pa.finG": "Ver la mentoría 1/1",
      "p10.forLead": "No hace falta que te vaya mal para querer mejorar. Es para cualquier trader que quiera seguir creciendo:",
      "p10.notLine": "<b>No es para ti</b> si buscas señales o que alguien opere por ti.",
      "p7.aBadge": "Acceso inmediato",
      "p7.bBadge": "Plazas limitadas",
      "p10.metSub": "Su trayectoria, su especialidad y en qué idioma imparte cada uno.",
      "p9.sub": "Incluye la política de reembolso del curso y la de cancelación de las sesiones 1/1.",
      "p10.f1t": "Estás empezando",
      "p10.f1d": "Quieres aprender sobre una base sólida desde el primer día.",
      "p10.f2t": "Llevas tiempo operando",
      "p10.f2d": "Tienes experiencia y quieres afinar tu método.",
      "p10.f3t": "Atraviesas una mala racha",
      "p10.f3d": "Quieres entender qué está fallando y cómo corregirlo.",
      "p10.f4t": "Te está yendo bien",
      "p10.f4d": "Quieres consolidar lo que funciona y llevarlo más lejos.",
      "p10.f5t": "Buscas entradas más precisas",
      "p10.f5d": "Quieres entender qué separa tus trades ganadores de los perdedores.",
      "p10.f6t": "Trabajas tu gestión del riesgo",
      "p10.f6d": "Quieres gestionar el riesgo con un plan claro y coherente.",
      "p10.f7t": "Buscas una comunidad",
      "p10.f7d": "Quieres formar parte de una comunidad activa de traders.",
      "p10.f8t": "Te interesan otros puntos de vista",
      "p10.f8d": "Quieres conocer a otros traders y contrastar tu forma de operar.",
      "p10.i1a": "Entender una estrategia es una cosa. <span>Aplicarla con consistencia, operación tras operación, es otra muy distinta.</span>",
      "p10.i1b": "Estés empezando, atravesando una mala racha o con buenos resultados que quieres llevar más lejos, la diferencia casi siempre está en los mismos tres puntos:",
      "p10.c1": "Cómo ejecutas",
      "p10.c2": "Cómo gestionas el riesgo",
      "p10.c3": "Cómo respondes a la presión",
      "p10.i1": "Entender una estrategia es una cosa; aplicarla con consistencia, operación tras operación, es otra muy distinta. Cuando los resultados no reflejan lo que sabes, la causa rara vez está en lo que te falta aprender: suele estar en cómo ejecutas, cómo gestionas el riesgo o cómo respondes a la presión del momento.",
      "p10.i2": "Cerrar esa distancia lleva <b>años de estudio, de pruebas y de errores</b>, y la mayoría de los traders lo hacen en solitario. Nosotros decidimos <b>documentar nuestro camino</b>: la estrategia que aplicamos, cómo gestionamos el riesgo, cómo trabajamos la mentalidad y el razonamiento detrás de cada decisión, explicado de principio a fin.",
      "p10.i3": "<b>No se trata de copiar cómo operamos, sino de entender por qué lo hacemos así.</b> En el curso grabado lo explicamos a tu ritmo; en las sesiones uno a uno lo trabajamos sobre tus propios gráficos, para que construyas tu propio criterio.",
      "p10.forT": "¿Para quién es?",
      "p10.for1": "Ya conoces lo básico y aun así repites los mismos errores.",
      "p10.for2": "Sabes lo que tienes que hacer, pero al momento de ejecutar dudas o te saltas tus reglas.",
      "p10.for3": "Quieres entender el porqué de cada decisión, no copiar la de otro.",
      "p10.notT": "No es para ti si…",
      "p10.not1": "Buscas señales o que alguien opere por ti.",
      "p10.not2": "Esperas resultados garantizados o un atajo.",
      "p10.not3": "No estás dispuesto a revisar tus propios trades con honestidad.",
      "p5.clEs": "Español",
      "p5.clEn": "Inglés",
      "p10.eyebrow": "Mentorías Tradeable",
      "p10.title": "Saber qué hacer no es lo mismo que <span class=\"accent\">hacerlo.</span>",
      "p10.lead": "Elige por dónde empezar.",
      "p10.metTitle": "¿Quién enseña?",
      "p10.metBtn": "Conoce a Gabriel y a Mauro",
      "p7.a6": "Sin reembolso: el acceso es inmediato.",
      "p7.b6": "Si cancelas con al menos 24 horas de antelación, te devolvemos el dinero.",
      "p11.eyebrow": "Mentorías Tradeable",
      "p11.title": "Quién <span class=\"accent\">enseña.</span>",
      "p11.formLead": "¿Te interesa una sesión 1/1? Con esto la preparamos según tu nivel. Para el curso no hace falta.",
      "p11.doneTitle": "Solicitud recibida.",
      "p11.doneBody": "Revisamos cada solicitud personalmente y te responderemos por correo.",
      "p11.doneBack": "Volver a los programas",
      "p7.b5": "En español o inglés, según quién imparta la sesión.", "p9.lang": "<b>Idiomas.</b> Las sesiones 1/1 se imparten únicamente en español o en inglés, en el idioma que figura en el perfil de quien imparte la sesión que reserves. El idioma de una sesión no es motivo de reembolso. El curso y la comunidad están en español y/o inglés.", "p9.life": "<b>Qué significa «de por vida».</b> El acceso dura mientras tu cuenta siga activa y Tradeable opere el curso o la comunidad. Si alguno se discontinúa de forma definitiva, se te avisará con al menos 30 días de antelación.", 
      "mco2.waiver": "Solicito el acceso inmediato al curso y reconozco que, una vez concedido el acceso, pierdo el derecho de desistimiento y el pago no es reembolsable, en la medida en que lo permita la ley aplicable.",
      "p9.title": "Condiciones clave — léelas antes de comprar", "p9.course": "<b>Curso grabado.</b> El acceso es personal e intransferible, y el contenido solo puede visualizarse dentro de la plataforma. No está permitido descargarlo, grabarlo, reproducirlo ni compartirlo.", "p9.scope": "<b>Alcance del curso.</b> El pago cubre este curso y las clases que se le sumen sobre la misma materia. Tradeable determina qué contenido constituye un curso o programa nuevo de temática distinta; dichos productos son independientes y pueden venderse por separado. El contenido ya incluido en tu compra nunca se retira para volver a venderse.", "p9.refund": "<b>El curso no tiene reembolso.</b> Dado que el acceso se concede de inmediato al pagar, el pago del curso no es reembolsable, en la medida en que lo permita la ley aplicable. Revisa la descripción del contenido del curso antes de comprarlo.", "p9.length": "<b>Duración de la sesión 1/1.</b> Cada sesión dura hasta 60 minutos. Si los temas planteados se resuelven antes, la sesión concluye en ese momento y se considera prestada en su totalidad: el tiempo no utilizado no se reembolsa ni se traslada a otra sesión, y quien la imparte no está obligado a prolongarla.", "p9.cancel": "<b>Cancelación por parte del alumno.</b> Si cancelas con al menos 24 horas de antelación al inicio previsto, se te reembolsa íntegramente el importe de la sesión. Si cancelas después, o no asistes sin aviso, la sesión se considera prestada; Tradeable podrá, a su exclusiva discreción y con carácter excepcional, conceder un reembolso.", "p9.late": "<b>Retraso.</b> Quien imparte la sesión esperará hasta 15 minutos. Transcurridos estos, la sesión se tratará como una inasistencia sin aviso. Si te conectas dentro de esos 15 minutos, la sesión termina igualmente a la hora prevista.", "p9.mcancel": "<b>Cancelación por nuestra parte.</b> Si quien imparte la sesión la cancela, se reembolsa íntegramente el importe pagado por ella.", "p9.tech": "<b>Fallos técnicos.</b> Los problemas de tu propia conexión o de tus equipos no dan derecho a reembolso ni a prolongación. Si el fallo es imputable a Tradeable o a quien imparte la sesión, Tradeable reembolsará o reprogramará la sesión.", "p9.sess": "<b>Naturaleza de las sesiones.</b> Quien imparte cada sesión enseña a partir de su propia experiencia. No se facilitan señales, no se recomiendan operaciones concretas, no se opera por cuenta del alumno ni se gestionan cuentas, y la sesión podrá darse por terminada si se insiste en cualquiera de estos puntos.", "p9.rec": "<b>Grabación.</b> Tradeable no graba las sesiones de forma habitual y solo lo hará con tu consentimiento previo. No puedes grabar una sesión sin el consentimiento de quien la imparte.", "p9.comm": "<b>Comunidad.</b> El acceso es de por vida, sujeto a las normas de la comunidad. Su incumplimiento puede conllevar la retirada del acceso sin reembolso.", "p9.dispute": "<b>Disputas de pago.</b> La apertura de un contracargo o de una disputa de pago suspende el acceso a todos los beneficios adquiridos hasta que se resuelva.", "p9.noprom": "<b>Sin promesa de resultados.</b> Las sesiones y las clases son educativas. Ni Tradeable ni quienes imparten las sesiones y las clases garantizan resultado, ganancia ni la superación de evaluación alguna.", "p9.more": "Estas condiciones resumen los Términos y Condiciones, que prevalecen en caso de discrepancia.", "p9.link": "Leer los Términos y Condiciones", 
      "p8.label": "Quién enseña", "p8.gLang": "Inglés · Español", "p8.gSpec": "ICT · OTE (Optimal Trade Entry)", "p8.g1": "Cinco años en los mercados.", "p8.g2": "Se formó en Forex; hoy opera el Nasdaq y el S&P 500.", "p8.g3": "Imparte las sesiones 1/1 en inglés y en español.", "p8.mLang": "Español", "p8.mSpec": "ICT · IFVG (Inversion Fair Value Gaps)", "p8.m1": "Año y medio en los mercados.", "p8.m2": "Opera el Nasdaq y el S&P 500.", "p8.m3": "Imparte las sesiones 1/1 en español.", "p8.note": "Es su trayectoria personal, no una promesa: no garantiza resultados, ni suyos ni de los alumnos.", 
      "mlock.title": "Mentorías en construcción", "mlock.body": "Todavía no se puede comprar ni reservar, pero ya puedes ver cómo funcionan.", "mlock.btn": "🔒 En construcción", "mlock.admin": "Vista de admin · ventas cerradas al público: los visitantes ven esta sección “en construcción”.", 
      "p7.aLabel": "Programa 01 · Curso grabado", "p7.aTag": "Cómo operamos, explicado de principio a fin.", "p7.once": "pago único", "p7.a1": "Nuestra estrategia, nuestro mindset y nuestra gestión de riesgo, en clases grabadas.", "p7.a2": "Trades reales en video, con el porqué de cada decisión.", "p7.a3": "Acceso de por vida, con las clases nuevas que sumemos sobre este tema.", "p7.a4": "Incluye la comunidad privada de Tradeable.", "p7.a5": "Deja tus preguntas debajo de cada clase y te las respondemos.", "p7.aName": "Curso grabado", "p7.bLabel": "Programa 02 · Mentoría 1/1", "p7.bTag": "Una hora contigo y tus gráficos.", "p7.perSession": "por sesión de 1 hora", "p7.b1": "Videollamada privada de una hora con Gabriel o con Mauro.", "p7.b2": "Revisamos juntos tus trades, tus gráficos y tus dudas.", "p7.b3": "Una semana al mes y cupos limitados: tú eliges día y hora.", "p7.b4": "Incluye la comunidad privada de Tradeable.", "p7.soon": "Calendario muy pronto", "p7.reassure": "Es un programa educativo: no es asesoría financiera ni señales, y no promete resultados. Operar implica riesgo de pérdida.", 
      'ma.lockT': 'El curso grabado es una compra aparte', 'ma.lockB': 'Tu mentoría 1/1 te da acceso de por vida a la comunidad privada. Las clases grabadas vienen con el curso.', 'ma.lockCta': 'Obtener el curso',
      'ma.imgBig': 'Imagen demasiado grande (máx. 8 MB).', 'ma.imgNotChart': 'Aquí solo se comparten imágenes de trading (gráficos, setups).', 'ma.imgFormat': 'Usa una imagen PNG, JPG o WEBP.', 'ma.imgBlocked': 'Esta imagen no se puede compartir aquí.', 'ma.imgUp': 'Subiendo…',
      'mco2.rail_paypal': 'PayPal o tarjeta', 'mco2.rail_crypto': 'USDT (cripto)', 'mco2.rail_stripe': 'Tarjeta', 'mco.waitTitle': 'Esperando tu pago.', 'mco.waitBody': 'Todavía no nos llegó la confirmación. Si ya pagaste, esta página se actualiza sola en unos segundos. Los pagos en cripto pueden tardar unos minutos en confirmarse en la red.',
      'doctitle': 'Encuentra nuevas formas de mejorar',
      'nav.backApp': '← Volver a la app',
      'nav.back': '← Atrás',
      'legal': 'Solo contenido educativo. Nada aquí es asesoría financiera, una recomendación, una señal ni una garantía de resultados. Operar implica un riesgo sustancial de pérdida. Cualquier progreso depende enteramente de tu propio esfuerzo, decisiones y circunstancias.',
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      // Página 5 — cómo funciona + el filtro (aplicación)
      
      
      
      
      
      
      
      
      'p5.formlabel': 'La solicitud',
      'p5.formtitle': 'Cuéntanos dónde estás.',
      
      'p5.fprog': '¿Qué te interesa?',
      'p5.progRec': "Curso grabado",
      'p5.progCalls': "Mentoría 1/1",
      'p5.progBoth': 'Ambos',
      'p5.fusername': 'Nombre de usuario',
      'p5.fname': 'Nombre completo',
      'p5.femail': 'Correo',
      'p5.fexp': 'Tiempo operando',
      'p5.select': 'Selecciona…',
      'p5.expLt1': 'Menos de un año',
      'p5.exp13': '1–3 años',
      'p5.exp3p': 'Más de 3 años',
      'p5.fsit': 'Dónde estás ahora',
      'p5.sitDemo': 'Solo demo / paper',
      'p5.sitLive': 'En real, tamaño pequeño',
      'p5.sitFunded': 'Cuenta de fondeo / prop',
      'p5.sitInc': 'En real pero inconsistente',
      
      'p5.fgoals': '¿Qué quieres lograr? (elige todas las que apliquen)',
      'p5.g1': 'Estudiar con estructura real',
      'p5.g2': 'Corregir errores recurrentes',
      'p5.g3': 'Acercarme a la consistencia',
      'p5.g4': 'Construir mi plan de trading',
      'p5.g5': 'Dominar el psicotrading',
      'p5.g6': 'Validar mi estrategia',
      'p5.fstrength': 'Tu mayor fortaleza',
      'p5.fweak': 'Tu mayor debilidad',
      'p5.sk1': 'Estrategia',
      'p5.sk2': 'Análisis técnico',
      'p5.sk3': 'Psicotrading',
      'p5.sk4': 'Gestión de riesgo',
      'p5.sk5': 'Teoría y conceptos',
      'p5.sk6': 'Disciplina y consistencia',
      'p5.fassets': '¿Qué operas? (elige todas las que apliquen)',
      'p5.as1': 'Futuros (índices)',
      'p5.as2': 'Forex',
      'p5.fcountry': 'País',
      'p5.phCountry': 'ej. Estados Unidos',
      'p5.fage': 'Rango de edad',
      'p5.fclang': 'Idioma para las clases y reuniones',
      'p5.fclangCalls': 'Idioma para las reuniones uno a uno',
      "p5.fclangRec": "Idioma para el curso grabado",
      'p5.clBoth': 'Ambos',
      'p5.fslot': 'Mejor franja horaria para las reuniones',
      'p5.sl1': 'Mañana',
      'p5.sl2': 'Tarde',
      'p5.sl3': 'Noche',
      'p5.fsource': '¿Cómo nos conociste?',
      'p5.soFriend': 'Un amigo / referido',
      'p5.soGoogle': 'Búsqueda en Google',
      'p5.soOther': 'Otro',
      'p5.adult': 'Confirmo que soy mayor de 18 años.',
      'p5.fhours': 'Tiempo que puedes dedicar por semana',
      'p5.hLt5': 'Menos de 5 horas',
      'p5.h510': '5–10 horas',
      'p5.h10p': 'Más de 10 horas',
      'p5.waiver': 'Entiendo que este es un programa educativo. Nada en él es asesoría financiera, un servicio de señales ni una promesa de ganancias. Cualquier resultado depende por completo de mis propias decisiones, esfuerzo y circunstancias, y el trading implica un riesgo sustancial de pérdida.',
      'p5.error': 'Completa todos los campos y acepta la declaración.',
      'p5.throttled': 'Ya enviaste una solicitud. Para mantener la fila limpia, cada persona puede enviar una cada 24 horas — puedes volver a intentarlo en unas {h} h. Si es urgente, escríbenos desde la página de contacto.',
      'p5.cta': 'Enviar solicitud',
      "p5.reassure": "Leemos cada solicitud personalmente. Solo te contactaremos por correo.",
      // Página 6 — la oferta (/improve/plans)
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      'mcart.selected': 'Seleccionado',
      'mcart.pay': 'Ir a pagar',
      'mcart.login': 'Inicia sesión para pagar',
      'mcart.choose': 'Elegir',
      'mcart.hint': 'Toca un paquete para elegirlo.',
      'mco.eyebrow': 'Mentoría',
      'mco.successTitle': '¡Estás dentro!',
      'mco.successBody': 'Recibimos tu pago. Te contactaremos en breve con los próximos pasos.',
      'mco.enterArea': 'Entrar al área de miembros →',
      'mco.doneTitle': 'Selección guardada.',
      'mco.doneBody': 'Tu selección quedó registrada. El pago con tarjeta se está activando — te contactaremos para completarlo.',
      'mco.backPlans': '← Volver a los planes',
      'mco2.eyebrow': 'Pago',
      'mco2.title': 'Revisa tu pedido',
      'mco2.lede': 'Falta un solo paso. Revisa los detalles y continúa al pago seguro.',
      'mco2.included': 'Qué incluye',
      'mco2.total': 'Total',
      'mco2.oneTime': 'pago único',
      'mco2.pay': 'Continuar al pago',
      'mco2.change': '← Cambiar selección',
      'mco2.terms': 'He leído y acepto los <a href="/terms" target="_blank" rel="noopener">Términos y Condiciones</a>, incluidos los términos del Programa de Mentoría.',
      'ma.eyebrow': 'Área de miembros',
      'ma.title': 'Tu <span class="accent">academia.</span>',
      'ma.watchLive': 'Ver en vivo →',
      'ma.tabHome': 'Inicio',
      'ma.tabClasses': 'Clases',
      'ma.tabCommunity': 'Comunidad',
      'ma.tabQuestions': "Haz tu pregunta",
      'ma.latest': 'Últimas subidas',
      'ma.voidModT': 'Aún no hay módulos',
      'ma.voidModB': "Todavía no se ha publicado el material. En cuanto se suba la primera clase la vas a ver acá.",
      'ma.voidNewT': 'Aún no hay clases publicadas',
      'ma.voidNewB': "En cuanto se suba la primera clase te va a aparecer acá.",
      'ma.voidFoldT': 'Este módulo está vacío',
      'ma.voidFoldB': "Todavía no hay clases en este módulo.",
      'ma.voidChT': 'Todavía no hay canales',
      'ma.voidChB': "Todavía no se han abierto los canales de la comunidad.",
      'ma.classesWord': 'clases',
      'ma.allModules': 'Todos los módulos',
      'ma.path': 'Tu ruta',
      'ma.notes': 'Mis apuntes',
      'ma.material': 'Material',
      'ma.atMin': 'Minuto',
      'ma.useNow': 'Usar el actual',
      'ma.notesHelp': "Son privadas: nadie más las ve.",
      'ma.notesPh': 'Tus apuntes de esta clase…',
      'ma.save': 'Guardar',
      'ma.stamp': 'Insertar minuto',
      'ma.saved': 'Guardado',
      'ma.progress': 'avance',
      'ma.hi': 'Hola',
      'ma.classesDone': 'clases completadas',
      'ma.noneYet': 'Acá va a aparecer tu material.',
      'ma.stModules': 'módulos',
      'ma.stClasses': 'clases',
      'ma.stHours': 'de material',
      'ma.stNew': 'nuevo esta semana',
      'ma.yourQ': 'Tu pregunta',
      'ma.noMaterial': 'Esta clase no tiene material de apoyo.',
      'ma.open': 'Abrir',
      'ma.get': 'Descargar',
      'ma.toBoard': 'Copiar a mi Chalkboard',
      'ma.boardOk': 'Copiado a tu Chalkboard como diapositivas nuevas. ¿Lo abrimos?',
      'ma.boardFail': 'No se pudo cargar el pizarrón.',
      'ma.boardFull': 'No queda espacio en este navegador para copiar el pizarrón.',
      'ma.noAuto': 'Escribí el minuto a mano: el reproductor externo no informa en qué punto va.',
      'ma.modules': 'Módulos',
      'ma.continue': 'Seguir viendo',
      'ma.channels': 'Canales',
      'ma.pickChannel': 'Elige un canal para empezar a chatear.',
      'ma.msgPh': 'Escribe un mensaje…',
      'ma.send': 'Enviar',
      'ma.askTitle': 'Buzón de preguntas',
      'ma.qPh': "Pregunta lo que quieras sobre el material…",
      'ma.qSend': 'Enviar pregunta',
      'ma.qList': 'Preguntas y respuestas',
      'ma.mentorAnswer': "TRADEABLE",
      'ma.waiting': "Esperando respuesta…",
      'ma.noQuestions': 'Aún no hay preguntas.',
      'ma.close': 'Cerrar',
      'ma.comments': 'Comentarios',
      'ma.cmtPh': 'Agrega un comentario…',
      'ma.firstComment': 'Sé el primero en comentar.',
      'ma.noVideos': 'Aún no hay videos — las primeras clases vienen en camino.',
      'ma.noModules': 'Los módulos aparecerán aquí.',
      'ma.noChannels': "Todavía no se han abierto canales.",
      
      },
    fr: {
      // /improve/plans estilo Aurora (2026-12-18)
      "pa.gCap": "Voici à quoi ressemble une séance 1-à-1",
      "pa.gHead": "Séance 1-à-1 · vos graphiques",
      "pa.gMin": "60 MIN",
      "pa.c1": "Votre zone",
      "pa.c2": "Votre entrée",
      "pa.c3": "Votre stop",
      "pa.c4": "Pourquoi ici ?",
      "pa.zone": "VOTRE ZONE",
      "pa.entry": "ENTRÉE",
      "pa.stop": "STOP",
      "pa.who": "MENTOR",
      "pa.q": "Pourquoi être entré ici ?",
      "pa.cta1": "Choisir par où commencer",
      "pa.note": "Cours enregistré ou séance 1-à-1, <b>$99.99</b> chacun.",
      "pa.s1l": "minutes par séance",
      "pa.s1s": "Une heure avec vous et vos graphiques",
      "pa.s2n": "1-à-1",
      "pa.s2l": "appel vidéo privé",
      "pa.s2s": "Avec Gabriel ou Mauro",
      "pa.s3l": "langues",
      "pa.s3s": "Espagnol et anglais",
      "pa.s4l": "accès au cours",
      "pa.s4s": "À vie, avec les nouveaux cours",
      "pa.forH": "Pas besoin que les choses aillent mal pour vouloir progresser.",
      "pa.forL": "C’est pour tout trader qui souhaite continuer à évoluer :",
      "pa.progE": "Programmes",
      "pa.progL": "Un paiement unique pour le cours, un paiement par séance pour le 1-à-1. Sans abonnement.",
      "pa.howE": "Comment ça marche",
      "pa.howH": "Ce qui se passe après le paiement.",
      "pa.hB": "Mentorat 1-à-1",
      "pa.a1t": "Vous payez une seule fois",
      "pa.a1d": "Sans abonnement ni prélèvements récurrents.",
      "pa.a2t": "Vous accédez à votre espace membre",
      "pa.a2d": "Les cours sont disponibles immédiatement, à suivre à votre rythme.",
      "pa.a3t": "Des questions sous chaque cours",
      "pa.a3d": "Nous vous répondons directement, et vous rejoignez la communauté privée.",
      "pa.b1t": "Vous choisissez le jour et l’heure",
      "pa.b1d": "Pendant la semaine de séances du mois, places limitées.",
      "pa.b2t": "Une heure en appel vidéo",
      "pa.b2d": "Nous travaillons sur vos trades et vos graphiques, en espagnol ou en anglais.",
      "pa.b3t": "Annulez 24 heures à l’avance si besoin",
      "pa.b3d": "Et nous vous remboursons l’intégralité de la séance.",
      "pa.whoH": "Deux traders, deux façons de l’expliquer.",
      "pa.finH": "Construisez votre propre jugement.",
      "pa.finL": "Commencez à votre rythme avec le cours, ou apportez vos graphiques à une séance individuelle.",
      "pa.finB": "Choisir le cours",
      "pa.finG": "Voir la séance 1-à-1",
      "p10.forLead": "Pas besoin que les choses aillent mal pour vouloir progresser. C’est pour tout trader qui souhaite continuer à évoluer :",
      "p10.notLine": "<b>Ce n’est pas pour vous</b> si vous cherchez des signaux ou quelqu’un qui trade à votre place.",
      "p7.aBadge": "Accès immédiat",
      "p7.bBadge": "Places limitées",
      "p10.metSub": "Leur parcours, leur spécialité et la langue dans laquelle chacun enseigne.",
      "p9.sub": "Comprend la politique de remboursement du cours et celle d’annulation des séances 1-à-1.",
      "p10.f1t": "Vous débutez",
      "p10.f1d": "Vous voulez apprendre sur des bases solides dès le premier jour.",
      "p10.f2t": "Vous tradez depuis un moment",
      "p10.f2d": "Vous avez de l’expérience et voulez affiner votre méthode.",
      "p10.f3t": "Vous traversez une mauvaise passe",
      "p10.f3d": "Vous voulez comprendre ce qui ne fonctionne pas et comment le corriger.",
      "p10.f4t": "Tout va bien pour vous",
      "p10.f4d": "Vous voulez consolider ce qui fonctionne et aller plus loin.",
      "p10.f5t": "Vous cherchez des entrées plus précises",
      "p10.f5d": "Vous voulez comprendre ce qui distingue vos trades gagnants de vos trades perdants.",
      "p10.f6t": "Vous travaillez votre gestion du risque",
      "p10.f6d": "Vous voulez gérer le risque avec un plan clair et cohérent.",
      "p10.f7t": "Vous cherchez une communauté",
      "p10.f7d": "Vous voulez faire partie d’une communauté active de traders.",
      "p10.f8t": "D’autres points de vue vous intéressent",
      "p10.f8d": "Vous voulez rencontrer d’autres traders et confronter votre façon de trader.",
      "p10.i1a": "Comprendre une stratégie est une chose. <span>L’appliquer avec constance, opération après opération, en est une tout autre.</span>",
      "p10.i1b": "Que vous débutiez, que vous traversiez une mauvaise passe ou que vous obteniez de bons résultats que vous voulez pousser plus loin, la différence se joue presque toujours sur les trois mêmes points :",
      "p10.c1": "Votre façon d’exécuter",
      "p10.c2": "Votre gestion du risque",
      "p10.c3": "Votre réaction à la pression",
      "p10.i1": "Comprendre une stratégie est une chose ; l’appliquer avec constance, opération après opération, en est une tout autre. Lorsque vos résultats ne reflètent pas ce que vous savez, la cause se trouve rarement dans ce qu’il vous reste à apprendre : elle tient le plus souvent à votre façon d’exécuter, de gérer le risque ou de réagir à la pression du moment.",
      "p10.i2": "Combler cet écart demande <b>des années d’étude, d’essais et d’erreurs</b>, et la plupart des traders le font seuls. Nous avons choisi de <b>documenter notre propre parcours</b> : la stratégie que nous appliquons, notre gestion du risque, notre travail sur l’état d’esprit et le raisonnement derrière chaque décision, expliqués du début à la fin.",
      "p10.i3": "<b>Il ne s’agit pas de copier notre façon de trader, mais de comprendre pourquoi nous tradons ainsi.</b> Dans le cours enregistré, nous l’expliquons à votre rythme ; lors des séances en tête-à-tête, nous le travaillons sur vos propres graphiques, pour que vous construisiez votre propre jugement.",
      "p10.forT": "Pour qui ?",
      "p10.for1": "Vous connaissez déjà les bases et répétez pourtant les mêmes erreurs.",
      "p10.for2": "Vous savez ce qu’il faut faire, mais au moment d’exécuter vous hésitez ou enfreignez vos propres règles.",
      "p10.for3": "Vous voulez comprendre la raison de chaque décision, pas copier celle d’un autre.",
      "p10.notT": "Ce n’est pas pour vous si…",
      "p10.not1": "Vous cherchez des signaux ou quelqu’un qui trade à votre place.",
      "p10.not2": "Vous attendez des résultats garantis ou un raccourci.",
      "p10.not3": "Vous n’êtes pas prêt à revoir vos propres trades avec honnêteté.",
      "p5.clEs": "Espagnol",
      "p5.clEn": "Anglais",
      "p10.eyebrow": "Mentorat Tradeable",
      "p10.title": "Savoir quoi faire, ce n’est pas la même chose que <span class=\"accent\">le faire.</span>",
      "p10.lead": "Choisissez par où commencer.",
      "p10.metTitle": "Qui enseigne ?",
      "p10.metBtn": "Découvrez Gabriel et Mauro",
      "p7.a6": "Non remboursable : l’accès est immédiat.",
      "p7.b6": "Annulez au moins 24 heures à l’avance et vous êtes remboursé.",
      "p11.eyebrow": "Mentorat Tradeable",
      "p11.title": "Qui <span class=\"accent\">enseigne.</span>",
      "p11.formLead": "Une séance 1-à-1 vous intéresse ? Ce formulaire nous permet de la préparer selon votre niveau. Le cours n’en a pas besoin.",
      "p11.doneTitle": "Candidature reçue.",
      "p11.doneBody": "Nous examinons chaque candidature personnellement et vous répondrons par e-mail.",
      "p11.doneBack": "Retour aux programmes",
      "p7.b5": "En espagnol ou en anglais, selon la personne qui assure la séance.", "p9.lang": "<b>Langues.</b> Les séances 1-à-1 sont dispensées uniquement en espagnol ou en anglais, dans la langue indiquée sur le profil de la personne qui assure la séance réservée. La langue d’une séance ne constitue pas un motif de remboursement. Le cours et la communauté sont en espagnol et/ou en anglais.", "p9.life": "<b>Ce que signifie « à vie ».</b> L’accès dure tant que votre compte reste actif et que Tradeable exploite le cours ou la communauté. Si l’un d’eux est définitivement arrêté, vous en serez informé au moins 30 jours à l’avance.", 
      "mco2.waiver": "Je demande l’accès immédiat au cours et je reconnais qu’une fois l’accès accordé, je perds mon droit de rétractation et le paiement n’est pas remboursable, dans la mesure permise par la loi applicable.",
      "p9.title": "Conditions essentielles — à lire avant tout achat", "p9.course": "<b>Cours enregistré.</b> L’accès est personnel et incessible, et le contenu n’est consultable que sur la plateforme. Il est interdit de le télécharger, de l’enregistrer, de le reproduire ou de le partager.", "p9.scope": "<b>Portée du cours.</b> Le paiement couvre ce cours et les leçons qui y sont ajoutées sur le même sujet. Tradeable détermine quel contenu constitue un nouveau cours ou programme portant sur un autre sujet ; ces produits sont indépendants et peuvent être vendus séparément. Le contenu déjà inclus dans votre achat n’est jamais retiré pour être revendu.", "p9.refund": "<b>Le cours n’est pas remboursable.</b> L’accès étant accordé dès le paiement, le paiement du cours n’est pas remboursable, dans la mesure permise par la loi applicable. Consultez la description du contenu du cours avant tout achat.", "p9.length": "<b>Durée d’une séance 1-à-1.</b> Chaque séance dure jusqu’à 60 minutes. Si les sujets abordés sont traités plus tôt, la séance prend fin à ce moment et est réputée entièrement fournie : le temps non utilisé n’est ni remboursé ni reporté sur une autre séance, et la personne qui l’assure n’est pas tenue de la prolonger.", "p9.cancel": "<b>Annulation par l’élève.</b> Si vous annulez au moins 24 heures avant le début prévu, le montant de la séance vous est intégralement remboursé. Si vous annulez plus tard, ou ne vous présentez pas sans prévenir, la séance est réputée fournie ; Tradeable peut, à sa seule discrétion et à titre exceptionnel, accorder un remboursement.", "p9.late": "<b>Retard.</b> La personne qui assure la séance attendra jusqu’à 15 minutes. Passé ce délai, la séance est traitée comme une absence sans préavis. Si vous vous connectez dans ces 15 minutes, la séance se termine tout de même à l’heure prévue.", "p9.mcancel": "<b>Annulation de notre part.</b> Si la personne qui assure la séance l’annule, le montant payé pour celle-ci est intégralement remboursé.", "p9.tech": "<b>Problèmes techniques.</b> Les problèmes liés à votre propre connexion ou à votre équipement ne donnent droit ni à un remboursement ni à une prolongation. Si le problème est imputable à Tradeable ou à la personne qui assure la séance, Tradeable remboursera ou reprogrammera la séance.", "p9.sess": "<b>Nature des séances.</b> La personne qui assure chaque séance enseigne à partir de sa propre expérience. Aucun signal n’est fourni, aucune opération précise n’est recommandée, personne n’opère pour le compte de l’élève ni ne gère de comptes, et la séance peut être interrompue si l’un de ces points est exigé avec insistance.", "p9.rec": "<b>Enregistrement.</b> Tradeable n’enregistre pas les séances de manière habituelle et ne le fera qu’avec votre consentement préalable. Vous ne pouvez pas enregistrer une séance sans le consentement de la personne qui l’assure.", "p9.comm": "<b>Communauté.</b> L’accès est accordé à vie, sous réserve des règles de la communauté. Leur non-respect peut entraîner le retrait de l’accès sans remboursement.", "p9.dispute": "<b>Litiges de paiement.</b> L’ouverture d’une rétrofacturation ou d’un litige de paiement suspend l’accès à tous les avantages achetés jusqu’à sa résolution.", "p9.noprom": "<b>Aucune promesse de résultat.</b> Les séances et les cours sont éducatifs. Ni Tradeable ni les personnes qui assurent les séances et les cours ne garantissent un résultat, un gain ou la réussite d’une évaluation.", "p9.more": "Ces conditions résument les Conditions générales, qui prévalent en cas de divergence.", "p9.link": "Lire les Conditions générales", 
      "p8.label": "Qui enseigne", "p8.gLang": "Anglais · Espagnol", "p8.gSpec": "ICT · OTE (Optimal Trade Entry)", "p8.g1": "Cinq ans sur les marchés.", "p8.g2": "A débuté sur le Forex ; trade aujourd’hui le Nasdaq et le S&P 500.", "p8.g3": "Donne les séances 1-à-1 en anglais et en espagnol.", "p8.mLang": "Espagnol", "p8.mSpec": "ICT · IFVG (Inversion Fair Value Gaps)", "p8.m1": "Un an et demi sur les marchés.", "p8.m2": "Trade le Nasdaq et le S&P 500.", "p8.m3": "Donne les séances 1-à-1 en espagnol.", "p8.note": "Il s’agit de leur parcours personnel, pas d’une promesse : il ne garantit aucun résultat, ni pour eux ni pour les élèves.", 
      "mlock.title": "Mentorat en construction", "mlock.body": "Les achats et les réservations ne sont pas encore ouverts, mais vous pouvez déjà voir comment fonctionnent les programmes.", "mlock.btn": "🔒 En construction", "mlock.admin": "Vue admin · ventes fermées au public : les visiteurs voient cette section « en construction ».", 
      "p7.aLabel": "Programme 01 · Cours enregistré", "p7.aTag": "Notre façon de trader, expliquée de A à Z.", "p7.once": "paiement unique", "p7.a1": "Notre stratégie, notre état d’esprit et notre gestion du risque, en cours enregistrés.", "p7.a2": "Des trades réels en vidéo, avec le pourquoi de chaque décision.", "p7.a3": "Un accès à vie, avec les nouveaux cours que nous ajoutons sur ce thème.", "p7.a4": "Inclut la communauté privée de Tradeable.", "p7.a5": "Laissez vos questions sous chaque cours, nous y répondons.", "p7.aName": "Cours enregistré", "p7.bLabel": "Programme 02 · Mentorat 1-à-1", "p7.bTag": "Une heure avec vous et vos graphiques.", "p7.perSession": "par séance d’1 heure", "p7.b1": "Un appel vidéo privé d’une heure avec Gabriel ou Mauro.", "p7.b2": "Nous passons en revue ensemble vos trades, vos graphiques et vos questions.", "p7.b3": "Une semaine par mois, places limitées : vous choisissez le jour et l’heure.", "p7.b4": "Inclut la communauté privée de Tradeable.", "p7.soon": "Calendrier bientôt disponible", "p7.reassure": "Il s’agit d’un programme éducatif : ce n’est ni du conseil financier ni un service de signaux, et il ne promet aucun résultat. Le trading comporte un risque de perte.", 
      'ma.lockT': 'Le cours enregistré est un achat à part', 'ma.lockB': 'Ta session 1-à-1 te donne un accès à vie à la communauté privée. Les cours enregistrés viennent avec le cours.', 'ma.lockCta': 'Obtenir le cours',
      'ma.imgBig': 'Image trop lourde (8 Mo max).', 'ma.imgNotChart': 'Seules les images liées au trading (graphiques, setups) peuvent être partagées ici.', 'ma.imgFormat': 'Utilise une image PNG, JPG ou WEBP.', 'ma.imgBlocked': 'Cette image ne peut pas être partagée ici.', 'ma.imgUp': 'Envoi…',
      'mco2.rail_paypal': 'PayPal ou carte', 'mco2.rail_crypto': 'USDT (crypto)', 'mco2.rail_stripe': 'Carte', 'mco.waitTitle': 'En attente de ton paiement.', 'mco.waitBody': 'Nous n’avons pas encore reçu la confirmation. Si tu as déjà payé, cette page se met à jour toute seule dans quelques secondes. Les paiements en crypto peuvent prendre quelques minutes à se confirmer sur le réseau.',
      'doctitle': 'Trouve de nouvelles façons de progresser',
      'nav.backApp': '← Retour à l’app',
      'nav.back': '← Retour',
      'legal': 'Contenu éducatif uniquement. Rien ici n’est un conseil financier, une recommandation, un signal ou une garantie de résultats. Le trading comporte un risque substantiel de perte. Tout progrès dépend entièrement de vos propres efforts, décisions et circonstances.',
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      // Page 5 — comment ça marche + le filtre (candidature)
      
      
      
      
      
      
      
      
      'p5.formlabel': 'La candidature',
      'p5.formtitle': 'Dis-nous où tu en es.',
      
      'p5.fprog': 'Qu’est-ce qui t’intéresse ?',
      'p5.progRec': "Cours enregistré",
      'p5.progCalls': "Mentorat 1-à-1",
      'p5.progBoth': 'Les deux',
      'p5.fusername': 'Nom d’utilisateur',
      'p5.fname': 'Nom complet',
      'p5.femail': 'E-mail',
      'p5.fexp': 'Temps de trading',
      'p5.select': 'Sélectionne…',
      'p5.expLt1': 'Moins d’un an',
      'p5.exp13': '1–3 ans',
      'p5.exp3p': 'Plus de 3 ans',
      'p5.fsit': 'Où tu en es aujourd’hui',
      'p5.sitDemo': 'Démo / paper uniquement',
      'p5.sitLive': 'En réel, petite taille',
      'p5.sitFunded': 'Compte financé / prop',
      'p5.sitInc': 'En réel mais irrégulier',
      
      'p5.fgoals': 'Que veux-tu accomplir ? (coche tout ce qui s’applique)',
      'p5.g1': 'Étudier avec une vraie structure',
      'p5.g2': 'Corriger les erreurs récurrentes',
      'p5.g3': 'Me rapprocher de la constance',
      'p5.g4': 'Construire mon plan de trading',
      'p5.g5': 'Maîtriser la psychologie de trading',
      'p5.g6': 'Valider ma stratégie',
      'p5.fstrength': 'Ta plus grande force',
      'p5.fweak': 'Ta plus grande faiblesse',
      'p5.sk1': 'Stratégie',
      'p5.sk2': 'Analyse technique',
      'p5.sk3': 'Psychologie de trading',
      'p5.sk4': 'Gestion du risque',
      'p5.sk5': 'Théorie et concepts',
      'p5.sk6': 'Discipline et constance',
      'p5.fassets': 'Que trades-tu ? (coche tout ce qui s’applique)',
      'p5.as1': 'Futures (indices)',
      'p5.as2': 'Forex',
      'p5.fcountry': 'Pays',
      'p5.phCountry': 'ex. États-Unis',
      'p5.fage': 'Tranche d’âge',
      'p5.fclang': 'Langue des cours et des réunions',
      'p5.fclangCalls': 'Langue des réunions en tête-à-tête',
      "p5.fclangRec": "Langue du cours enregistré",
      'p5.clBoth': 'Les deux',
      'p5.fslot': 'Meilleur moment pour les réunions',
      'p5.sl1': 'Matin',
      'p5.sl2': 'Après-midi',
      'p5.sl3': 'Soir',
      'p5.fsource': 'Comment nous as-tu connus ?',
      'p5.soFriend': 'Un ami / recommandation',
      'p5.soGoogle': 'Recherche Google',
      'p5.soOther': 'Autre',
      'p5.adult': 'Je confirme avoir 18 ans ou plus.',
      'p5.fhours': 'Temps disponible par semaine',
      'p5.hLt5': 'Moins de 5 heures',
      'p5.h510': '5–10 heures',
      'p5.h10p': 'Plus de 10 heures',
      'p5.waiver': 'Je comprends qu’il s’agit d’un programme éducatif. Rien ici n’est un conseil financier, un service de signaux ou une promesse de profit. Tout résultat dépend entièrement de mes propres décisions, efforts et circonstances, et le trading comporte un risque substantiel de perte.',
      'p5.error': 'Merci de remplir tous les champs et d’accepter la déclaration.',
      'p5.throttled': 'Vous avez déjà envoyé une demande. Pour garder la file propre, chaque personne peut en envoyer une toutes les 24 heures — vous pourrez réessayer dans environ {h} h. En cas d’urgence, écrivez-nous depuis la page de contact.',
      'p5.cta': 'Envoyer ma candidature',
      "p5.reassure": "Nous lisons chaque candidature personnellement. Nous ne vous contacterons que par e-mail.",
      // Page 6 — l’offre (/improve/plans)
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      'mcart.selected': 'Sélectionné',
      'mcart.pay': 'Aller au paiement',
      'mcart.login': 'Connecte-toi pour payer',
      'mcart.choose': 'Choisir',
      'mcart.hint': 'Touche un forfait pour le choisir.',
      'mco.eyebrow': 'Mentorat',
      'mco.successTitle': 'C’est validé.',
      'mco.successBody': 'Nous avons reçu ton paiement. On te contacte très vite pour la suite.',
      'mco.enterArea': 'Entrer dans l’espace membres →',
      'mco.doneTitle': 'Sélection enregistrée.',
      'mco.doneBody': 'Ta sélection est enregistrée. Le paiement par carte est en cours d’activation — on te contacte pour le finaliser.',
      'mco.backPlans': '← Retour aux offres',
      'mco2.eyebrow': 'Paiement',
      'mco2.title': 'Vérifie ta commande',
      'mco2.lede': 'Plus qu’une étape. Vérifie les détails et continue vers le paiement sécurisé.',
      'mco2.included': 'Ce qui est inclus',
      'mco2.total': 'Total',
      'mco2.oneTime': 'paiement unique',
      'mco2.pay': 'Continuer vers le paiement',
      'mco2.change': '← Modifier la sélection',
      'mco2.terms': 'J’ai lu et j’accepte les <a href="/terms" target="_blank" rel="noopener">Conditions Générales</a>, y compris les conditions du Programme de Mentorat.',
      'ma.eyebrow': 'Espace membres',
      'ma.title': 'Ton <span class="accent">académie.</span>',
      'ma.watchLive': 'Regarder le live →',
      'ma.tabHome': 'Accueil',
      'ma.tabClasses': 'Cours',
      'ma.tabCommunity': 'Communauté',
      'ma.tabQuestions': "Pose ta question",
      'ma.latest': 'Derniers ajouts',
      'ma.voidModT': 'Pas encore de modules',
      'ma.voidModB': "Le contenu n’a pas encore été publié. Le premier cours apparaîtra ici.",
      'ma.voidNewT': 'Aucun cours publié pour l’instant',
      'ma.voidNewB': "Dès que le premier cours sera mis en ligne, il apparaîtra ici.",
      'ma.voidFoldT': 'Ce module est vide',
      'ma.voidFoldB': "Aucun cours n’a encore été ajouté à ce module.",
      'ma.voidChT': 'Pas encore de canaux',
      'ma.voidChB': "Les canaux de la communauté n’ont pas encore été ouverts.",
      'ma.classesWord': 'cours',
      'ma.allModules': 'Tous les modules',
      'ma.path': 'Ton parcours',
      'ma.notes': 'Mes notes',
      'ma.material': 'Ressources',
      'ma.atMin': 'Minute',
      'ma.useNow': 'Utiliser l’actuelle',
      'ma.notesHelp': "Elles sont privées : personne d’autre ne les voit.",
      'ma.notesPh': 'Tes notes sur ce cours…',
      'ma.save': 'Enregistrer',
      'ma.stamp': 'Insérer la minute',
      'ma.saved': 'Enregistré',
      'ma.progress': 'avancement',
      'ma.hi': 'Salut',
      'ma.classesDone': 'cours terminés',
      'ma.noneYet': 'Ton contenu apparaîtra ici.',
      'ma.stModules': 'modules',
      'ma.stClasses': 'cours',
      'ma.stHours': 'de contenu',
      'ma.stNew': 'nouveau cette semaine',
      'ma.yourQ': 'Ta question',
      'ma.noMaterial': 'Ce cours n’a pas de ressources.',
      'ma.open': 'Ouvrir',
      'ma.get': 'Télécharger',
      'ma.toBoard': 'Copier vers mon Chalkboard',
      'ma.boardOk': 'Copié dans ton Chalkboard en nouvelles diapositives. On l’ouvre ?',
      'ma.boardFail': 'Le tableau n’a pas pu être chargé.',
      'ma.boardFull': 'Il ne reste plus de place dans ce navigateur pour copier le tableau.',
      'ma.noAuto': 'Saisis la minute à la main : le lecteur externe n’indique pas sa position.',
      'ma.modules': 'Modules',
      'ma.continue': 'Reprendre la lecture',
      'ma.channels': 'Canaux',
      'ma.pickChannel': 'Choisis un canal pour commencer à discuter.',
      'ma.msgPh': 'Écris un message…',
      'ma.send': 'Envoyer',
      'ma.askTitle': 'Boîte à questions',
      'ma.qPh': "Pose toutes tes questions sur le contenu…",
      'ma.qSend': 'Envoyer la question',
      'ma.qList': 'Questions et réponses',
      'ma.mentorAnswer': "TRADEABLE",
      'ma.waiting': "En attente d’une réponse…",
      'ma.noQuestions': 'Pas encore de questions.',
      'ma.close': 'Fermer',
      'ma.comments': 'Commentaires',
      'ma.cmtPh': 'Ajoute un commentaire…',
      'ma.firstComment': 'Sois le premier à commenter.',
      'ma.noVideos': 'Pas encore de vidéos — les premiers cours arrivent.',
      'ma.noModules': 'Les modules apparaîtront ici.',
      'ma.noChannels': "Aucun canal n’a encore été ouvert.",
      
      },
    pt: {
      // /improve/plans estilo Aurora (2026-12-18)
      "pa.gCap": "Assim é uma sessão 1 a 1",
      "pa.gHead": "Sessão 1 a 1 · seus gráficos",
      "pa.gMin": "60 MIN",
      "pa.c1": "Sua zona",
      "pa.c2": "Sua entrada",
      "pa.c3": "Seu stop",
      "pa.c4": "Por que aqui?",
      "pa.zone": "SUA ZONA",
      "pa.entry": "ENTRADA",
      "pa.stop": "STOP",
      "pa.who": "MENTOR",
      "pa.q": "Por que você entrou aqui?",
      "pa.cta1": "Escolher por onde começar",
      "pa.note": "Curso gravado ou sessão 1 a 1, <b>$99.99</b> cada.",
      "pa.s1l": "minutos por sessão",
      "pa.s1s": "Uma hora com você e seus gráficos",
      "pa.s2n": "1 a 1",
      "pa.s2l": "videochamada privada",
      "pa.s2s": "Com Gabriel ou com Mauro",
      "pa.s3l": "idiomas",
      "pa.s3s": "Espanhol e inglês",
      "pa.s4l": "acesso ao curso",
      "pa.s4s": "Vitalício, com as aulas novas",
      "pa.forH": "Não é preciso estar indo mal para querer melhorar.",
      "pa.forL": "É para qualquer trader que queira continuar evoluindo:",
      "pa.progE": "Programas",
      "pa.progL": "Pagamento único pelo curso, pagamento por sessão no 1 a 1. Sem assinaturas.",
      "pa.howE": "Como funciona",
      "pa.howH": "O que acontece depois de pagar.",
      "pa.hB": "Mentoria 1 a 1",
      "pa.a1t": "Você paga uma única vez",
      "pa.a1d": "Sem assinatura nem cobranças recorrentes.",
      "pa.a2t": "Você entra na sua área de membros",
      "pa.a2d": "As aulas ficam disponíveis na hora, para assistir no seu ritmo.",
      "pa.a3t": "Perguntas abaixo de cada aula",
      "pa.a3d": "Respondemos ali mesmo, e você entra na comunidade privada.",
      "pa.b1t": "Você escolhe o dia e o horário",
      "pa.b1d": "Dentro da semana de sessões do mês, com vagas limitadas.",
      "pa.b2t": "Uma hora por videochamada",
      "pa.b2d": "Trabalhamos sobre seus trades e seus gráficos, em espanhol ou em inglês.",
      "pa.b3t": "Cancele com 24 horas se precisar",
      "pa.b3d": "E devolvemos o valor integral da sessão.",
      "pa.whoH": "Dois traders, duas formas de explicar.",
      "pa.finH": "Construa seu próprio critério.",
      "pa.finL": "Comece no seu ritmo com o curso, ou traga seus gráficos para uma sessão individual.",
      "pa.finB": "Escolher o curso",
      "pa.finG": "Ver a sessão 1 a 1",
      "p10.forLead": "Não é preciso estar indo mal para querer melhorar. É para qualquer trader que queira continuar evoluindo:",
      "p10.notLine": "<b>Não é para você</b> se procura sinais ou alguém que opere por você.",
      "p7.aBadge": "Acesso imediato",
      "p7.bBadge": "Vagas limitadas",
      "p10.metSub": "A trajetória, a especialidade e o idioma em que cada um ensina.",
      "p9.sub": "Inclui a política de reembolso do curso e a de cancelamento das sessões 1 a 1.",
      "p10.f1t": "Você está começando",
      "p10.f1d": "Quer aprender sobre uma base sólida desde o primeiro dia.",
      "p10.f2t": "Já opera há algum tempo",
      "p10.f2d": "Tem experiência e quer refinar o seu método.",
      "p10.f3t": "Passa por uma fase ruim",
      "p10.f3d": "Quer entender o que está falhando e como corrigir.",
      "p10.f4t": "Está indo bem",
      "p10.f4d": "Quer consolidar o que funciona e ir além.",
      "p10.f5t": "Busca entradas mais precisas",
      "p10.f5d": "Quer entender o que separa seus trades vencedores dos perdedores.",
      "p10.f6t": "Trabalha a gestão de risco",
      "p10.f6d": "Quer gerenciar o risco com um plano claro e coerente.",
      "p10.f7t": "Procura uma comunidade",
      "p10.f7d": "Quer fazer parte de uma comunidade ativa de traders.",
      "p10.f8t": "Gosta de outros pontos de vista",
      "p10.f8d": "Quer conhecer outros traders e comparar a sua forma de operar.",
      "p10.i1a": "Entender uma estratégia é uma coisa. <span>Aplicá-la com consistência, operação após operação, é outra bem diferente.</span>",
      "p10.i1b": "Esteja você começando, passando por uma fase ruim ou com bons resultados que quer levar mais longe, a diferença quase sempre está nos mesmos três pontos:",
      "p10.c1": "Como você executa",
      "p10.c2": "Como gerencia o risco",
      "p10.c3": "Como reage à pressão",
      "p10.i1": "Entender uma estratégia é uma coisa; aplicá-la com consistência, operação após operação, é outra bem diferente. Quando os resultados não refletem o que você sabe, a causa raramente está no que falta aprender: costuma estar em como você executa, como gerencia o risco ou como reage à pressão do momento.",
      "p10.i2": "Fechar essa distância leva <b>anos de estudo, de testes e de erros</b>, e a maioria dos traders faz isso sozinha. Nós decidimos <b>documentar o nosso caminho</b>: a estratégia que aplicamos, como gerenciamos o risco, como trabalhamos a mentalidade e o raciocínio por trás de cada decisão, explicados do início ao fim.",
      "p10.i3": "<b>Não se trata de copiar como operamos, mas de entender por que operamos assim.</b> No curso gravado explicamos no seu ritmo; nas sessões individuais trabalhamos sobre os seus próprios gráficos, para que você construa o seu próprio critério.",
      "p10.forT": "Para quem é?",
      "p10.for1": "Você já conhece o básico e mesmo assim repete os mesmos erros.",
      "p10.for2": "Você sabe o que tem que fazer, mas na hora de executar hesita ou quebra as próprias regras.",
      "p10.for3": "Você quer entender o porquê de cada decisão, não copiar a de outra pessoa.",
      "p10.notT": "Não é para você se…",
      "p10.not1": "Você procura sinais ou alguém que opere por você.",
      "p10.not2": "Você espera resultados garantidos ou um atalho.",
      "p10.not3": "Você não está disposto a revisar os próprios trades com honestidade.",
      "p5.clEs": "Espanhol",
      "p5.clEn": "Inglês",
      "p10.eyebrow": "Mentorias Tradeable",
      "p10.title": "Saber o que fazer não é o mesmo que <span class=\"accent\">fazer.</span>",
      "p10.lead": "Escolha por onde começar.",
      "p10.metTitle": "Quem ensina?",
      "p10.metBtn": "Conheça Gabriel e Mauro",
      "p7.a6": "Sem reembolso: o acesso é imediato.",
      "p7.b6": "Cancelando com pelo menos 24 horas de antecedência, você recebe seu dinheiro de volta.",
      "p11.eyebrow": "Mentorias Tradeable",
      "p11.title": "Quem <span class=\"accent\">ensina.</span>",
      "p11.formLead": "Tem interesse em uma sessão 1/1? Com isto, nós a preparamos de acordo com o seu nível. Para o curso, não é necessário.",
      "p11.doneTitle": "Inscrição recebida.",
      "p11.doneBody": "Analisamos cada inscrição pessoalmente e responderemos por e-mail.",
      "p11.doneBack": "Voltar aos programas",
      "p7.b5": "Em espanhol ou inglês, conforme quem conduz a sessão.", "p9.lang": "<b>Idiomas.</b> As sessões 1 a 1 são ministradas somente em espanhol ou em inglês, no idioma indicado no perfil de quem conduz a sessão que você reservar. O idioma de uma sessão não é motivo de reembolso. O curso e a comunidade estão em espanhol e/ou inglês.", "p9.life": "<b>O que significa «vitalício».</b> O acesso dura enquanto sua conta permanecer ativa e a Tradeable operar o curso ou a comunidade. Se algum deles for descontinuado definitivamente, você será avisado com pelo menos 30 dias de antecedência.", 
      "mco2.waiver": "Solicito o acesso imediato ao curso e reconheço que, uma vez concedido o acesso, perco o direito de arrependimento e o pagamento não é reembolsável, na medida permitida pela lei aplicável.",
      "p9.title": "Condições essenciais — leia antes de comprar", "p9.course": "<b>Curso gravado.</b> O acesso é pessoal e intransferível, e o conteúdo só pode ser visto dentro da plataforma. Não é permitido baixá-lo, gravá-lo, reproduzi-lo nem compartilhá-lo.", "p9.scope": "<b>Alcance do curso.</b> O pagamento cobre este curso e as aulas adicionadas a ele sobre o mesmo tema. A Tradeable determina qual conteúdo constitui um curso ou programa novo de outro tema; esses produtos são independentes e podem ser vendidos separadamente. O conteúdo já incluído na sua compra nunca é retirado para ser vendido novamente.", "p9.refund": "<b>O curso não tem reembolso.</b> Como o acesso é concedido imediatamente após o pagamento, o pagamento do curso não é reembolsável, na medida permitida pela lei aplicável. Revise a descrição do conteúdo do curso antes de comprar.", "p9.length": "<b>Duração da sessão 1 a 1.</b> Cada sessão dura até 60 minutos. Se os temas levantados forem resolvidos antes, a sessão termina nesse momento e é considerada prestada integralmente: o tempo não utilizado não é reembolsado nem transferido para outra sessão, e quem a conduz não é obrigado a prolongá-la.", "p9.cancel": "<b>Cancelamento pelo aluno.</b> Se você cancelar com pelo menos 24 horas de antecedência do início previsto, o valor da sessão é reembolsado integralmente. Se cancelar depois, ou não comparecer sem aviso, a sessão é considerada prestada; a Tradeable poderá, a seu exclusivo critério e em caráter excepcional, conceder um reembolso.", "p9.late": "<b>Atraso.</b> Quem conduz a sessão aguardará até 15 minutos. Depois disso, a sessão será tratada como ausência sem aviso. Se você entrar dentro desses 15 minutos, a sessão termina mesmo assim no horário previsto.", "p9.mcancel": "<b>Cancelamento da nossa parte.</b> Se quem conduz a sessão a cancelar, o valor pago por ela é reembolsado integralmente.", "p9.tech": "<b>Falhas técnicas.</b> Problemas da sua própria conexão ou equipamento não dão direito a reembolso nem a prorrogação. Se a falha for atribuível à Tradeable ou a quem conduz a sessão, a Tradeable reembolsará ou reagendará a sessão.", "p9.sess": "<b>Natureza das sessões.</b> Quem conduz cada sessão ensina a partir da própria experiência. Não são fornecidos sinais, não são recomendadas operações específicas, ninguém opera em nome do aluno nem administra contas, e a sessão pode ser encerrada se houver insistência em qualquer um desses pontos.", "p9.rec": "<b>Gravação.</b> A Tradeable não grava as sessões de forma habitual e só o fará com o seu consentimento prévio. Você não pode gravar uma sessão sem o consentimento de quem a conduz.", "p9.comm": "<b>Comunidade.</b> O acesso é vitalício, sujeito às regras da comunidade. O descumprimento pode levar à retirada do acesso sem reembolso.", "p9.dispute": "<b>Disputas de pagamento.</b> A abertura de um estorno ou de uma disputa de pagamento suspende o acesso a todos os benefícios adquiridos até que seja resolvida.", "p9.noprom": "<b>Sem promessa de resultados.</b> As sessões e as aulas são educativas. Nem a Tradeable nem quem conduz as sessões e as aulas garante resultado, lucro ou aprovação em qualquer avaliação.", "p9.more": "Estas condições resumem os Termos e Condições, que prevalecem em caso de divergência.", "p9.link": "Ler os Termos e Condições", 
      "p8.label": "Quem ensina", "p8.gLang": "Inglês · Espanhol", "p8.gSpec": "ICT · OTE (Optimal Trade Entry)", "p8.g1": "Cinco anos nos mercados.", "p8.g2": "Começou no Forex; hoje opera o Nasdaq e o S&P 500.", "p8.g3": "Ministra as sessões 1 a 1 em inglês e espanhol.", "p8.mLang": "Espanhol", "p8.mSpec": "ICT · IFVG (Inversion Fair Value Gaps)", "p8.m1": "Um ano e meio nos mercados.", "p8.m2": "Opera o Nasdaq e o S&P 500.", "p8.m3": "Ministra as sessões 1 a 1 em espanhol.", "p8.note": "É a trajetória pessoal deles, não uma promessa: não garante resultados, nem deles nem dos alunos.", 
      "mlock.title": "Mentorias em construção", "mlock.body": "Ainda não é possível comprar nem reservar, mas você já pode ver como funcionam.", "mlock.btn": "🔒 Em construção", "mlock.admin": "Visão de admin · vendas fechadas ao público: os visitantes veem esta seção “em construção”.", 
      "p7.aLabel": "Programa 01 · Curso gravado", "p7.aTag": "Como operamos, explicado do início ao fim.", "p7.once": "pagamento único", "p7.a1": "Nossa estratégia, nosso mindset e nossa gestão de risco, em aulas gravadas.", "p7.a2": "Trades reais em vídeo, com o porquê de cada decisão.", "p7.a3": "Acesso vitalício, com as novas aulas que adicionarmos sobre este tema.", "p7.a4": "Inclui a comunidade privada da Tradeable.", "p7.a5": "Deixe suas perguntas abaixo de cada aula e a gente responde.", "p7.aName": "Curso gravado", "p7.bLabel": "Programa 02 · Mentoria 1 a 1", "p7.bTag": "Uma hora com você e seus gráficos.", "p7.perSession": "por sessão de 1 hora", "p7.b1": "Videochamada privada de uma hora com Gabriel ou com Mauro.", "p7.b2": "Revisamos juntos seus trades, seus gráficos e suas dúvidas.", "p7.b3": "Uma semana por mês e vagas limitadas: você escolhe o dia e o horário.", "p7.b4": "Inclui a comunidade privada da Tradeable.", "p7.soon": "Calendário em breve", "p7.reassure": "É um programa educativo: não é consultoria financeira nem sinais, e não promete resultados. Operar envolve risco de perda.", 
      'ma.lockT': 'O curso gravado é uma compra à parte', 'ma.lockB': 'Sua mentoria 1 a 1 te dá acesso vitalício à comunidade privada. As aulas gravadas vêm com o curso.', 'ma.lockCta': 'Obter o curso',
      'ma.imgBig': 'Imagem grande demais (máx. 8 MB).', 'ma.imgNotChart': 'Aqui só se compartilham imagens de trading (gráficos, setups).', 'ma.imgFormat': 'Use uma imagem PNG, JPG ou WEBP.', 'ma.imgBlocked': 'Esta imagem não pode ser compartilhada aqui.', 'ma.imgUp': 'Enviando…',
      'mco2.rail_paypal': 'PayPal ou cartão', 'mco2.rail_crypto': 'USDT (cripto)', 'mco2.rail_stripe': 'Cartão', 'mco.waitTitle': 'Aguardando seu pagamento.', 'mco.waitBody': 'Ainda não recebemos a confirmação. Se você já pagou, esta página se atualiza sozinha em alguns segundos. Pagamentos em cripto podem levar alguns minutos para confirmar na rede.',
      'doctitle': 'Encontre novas formas de evoluir',
      'nav.backApp': '← Voltar ao app',
      'nav.back': '← Voltar',
      'legal': 'Apenas conteúdo educativo. Nada aqui é aconselhamento financeiro, uma recomendação, um sinal ou uma garantia de resultados. Operar envolve risco substancial de perda. Qualquer progresso depende inteiramente do seu próprio esforço, decisões e circunstâncias.',
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      // Página 5 — como funciona + o filtro (inscrição)
      
      
      
      
      
      
      
      
      'p5.formlabel': 'A inscrição',
      'p5.formtitle': 'Conte onde você está.',
      
      'p5.fprog': 'O que interessa a você?',
      'p5.progRec': "Curso gravado",
      'p5.progCalls': "Mentoria 1 a 1",
      'p5.progBoth': 'Os dois',
      'p5.fusername': 'Nome de usuário',
      'p5.fname': 'Nome completo',
      'p5.femail': 'E-mail',
      'p5.fexp': 'Tempo operando',
      'p5.select': 'Selecione…',
      'p5.expLt1': 'Menos de um ano',
      'p5.exp13': '1–3 anos',
      'p5.exp3p': 'Mais de 3 anos',
      'p5.fsit': 'Onde você está agora',
      'p5.sitDemo': 'Só demo / paper',
      'p5.sitLive': 'Em conta real, tamanho pequeno',
      'p5.sitFunded': 'Conta de mesa / prop',
      'p5.sitInc': 'Em real, mas inconsistente',
      
      'p5.fgoals': 'O que você quer alcançar? (marque todas que se apliquem)',
      'p5.g1': 'Estudar com estrutura de verdade',
      'p5.g2': 'Corrigir erros recorrentes',
      'p5.g3': 'Chegar mais perto da consistência',
      'p5.g4': 'Construir meu plano de trading',
      'p5.g5': 'Dominar o psicotrading',
      'p5.g6': 'Validar minha estratégia',
      'p5.fstrength': 'Sua maior força',
      'p5.fweak': 'Sua maior fraqueza',
      'p5.sk1': 'Estratégia',
      'p5.sk2': 'Análise técnica',
      'p5.sk3': 'Psicotrading',
      'p5.sk4': 'Gestão de risco',
      'p5.sk5': 'Teoria e conceitos',
      'p5.sk6': 'Disciplina e consistência',
      'p5.fassets': 'O que você opera? (marque todas que se apliquem)',
      'p5.as1': 'Futuros (índices)',
      'p5.as2': 'Forex',
      'p5.fcountry': 'País',
      'p5.phCountry': 'ex. Estados Unidos',
      'p5.fage': 'Faixa etária',
      'p5.fclang': 'Idioma das aulas e reuniões',
      'p5.fclangCalls': 'Idioma das reuniões um a um',
      "p5.fclangRec": "Idioma do curso gravado",
      'p5.clBoth': 'Os dois',
      'p5.fslot': 'Melhor horário para as reuniões',
      'p5.sl1': 'Manhã',
      'p5.sl2': 'Tarde',
      'p5.sl3': 'Noite',
      'p5.fsource': 'Como você nos conheceu?',
      'p5.soFriend': 'Um amigo / indicação',
      'p5.soGoogle': 'Busca no Google',
      'p5.soOther': 'Outro',
      'p5.adult': 'Confirmo que tenho 18 anos ou mais.',
      'p5.fhours': 'Tempo disponível por semana',
      'p5.hLt5': 'Menos de 5 horas',
      'p5.h510': '5–10 horas',
      'p5.h10p': 'Mais de 10 horas',
      'p5.waiver': 'Entendo que este é um programa educativo. Nada nele é aconselhamento financeiro, serviço de sinais ou promessa de lucro. Qualquer resultado depende inteiramente das minhas próprias decisões, esforço e circunstâncias, e operar envolve risco substancial de perda.',
      'p5.error': 'Preencha todos os campos e aceite a declaração.',
      'p5.throttled': 'Você já enviou uma solicitação. Para manter a fila organizada, cada pessoa pode enviar uma a cada 24 horas — você pode tentar de novo em cerca de {h} h. Se for urgente, escreva para nós pela página de contato.',
      'p5.cta': 'Enviar inscrição',
      "p5.reassure": "Lemos cada inscrição pessoalmente. Só entraremos em contato por e-mail.",
      // Página 6 — a oferta (/improve/plans)
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      'mcart.selected': 'Selecionado',
      'mcart.pay': 'Ir para o pagamento',
      'mcart.login': 'Entre para pagar',
      'mcart.choose': 'Escolher',
      'mcart.hint': 'Toque em um pacote para escolher.',
      'mco.eyebrow': 'Mentoria',
      'mco.successTitle': 'Você entrou!',
      'mco.successBody': 'Recebemos o seu pagamento. Entraremos em contato em breve com os próximos passos.',
      'mco.enterArea': 'Entrar na área de membros →',
      'mco.doneTitle': 'Seleção salva.',
      'mco.doneBody': 'Sua seleção está registrada. O pagamento com cartão está sendo ativado — entraremos em contato para concluí-lo.',
      'mco.backPlans': '← Voltar aos planos',
      'mco2.eyebrow': 'Pagamento',
      'mco2.title': 'Revise seu pedido',
      'mco2.lede': 'Falta só um passo. Revise os detalhes e continue para o pagamento seguro.',
      'mco2.included': 'O que está incluído',
      'mco2.total': 'Total',
      'mco2.oneTime': 'pagamento único',
      'mco2.pay': 'Continuar para o pagamento',
      'mco2.change': '← Trocar a seleção',
      'mco2.terms': 'Li e aceito os <a href="/terms" target="_blank" rel="noopener">Termos e Condições</a>, incluindo os termos do Programa de Mentoria.',
      'ma.eyebrow': 'Área de membros',
      'ma.title': 'Sua <span class="accent">academia.</span>',
      'ma.watchLive': 'Assistir ao vivo →',
      'ma.tabHome': 'Início',
      'ma.tabClasses': 'Aulas',
      'ma.tabCommunity': 'Comunidade',
      'ma.tabQuestions': "Faça sua pergunta",
      'ma.latest': 'Últimos envios',
      'ma.voidModT': 'Ainda não há módulos',
      'ma.voidModB': "O material ainda não foi publicado. Assim que a primeira aula subir, ela aparece aqui.",
      'ma.voidNewT': 'Ainda não há aulas publicadas',
      'ma.voidNewB': "Assim que a primeira aula subir, ela vai aparecer aqui.",
      'ma.voidFoldT': 'Este módulo está vazio',
      'ma.voidFoldB': "Este módulo ainda não tem aulas.",
      'ma.voidChT': 'Ainda não há canais',
      'ma.voidChB': "Os canais da comunidade ainda não foram abertos.",
      'ma.classesWord': 'aulas',
      'ma.allModules': 'Todos os módulos',
      'ma.path': 'Sua trilha',
      'ma.notes': 'Minhas anotações',
      'ma.material': 'Material',
      'ma.atMin': 'Minuto',
      'ma.useNow': 'Usar o atual',
      'ma.notesHelp': "São privadas: ninguém mais as vê.",
      'ma.notesPh': 'Suas anotações desta aula…',
      'ma.save': 'Salvar',
      'ma.stamp': 'Inserir minuto',
      'ma.saved': 'Salvo',
      'ma.progress': 'progresso',
      'ma.hi': 'Olá',
      'ma.classesDone': 'aulas concluídas',
      'ma.noneYet': 'Seu material vai aparecer aqui.',
      'ma.stModules': 'módulos',
      'ma.stClasses': 'aulas',
      'ma.stHours': 'de material',
      'ma.stNew': 'novo esta semana',
      'ma.yourQ': 'Sua pergunta',
      'ma.noMaterial': 'Esta aula não tem material de apoio.',
      'ma.open': 'Abrir',
      'ma.get': 'Baixar',
      'ma.toBoard': 'Copiar para o meu Chalkboard',
      'ma.boardOk': 'Copiado para o seu Chalkboard como novos slides. Abrir agora?',
      'ma.boardFail': 'Não foi possível carregar o quadro.',
      'ma.boardFull': 'Não há espaço neste navegador para copiar o quadro.',
      'ma.noAuto': 'Digite o minuto à mão: o player externo não informa a posição.',
      'ma.modules': 'Módulos',
      'ma.continue': 'Continuar assistindo',
      'ma.channels': 'Canais',
      'ma.pickChannel': 'Escolha um canal para começar a conversar.',
      'ma.msgPh': 'Escreva uma mensagem…',
      'ma.send': 'Enviar',
      'ma.askTitle': 'Caixa de perguntas',
      'ma.qPh': "Pergunte o que quiser sobre o material…",
      'ma.qSend': 'Enviar pergunta',
      'ma.qList': 'Perguntas e respostas',
      'ma.mentorAnswer': "TRADEABLE",
      'ma.waiting': "Aguardando resposta…",
      'ma.noQuestions': 'Ainda não há perguntas.',
      'ma.close': 'Fechar',
      'ma.comments': 'Comentários',
      'ma.cmtPh': 'Adicione um comentário…',
      'ma.firstComment': 'Seja o primeiro a comentar.',
      'ma.noVideos': 'Ainda não há vídeos — as primeiras aulas estão a caminho.',
      'ma.noModules': 'Os módulos aparecerão aqui.',
      'ma.noChannels': "Nenhum canal foi aberto ainda.",
      
      
    }
  };

  function getLang() {
    try { var s = localStorage.getItem('scalpel_lang'); if (s && T[s]) return s; } catch (e) {}
    return 'en';
  }

  function apply(lang) {
    if (!T[lang]) lang = 'en';
    var d = T[lang];
    document.documentElement.setAttribute('lang', lang);
    if (d['doctitle']) document.title = d['doctitle'];
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var k = el.getAttribute('data-i18n');
      if (d[k] != null) el.textContent = d[k];
    });
    document.querySelectorAll('[data-i18n-html]').forEach(function (el) {
      var k = el.getAttribute('data-i18n-html');
      if (d[k] != null) el.innerHTML = d[k];
    });
    document.querySelectorAll('[data-i18n-ph]').forEach(function (el) {
      var k = el.getAttribute('data-i18n-ph');
      if (d[k] != null) el.setAttribute('placeholder', d[k]);
    });
    document.querySelectorAll('.lang-switch [data-lang]').forEach(function (b) {
      b.classList.toggle('active', b.getAttribute('data-lang') === lang);
    });
    try { localStorage.setItem('scalpel_lang', lang); } catch (e) {}
    // Mirror the choice into a cookie so the server can localize emails.
    try { document.cookie = 'scalpel_lang=' + lang + ';path=/;max-age=31536000;samesite=Lax'; } catch (e) {}
  }

  function init() {
    apply(getLang());
    document.querySelectorAll('.lang-switch [data-lang]').forEach(function (b) {
      b.addEventListener('click', function () { apply(b.getAttribute('data-lang')); });
    });
  }

  // Minimal API for pages that need to re-render after a dynamic change
  // (e.g. the application form's conditional "language for…" label).
  window.ImproveI18N = { apply: apply, current: getLang, dict: T };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
