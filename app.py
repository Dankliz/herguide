from flask import Flask, render_template_string

app = Flask(__name__)

STYLE = """
<style>
  :root {
    --wine: #6e303e;
    --wine-dark: #48232c;
    --brown: #59443e;
    --pink: #f3dfe3;
    --pink-light: #fbf4f3;
    --cream: #fffaf6;
    --text: #372a29;
    --muted: #806f6c;
    --white: #ffffff;
    --alert: #f8eeee;
    --alert-border: #d7aeb3;
  }

  * { box-sizing: border-box; }

  body {
    min-height: 100vh;
    margin: 0;
    color: var(--text);
    background:
      radial-gradient(ellipse at 75% 20%, #f4e3e4 0, transparent 35%),
      var(--cream);
    font-family: Arial, Helvetica, sans-serif;
  }

  .page {
    width: min(1180px, 90%);
    min-height: 100vh;
    margin: 0 auto;
    padding: 28px 0 22px;
    display: flex;
    flex-direction: column;
  }

  header {
    display: flex;
    align-items: center;
    gap: 12px;
  }

  .logo-mark {
    width: 38px;
    height: 38px;
    display: grid;
    place-items: center;
    border-radius: 50% 50% 50% 10px;
    color: var(--white);
    background: var(--wine);
    font: 22px Georgia, serif;
  }

  .logo {
    color: var(--wine-dark);
    font: 700 27px Georgia, "Times New Roman", serif;
    text-decoration: none;
  }

  main { flex: 1; }

  .home-layout {
    display: grid;
    grid-template-columns: minmax(0, 1fr) minmax(380px, 480px);
    gap: clamp(45px, 8vw, 120px);
    align-items: start;
    margin: 40px auto 60px;
  }

  .intro { padding-top: 4px; max-width: 600px; }

  .eyebrow {
    margin: 0 0 15px;
    color: #a36a74;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
  }

  h1, h2, h3 {
    color: var(--wine-dark);
    font-family: Georgia, "Times New Roman", serif;
  }

  h1 {
    margin: 0;
    font-size: clamp(42px, 6vw, 70px);
    font-weight: 400;
    line-height: 1.04;
    letter-spacing: -1.8px;
  }

  .intro-text {
    max-width: 475px;
    margin: 22px 0 30px;
    color: var(--brown);
    font-size: 17px;
    line-height: 1.7;
  }

  .quick-links {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
  }

  .quick-button {
    min-height: 49px;
    padding: 0 20px;
    border: 1px solid var(--wine);
    border-radius: 4px;
    color: var(--white);
    background: var(--wine);
    font: inherit;
    font-size: 14px;
  }

  a.quick-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    text-decoration: none;
  }

  .quick-button.outline {
    color: var(--wine);
    background: transparent;
  }

  .library-menu {
    display: flex;
    flex-direction: column;
    gap: 18px;
    transform: translateY(-30px);
  }

  .menu-button {
    min-height: 220px;
    width: 100%;
    padding: 32px;
    border: 1px solid #ead3d5;
    border-radius: 5px;
    color: var(--wine-dark);
    background: var(--pink-light);
    text-align: left;
    font: inherit;
  }

  a.menu-button {
    display: flex;
    flex-direction: column;
    justify-content: center;
    text-decoration: none;
    cursor: pointer;
    transition: transform 180ms ease, background 180ms ease;
  }

  a.menu-button:hover {
    transform: translateX(-4px);
    background: var(--pink);
  }

  .menu-button .number {
    display: block;
    margin-bottom: 16px;
    color: #a66d77;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
  }

  .menu-button .button-title {
    display: block;
    font: 28px/1.3 Georgia, "Times New Roman", serif;
  }

  .menu-button .button-subtitle {
    display: block;
    margin-top: 12px;
    color: var(--muted);
    font-size: 16px;
  }

  .content-page {
    max-width: 920px;
    margin: 42px auto 60px;
  }

  .back-link {
    display: inline-block;
    margin-bottom: 24px;
    color: var(--wine);
    text-decoration: none;
    font-size: 14px;
  }

  .back-link:hover { text-decoration: underline; }

  .content-page h1 {
    margin-bottom: 18px;
    font-size: clamp(38px, 5vw, 58px);
  }

  .lead {
    color: var(--brown);
    font-size: 17px;
    line-height: 1.7;
  }

  .info-note {
    margin: 18px 0 28px;
    padding: 15px 18px;
    border: 1px solid #eadcda;
    border-radius: 4px;
    color: var(--muted);
    background: rgba(255,255,255,.45);
    font-size: 13px;
    line-height: 1.6;
  }

  .important {
    margin: 25px 0;
    padding: 22px 24px;
    border-left: 4px solid #bd8790;
    border-radius: 4px;
    background: #f7e9eb;
  }

  .important h2 {
    margin: 0 0 12px;
    font-size: 23px;
  }

  .important ul {
    margin: 8px 0 0;
    padding-left: 21px;
    line-height: 1.65;
  }

  .phases-title {
    margin: 42px 0 18px;
    font-size: 31px;
  }

  .phase-card {
    margin: 16px 0;
    padding: 23px 25px;
    border: 1px solid #eadcda;
    border-radius: 5px;
    background: rgba(255,255,255,.58);
    line-height: 1.65;
    scroll-margin-top: 20px;
  }

  .phase-card h2,
  .phase-card h3 {
    margin: 0 0 14px;
    font-size: 23px;
  }

  .phase-card p { margin: 9px 0; }

  .phase-card strong,
  .doctor-card strong { color: var(--wine-dark); }

  .warning {
    margin-top: 14px;
    padding: 13px 15px;
    border-left: 3px solid var(--alert-border);
    border-radius: 3px;
    background: var(--alert);
    line-height: 1.6;
  }

  .doctor-grid,
  .knowledge-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 16px;
    margin-top: 24px;
  }

  .doctor-card,
  .knowledge-card {
    padding: 22px;
    border: 1px solid #eadcda;
    border-radius: 5px;
    background: rgba(255,255,255,.65);
    line-height: 1.65;
  }

  .doctor-card h2,
  .knowledge-card h2 {
    margin: 0 0 12px;
    font-size: 23px;
  }

  .doctor-card p { margin: 10px 0; }

  .doctor-card ul {
    margin: 8px 0 0;
    padding-left: 21px;
  }

  .doctor-card li { margin: 7px 0; }

  .knowledge-card {
    display: block;
    color: var(--text);
    text-decoration: none;
    transition: transform 180ms ease, background 180ms ease;
  }

  .knowledge-card:hover {
    transform: translateY(-3px);
    background: var(--pink-light);
  }

  .knowledge-card h2 { color: var(--wine-dark); }

  .knowledge-card p {
    margin: 0;
    color: var(--muted);
  }

  .faq-list { margin-top: 20px; }

  .faq-list details {
    margin: 12px 0;
    padding: 17px 19px;
    border: 1px solid #eadcda;
    border-radius: 5px;
    background: rgba(255,255,255,.65);
    line-height: 1.65;
  }

  .faq-list summary {
    color: var(--wine-dark);
    font-weight: 700;
    cursor: pointer;
  }

  .faq-list details p { margin: 12px 0 0; }

  .urgent-note {
    margin: 24px 0;
    padding: 18px 20px;
    border-left: 4px solid #a94d59;
    border-radius: 4px;
    background: var(--alert);
    line-height: 1.65;
  }

  footer {
    padding-top: 18px;
    border-top: 1px solid #eadcda;
    color: var(--muted);
    font-size: 11px;
    line-height: 1.6;
  }

  @media (max-width: 720px) {
    .page { width: 88%; }

    .home-layout {
      grid-template-columns: 1fr;
      gap: 32px;
      margin-top: 35px;
    }

    .intro { grid-row: 1; }

    .library-menu {
      grid-row: 2;
      transform: none;
    }

    .menu-button { min-height: 180px; }

    .doctor-grid,
    .knowledge-grid { grid-template-columns: 1fr; }
  }

  @media (max-width: 420px) {
    .quick-links { flex-direction: column; }
    .quick-button { width: 100%; }
    .menu-button { padding: 24px; }
    .menu-button .button-title { font-size: 23px; }
    .phase-card, .doctor-card, .knowledge-card { padding: 17px; }
  }
</style>
"""

HOME_PAGE = """
<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>HerGuide — женское здоровье</title>
  {{ style|safe }}
</head>
<body>
  <div class="page">
    <header>
      <div class="logo-mark">h</div>
      <a class="logo" href="/">HerGuide</a>
    </header>

    <main class="home-layout">
      <section class="intro">
        <p class="eyebrow">Библиотека о женском здоровье</p>
        <h1>Знания, которым можно доверять</h1>
        <p class="intro-text">
          HerGuide — пространство с понятной информацией о цикле,
          самочувствии и заботе о себе. Без мифов и сложных слов.
        </p>

        <div class="quick-links">
          <a class="quick-button" href="/faq">
            Часто задаваемые вопросы
          </a>
          <a class="quick-button outline" href="/knowledge">
            База знаний
          </a>
        </div>
      </section>

      <nav class="library-menu" aria-label="Разделы библиотеки">
        <a class="menu-button" href="/block1">
          <span class="number">Раздел 01</span>
          <span class="button-title">База: Цикл без мифов</span>
          <span class="button-subtitle">О цикле и его фазах</span>
        </a>

        <a class="menu-button" href="/block2">
          <span class="number">Раздел 02</span>
          <span class="button-title">Навигатор самочувствия</span>
          <span class="button-subtitle">Норма vs тревожный сигнал</span>
        </a>

        <a class="menu-button" href="/block3">
          <span class="number">Раздел 03</span>
          <span class="button-title">Навигатор по врачам</span>
          <span class="button-subtitle">К какому специалисту обратиться?</span>
        </a>
      </nav>
    </main>

    <footer>
      Информация на сайте носит ознакомительный характер и не заменяет
      консультацию врача или медицинскую диагностику.
    </footer>
  </div>
</body>
</html>
"""

KNOWLEDGE_PAGE = """
<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>База знаний — HerGuide</title>
  {{ style|safe }}
</head>
<body>
  <div class="page">
    <header>
      <div class="logo-mark">h</div>
      <a class="logo" href="/">HerGuide</a>
    </header>

    <main class="content-page">
      <a class="back-link" href="/">← На главную</a>
      <p class="eyebrow">HerGuide · Оглавление</p>
      <h1>База знаний</h1>
      <p class="lead">
        Выбери тему — сайт откроет нужный раздел и прокрутит страницу
        к соответствующему материалу.
      </p>

      <div class="knowledge-grid">
        <a class="knowledge-card" href="/block1#cycle-basics">
          <h2>Что такое менструальный цикл?</h2>
          <p>Основы цикла и как считать его дни.</p>
        </a>

        <a class="knowledge-card" href="/block1#phases">
          <h2>Фазы цикла</h2>
          <p>Менструация, фолликулярная фаза, овуляция и лютеиновая фаза.</p>
        </a>

        <a class="knowledge-card" href="/block1#irregular-cycle">
          <h2>Если цикл нерегулярный</h2>
          <p>Когда стоит записаться на консультацию и что отслеживать.</p>
        </a>

        <a class="knowledge-card" href="/block2#signals">
          <h2>Норма и тревожные сигналы</h2>
          <p>На какие изменения самочувствия обратить внимание.</p>
        </a>

        <a class="knowledge-card" href="/block2#care">
          <h2>Бережная забота о себе</h2>
          <p>Идеи, как учитывать своё самочувствие в течение цикла.</p>
        </a>

        <a class="knowledge-card" href="/block3">
          <h2>К какому врачу обратиться?</h2>
          <p>Навигатор по специалистам и симптомам.</p>
        </a>

        <a class="knowledge-card" href="/faq">
          <h2>Часто задаваемые вопросы</h2>
          <p>Ответы на популярные вопросы о цикле и визите к врачу.</p>
        </a>
      </div>
    </main>

    <footer>
      Материалы носят ознакомительный характер и не заменяют консультацию врача.
    </footer>
  </div>
</body>
</html>
"""

BLOCK1_PAGE = """
<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Цикл без мифов — HerGuide</title>
  {{ style|safe }}
</head>
<body>
  <div class="page">
    <header>
      <div class="logo-mark">h</div>
      <a class="logo" href="/">HerGuide</a>
    </header>

    <main class="content-page">
      <a class="back-link" href="/knowledge">← К оглавлению базы знаний</a>
      <p class="eyebrow">Раздел 01 · Для подростков</p>
      <h1>База: Цикл без мифов</h1>

      <section class="phase-card" id="cycle-basics">
        <h2>Что такое менструальный цикл?</h2>
        <p>
          Менструальный цикл — это изменения в организме от первого дня
          одной менструации до первого дня следующей. Продолжительность
          и ощущения у разных людей могут различаться.
        </p>
        <p>
          В первые годы после начала менструаций цикл может быть нерегулярным.
          Записи дат и изменений самочувствия могут помочь заметить особенности
          цикла и рассказать о них врачу.
        </p>
      </section>

      <section class="important" id="irregular-cycle">
        <h2>Если цикл нерегулярный</h2>
        <ul>
          <li>Отмечай даты начала менструаций и важные изменения самочувствия.</li>
          <li>Если менструаций нет около 90 дней, обсуди это с врачом.</li>
          <li>Если цикл заметно изменился или симптомы тревожат, можно обратиться за консультацией раньше.</li>
          <li>Если к 15 годам менструации ещё ни разу не было, стоит обсудить это с врачом.</li>
        </ul>
      </section>

      <div class="info-note">
        Фазы и дни цикла — примерная схема, а не точное расписание.
        Овуляция не обязана происходить на 14-й день.
      </div>

      <h2 class="phases-title" id="phases">Четыре фазы цикла</h2>

      <section class="phase-card">
        <h3>1. Менструация</h3>
        <p><strong>Что происходит:</strong> слизистая оболочка матки отторгается и выходит с кровью.</p>
        <p><strong>Что можно чувствовать:</strong> лёгкое потягивание внизу живота и усталость.</p>
        <div class="warning">
          Обратись за медицинской помощью, если боль очень сильная,
          кровотечение необычно обильное или длится дольше недели.
        </div>
      </section>

      <section class="phase-card">
        <h3>2. Фолликулярная фаза</h3>
        <p><strong>Что происходит:</strong> созревает фолликул, а слизистая оболочка матки снова нарастает.</p>
        <p>
          Энергия и настроение у всех разные. Выделения могут быть прозрачными
          или беловатыми, обычно без резкого запаха.
        </p>
        <div class="warning">
          Обратись за медицинской помощью, если появились зуд, жжение,
          неприятный запах, боль или необычные кровянистые выделения.
        </div>
      </section>

      <section class="phase-card">
        <h3>3. Овуляция</h3>
        <p>
          <strong>Что происходит:</strong> яйцеклетка выходит из яичника.
          Время овуляции может меняться от цикла к циклу.
        </p>
        <p>
          Некоторые замечают кратковременное лёгкое ощущение с одной стороны,
          другие — нет.
        </p>
        <div class="warning">
          Нужна медицинская оценка, если боль сильная или нарастает,
          поднялась температура или резко ухудшилось самочувствие.
        </div>
      </section>

      <section class="phase-card">
        <h3>4. Лютеиновая фаза</h3>
        <p>
          Организм готовится к возможной беременности; если она не наступает,
          начинается новая менструация.
        </p>
        <p>
          Перед менструацией у некоторых бывают перепады настроения,
          чувствительность груди или лёгкая отёчность.
        </p>
        <div class="warning">
          Обратись за помощью, если симптомы сильно мешают повседневной жизни
          или менструации нет около 90 дней.
        </div>
      </section>
    </main>

    <footer>
      Материал носит ознакомительный характер и не заменяет консультацию врача.
    </footer>
  </div>
</body>
</html>
"""

BLOCK2_PAGE = """
<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Навигатор самочувствия — HerGuide</title>
  {{ style|safe }}
</head>
<body>
  <div class="page">
    <header>
      <div class="logo-mark">h</div>
      <a class="logo" href="/">HerGuide</a>
    </header>

    <main class="content-page">
      <a class="back-link" href="/knowledge">← К оглавлению базы знаний</a>
      <p class="eyebrow">Раздел 02 · Навигатор самочувствия</p>
      <h1>Норма vs тревожный сигнал</h1>

      <p class="lead">
        Самочувствие может меняться в течение цикла, но у каждого человека
        оно индивидуально. Эта схема поможет замечать изменения,
        а не ставить себе диагноз.
      </p>

      <div class="info-note">
        «Зима», «весна», «лето» и «осень» — только метафоры. Цикл не у всех
        длится 28 дней, а овуляция не всегда приходится на середину.
      </div>

      <section class="phase-card" id="signals">
        <h2>На какие сигналы обратить внимание</h2>

        <h3>Во время менструации</h3>
        <p>
          Возможны умеренные спазмы или тянущие ощущения внизу живота
          и пояснице. Обратись за медицинской помощью, если средство гигиены
          полностью промокает за 1–2 часа и это повторяется, кровотечение
          длится дольше недели, боль очень сильная или кружится голова.
        </p>

        <h3>Между менструациями</h3>
        <p>
          Обсуди с врачом повторяющиеся кровянистые выделения вне менструации,
          боль, зуд, жжение или необычный неприятный запах.
        </p>

        <h3>Перед менструацией</h3>
        <p>
          У некоторых бывают раздражительность, усталость, чувствительность
          груди или лёгкая отёчность. Если симптомы регулярно мешают учёбе,
          работе или обычной жизни, поговори со специалистом.
        </p>

        <div class="warning">
          При внезапной сильной или нарастающей боли, высокой температуре,
          обмороке или резком ухудшении самочувствия обратись за срочной
          медицинской помощью.
        </div>
      </section>

      <section class="phase-card" id="care">
        <h2>Бережная забота о себе</h2>

        <h3>Во время менструации</h3>
        <p>
          Если хочется, снизь нагрузку и отдохни. Лёгкая активность допустима,
          если тебе комфортно. Питайся регулярно и пей по жажде.
        </p>

        <h3>В середине цикла</h3>
        <p>
          Планируй дела с учётом своего реального самочувствия, а не ожиданий
          о том, что в этой фазе обязательно должно быть больше энергии.
        </p>

        <h3>Перед менструацией</h3>
        <p>
          Сон, регулярное питание и комфортная нагрузка могут поддержать
          самочувствие. Если симптомы сильные или мешают жить, обсуди их
          со специалистом.
        </p>
      </section>

      <section class="important">
        <h2>Если цикл изменился</h2>
        <ul>
          <li>Записывай даты менструаций и симптомы — это поможет заметить изменения.</li>
          <li>Если менструации нет около 90 дней, стоит обратиться к врачу.</li>
          <li>Если цикл был предсказуемым, а затем заметно изменился, можно записаться на консультацию, не дожидаясь этого срока.</li>
        </ul>
      </section>
    </main>

    <footer>
      Материал носит ознакомительный характер и не заменяет консультацию врача.
    </footer>
  </div>
</body>
</html>
"""

BLOCK3_PAGE = """
<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Навигатор по врачам — HerGuide</title>
  {{ style|safe }}
</head>
<body>
  <div class="page">
    <header>
      <div class="logo-mark">h</div>
      <a class="logo" href="/">HerGuide</a>
    </header>

    <main class="content-page">
      <a class="back-link" href="/">← На главную</a>
      <p class="eyebrow">Раздел 03 · Навигатор по врачам</p>
      <h1>Навигатор по врачам</h1>
      <h2>К какому специалисту обратиться?</h2>

      <p class="lead">
        Сбой цикла, усталость или высыпания на коже могут быть связаны
        с разными системами организма. Выбери свои симптомы, чтобы понять,
        с какого врача начать.
      </p>

      <div class="info-note">
        Этот навигатор помогает сориентироваться, но не ставит диагноз.
        Если не уверена, к кому записаться, можно начать с педиатра
        или терапевта.
      </div>

      <div class="doctor-grid">
        <section class="doctor-card">
          <h2>Детский и подростковый гинеколог</h2>
          <p>
            <strong>Кто это:</strong> специалист по женскому здоровью
            девушек-подростков. После 18 лет обычно обращаются
            к взрослому гинекологу.
          </p>
          <p><strong>Когда к нему идти:</strong></p>
          <ul>
            <li>Плановый школьный медосмотр — уточни порядок осмотра у медицинского специалиста.</li>
            <li>Месячные не начались к 15 годам или менструаций не было около 90 дней.</li>
            <li>Сильная боль внизу живота мешает учёбе и обычной жизни.</li>
            <li>Кровотечение очень обильное или месячные идут дольше 7 дней.</li>
            <li>Появились необычные выделения, зуд, жжение или резкий запах.</li>
          </ul>
        </section>

        <section class="doctor-card">
          <h2>Гинеколог-эндокринолог</h2>
          <p>
            <strong>Кто это:</strong> гинеколог, который углублённо занимается
            гормональной системой. Гормональные изменения могут влиять
            на цикл, кожу и самочувствие.
          </p>
          <p><strong>Когда к нему идти:</strong></p>
          <ul>
            <li>Сильные высыпания на лице и спине сохраняются и беспокоят.</li>
            <li>Появился рост тёмных волос в необычных для тебя местах.</li>
            <li>Вес заметно изменился одновременно со сбоем цикла.</li>
            <li>Симптомы перед менструацией регулярно мешают повседневной жизни.</li>
          </ul>
        </section>

        <section class="doctor-card">
          <h2>Эндокринолог</h2>
          <p>
            <strong>Кто это:</strong> специалист по щитовидной железе,
            надпочечникам и обмену веществ. Некоторые нарушения в работе
            этих систем могут отражаться на цикле и общем самочувствии.
          </p>
          <p><strong>Когда к нему идти:</strong></p>
          <ul>
            <li>Постоянно чувствуешь усталость, сонливость или зябкость.</li>
            <li>Заметила сильное выпадение волос, сухость кожи или ломкость ногтей.</li>
            <li>Цикл стал нерегулярным на фоне выраженного стресса или заметных изменений веса.</li>
          </ul>
        </section>

        <section class="doctor-card">
          <h2>Маммолог</h2>
          <p>
            <strong>Кто это:</strong> врач, который занимается здоровьем
            молочных желёз. Первичный осмотр груди также может провести
            гинеколог и при необходимости направить к маммологу.
          </p>
          <p><strong>Когда к нему идти:</strong></p>
          <ul>
            <li>В груди появилось новое уплотнение или узелок.</li>
            <li>Сильная боль в груди не проходит или тревожит.</li>
            <li>Появились выделения из сосков, покраснение кожи или заметные изменения.</li>
            <li>Есть вопросы о развитии молочных желёз.</li>
          </ul>
        </section>

        <section class="doctor-card">
          <h2>Педиатр или терапевт</h2>
          <p>
            <strong>Кто это:</strong> врач общей практики. С него удобно начать,
            если непонятно, что именно беспокоит, или нужно оценить общее
            состояние здоровья.
          </p>
          <p><strong>Когда к нему идти:</strong></p>
          <ul>
            <li>Есть постоянная слабость, бледность, головокружение или «мушки» перед глазами.</li>
            <li>Нужно обсудить базовые анализы или направление к специалисту.</li>
            <li>Не знаешь, к какому врачу записаться.</li>
          </ul>
        </section>
      </div>

      <div class="urgent-note">
        <strong>Важно:</strong> при внезапной сильной боли в животе,
        обмороке, высокой температуре, резком ухудшении самочувствия
        или очень обильном кровотечении не жди планового приёма —
        звони 103 или 112.
      </div>
    </main>

    <footer>
      Информация носит ознакомительный характер и не заменяет консультацию врача.
    </footer>
  </div>
</body>
</html>
"""

FAQ_PAGE = """
<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Часто задаваемые вопросы — HerGuide</title>
  {{ style|safe }}
</head>
<body>
  <div class="page">
    <header>
      <div class="logo-mark">h</div>
      <a class="logo" href="/">HerGuide</a>
    </header>

    <main class="content-page">
      <a class="back-link" href="/">← На главную</a>
      <p class="eyebrow">HerGuide · Помощь</p>
      <h1>Часто задаваемые вопросы</h1>
      <p class="lead">
        Короткие ответы на вопросы о цикле, визите к врачу
        и подготовке к консультации.
      </p>

      <div class="faq-list">
        <details>
          <summary>К кому идти, если я не понимаю, что именно происходит?</summary>
          <p>
            Можно начать с педиатра или терапевта. Расскажи врачу, что тебя
            беспокоит и как давно; он подскажет, нужна ли консультация
            узкого специалиста.
          </p>
        </details>

        <details>
          <summary>Что записать перед приёмом?</summary>
          <p>
            Если удобно, отметь даты менструаций, примерную длительность
            кровотечения, симптомы и лекарства, которые принимаешь.
            Если записей нет, не откладывай из-за этого обращение.
          </p>
        </details>

        <details>
          <summary>Обязательно ли на первом приёме будет осмотр?</summary>
          <p>
            Не всегда. Врач сначала расспросит о самочувствии и решит,
            нужны ли осмотр или обследования. Можно задавать вопросы
            и говорить, если тебе тревожно или некомфортно.
          </p>
        </details>

        <details>
          <summary>Можно ли самостоятельно сдать анализы на гормоны?</summary>
          <p>
            Лучше сначала обсудить симптомы с врачом. Он определит, нужны ли
            анализы и когда их сдавать. Не начинай гормональные препараты
            без назначения специалиста.
          </p>
        </details>

        <details>
          <summary>Нерегулярный цикл всегда означает заболевание?</summary>
          <p>
            Нет. На цикл могут влиять возраст, стресс, изменения веса,
            болезни и другие причины. Если менструаций нет около 90 дней,
            цикл заметно изменился или симптомы тревожат, стоит обсудить это
            с врачом.
          </p>
        </details>

        <details>
          <summary>Когда нужно обратиться за срочной помощью?</summary>
          <p>
            При внезапной сильной боли, обмороке, высокой температуре,
            резком ухудшении самочувствия или очень обильном кровотечении
            не жди планового приёма — звони 103 или 112.
          </p>
        </details>
      </div>
    </main>

    <footer>
      Информация носит ознакомительный характер и не заменяет консультацию врача.
    </footer>
  </div>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HOME_PAGE, style=STYLE)


@app.route("/knowledge")
def knowledge():
    return render_template_string(KNOWLEDGE_PAGE, style=STYLE)


@app.route("/block1")
def block1():
    return render_template_string(BLOCK1_PAGE, style=STYLE)


@app.route("/block2")
def block2():
    return render_template_string(BLOCK2_PAGE, style=STYLE)


@app.route("/block3")
def block3():
    return render_template_string(BLOCK3_PAGE, style=STYLE)


@app.route("/faq")
def faq():
    return render_template_string(FAQ_PAGE, style=STYLE)


if __name__ == "__main__":
    app.run(debug=False)
