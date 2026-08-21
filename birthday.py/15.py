<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>A Special Surprise</title>
  
  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet">

  <style>
    :root {
      --midnight-deep: #051311;
      --midnight: #0b221e;
      --gold: #dfb46c;
      --gold-light: #f5e0b8;
      --blush: #f3e5ce;
      --cream: #fdfbf7;
      --rose: #fe2a7e;
      --glass: rgba(255, 255, 255, 0.05);
      --glass-border: rgba(255, 255, 255, 0.12);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      background: radial-gradient(ellipse at 20% 10%, rgba(223, 180, 108, 0.1), transparent 45%),
                  radial-gradient(ellipse at 80% 80%, rgba(11, 34, 30, 0.1), transparent 45%),
                  linear-gradient(135deg, var(--midnight-deep), var(--midnight));
      color: var(--cream);
      font-family: 'Montserrat', sans-serif;
      min-height: 100vh;
      overflow: hidden;
      display: flex;
      justify-content: center;
      align-items: center;
      position: relative;
    }

    /* Ambient Background & Particles */
    .bg-particles {
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 1;
    }

    .particle {
      position: absolute;
      background: radial-gradient(circle, rgba(223, 180, 108, 0.8) 0%, transparent 70%);
      border-radius: 50%;
      animation: floatUp 8s infinite linear;
    }

    @keyframes floatUp {
      0% { transform: translateY(100vh) scale(0.5); opacity: 0; }
      50% { opacity: 0.8; }
      100% { transform: translateY(-10vh) scale(1.2); opacity: 0; }
    }

    /* Moon Graphic Top Right */
    .moon {
      position: absolute;
      top: 40px;
      right: 60px;
      width: 60px;
      height: 60px;
      background: radial-gradient(circle at 30% 30%, #fffbf0, var(--gold));
      border-radius: 50%;
      box-shadow: 0 0 30px rgba(223, 180, 108, 0.4);
      z-index: 2;
    }

    /* Audio Toggle Button */
    .music-toggle {
      position: absolute;
      top: 40px;
      right: 140px;
      width: 44px;
      height: 44px;
      border-radius: 50%;
      border: 1px solid var(--glass-border);
      background: rgba(11, 34, 30, 0.6);
      backdrop-filter: blur(8px);
      color: var(--gold);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      z-index: 10;
      transition: all 0.3s ease;
    }

    .music-toggle:hover {
      border-color: var(--gold);
      transform: scale(1.05);
    }

    /* App Container & Screens Flow */
    #app {
      width: 100%;
      max-width: 800px;
      height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
      position: relative;
      z-index: 5;
    }

    .screen {
      position: absolute;
      width: 100%;
      padding: 20px;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      opacity: 0;
      transform: scale(0.95);
      pointer-events: none;
      transition: opacity 0.8s ease, transform 0.8s ease;
    }

    .screen.active {
      opacity: 1;
      transform: scale(1);
      pointer-events: auto;
    }

    /* Common Typography & Controls */
    .eyebrow {
      font-size: 11px;
      letter-spacing: 3px;
      text-transform: uppercase;
      color: var(--gold);
      margin-bottom: 12px;
      font-weight: 500;
    }

    .title {
      font-family: 'Cormorant Garamond', serif;
      font-size: clamp(32px, 5vw, 56px);
      font-weight: 500;
      line-height: 1.15;
      margin-bottom: 20px;
      color: var(--cream);
    }

    .title span.accent {
      color: var(--gold);
      font-style: italic;
    }

    .subtitle {
      font-size: 14px;
      color: rgba(253, 251, 247, 0.7);
      max-width: 480px;
      line-height: 1.6;
      margin-bottom: 35px;
    }

    .btn {
      background: transparent;
      border: 1px solid var(--gold);
      color: var(--gold);
      padding: 14px 32px;
      border-radius: 30px;
      font-size: 12px;
      letter-spacing: 2px;
      text-transform: uppercase;
      cursor: pointer;
      transition: all 0.3s ease;
      backdrop-filter: blur(4px);
    }

    .btn:hover {
      background: var(--gold);
      color: var(--midnight-deep);
      box-shadow: 0 0 20px rgba(223, 180, 108, 0.4);
    }

    /* Page 1: Door Screen */
    .door-frame {
      width: 180px;
      height: 260px;
      border: 2px solid var(--gold);
      border-bottom: none;
      border-radius: 90px 90px 0 0;
      position: relative;
      margin: 10px 0 30px 0;
      background: rgba(5, 19, 17, 0.6);
      overflow: hidden;
      box-shadow: 0 0 30px rgba(0, 0, 0, 0.5);
    }

    .door-inner {
      width: 100%;
      height: 100%;
      background: radial-gradient(circle at center, rgba(223, 180, 108, 0.3), #0a1f1b);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: transform 1s ease;
      transform-origin: left;
    }

    .door-frame.open .door-inner {
      transform: rotateY(-110deg);
    }

    .door-handle {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: var(--gold);
      box-shadow: 0 0 8px var(--gold);
      position: absolute;
      right: 25px;
    }

    /* Page 2: Story Book Flip Animation */
    .book-wrapper {
      width: 320px;
      height: 220px;
      perspective: 1000px;
      margin: 20px 0 30px 0;
      position: relative;
    }

    .book-page {
      position: absolute;
      width: 100%;
      height: 100%;
      background: #12332c;
      border: 1px solid var(--glass-border);
      border-radius: 12px;
      padding: 25px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      box-shadow: 0 10px 30px rgba(0,0,0,0.4);
      transform-origin: left center;
      transition: transform 0.8s cubic-bezier(0.4, 0, 0.2, 1);
      backface-visibility: hidden;
      cursor: pointer;
    }

    .book-page.flipped {
      transform: rotateY(-180deg);
    }

    .book-icon {
      font-size: 32px;
      margin-bottom: 15px;
    }

    .book-heading {
      font-family: 'Cormorant Garamond', serif;
      font-size: 22px;
      color: var(--gold);
      margin-bottom: 8px;
    }

    .book-text {
      font-size: 12px;
      color: rgba(255,255,255,0.8);
      line-height: 1.5;
    }

    /* Page 3: Floating Polaroid Grid */
    .memories-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 15px;
      max-width: 420px;
      margin-bottom: 25px;
    }

    .polaroid {
      background: var(--cream);
      padding: 10px 10px 20px 10px;
      border-radius: 4px;
      color: #222;
      box-shadow: 0 8px 20px rgba(0,0,0,0.3);
      transform: rotate(calc(var(--r, 0) * 1deg));
      transition: transform 0.3s ease;
    }

    .polaroid:hover {
      transform: scale(1.05) rotate(0deg);
      z-index: 2;
    }

    .polaroid-img {
      width: 100%;
      height: 110px;
      background: #112d28;
      border-radius: 2px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 28px;
      margin-bottom: 8px;
    }

    .polaroid-caption {
      font-size: 11px;
      font-family: 'Cormorant Garamond', serif;
      color: #444;
      font-weight: 600;
    }

    /* Page 4: Magic Gift Box */
    .giftbox-container {
      position: relative;
      width: 140px;
      height: 140px;
      margin: 30px 0;
      cursor: pointer;
    }

    .giftbox {
      width: 100%;
      height: 100%;
      background: var(--gold);
      border-radius: 12px;
      position: relative;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 0 30px rgba(223, 180, 108, 0.3);
      transition: transform 0.5s ease;
    }

    .giftbox::before {
      content: '';
      position: absolute;
      width: 24px;
      height: 100%;
      background: var(--midnight-deep);
    }

    .giftbox::after {
      content: '';
      position: absolute;
      height: 24px;
      width: 100%;
      background: var(--midnight-deep);
    }

    .giftbox-lid {
      position: absolute;
      top: -15px;
      left: -5px;
      width: 150px;
      height: 30px;
      background: #eed29e;
      border-radius: 6px;
      transition: transform 0.5s ease;
      z-index: 2;
    }

    .giftbox-container.open .giftbox-lid {
      transform: translateY(-60px) rotate(-15deg);
      opacity: 0;
    }

    .gift-reveal {
      opacity: 0;
      transform: scale(0.5);
      transition: all 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }

    .giftbox-container.open + .gift-reveal {
      opacity: 1;
      transform: scale(1);
    }

    /* Page 5: Promise Wall Cards */
    .promises-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 15px;
      width: 100%;
      max-width: 520px;
      margin-bottom: 30px;
    }

    .promise-card {
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid var(--glass-border);
      border-radius: 12px;
      padding: 18px 15px;
      backdrop-filter: blur(10px);
      font-size: 13px;
      color: var(--cream);
      transition: all 0.3s ease;
    }

    .promise-card:hover {
      border-color: var(--gold);
      background: rgba(223, 180, 108, 0.08);
    }

    /* Page 6: Future Icons */
    .future-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 15px;
      margin: 30px 0 40px 0;
      width: 100%;
      max-width: 500px;
    }

    .future-item {
      background: rgba(255,255,255,0.03);
      border: 1px solid var(--glass-border);
      border-radius: 12px;
      padding: 20px 10px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 10px;
    }

    .future-icon {
      font-size: 24px;
    }

    .future-label {
      font-size: 11px;
      color: rgba(255,255,255,0.7);
    }

    /* Page 7: Final Screen */
    .cake-icon {
      font-size: 48px;
      margin-bottom: 15px;
    }

    .final-card {
      background: rgba(11, 34, 30, 0.7);
      border: 1px solid var(--glass-border);
      padding: 30px;
      border-radius: 16px;
      backdrop-filter: blur(12px);
      max-width: 520px;
      margin-bottom: 25px;
    }

    .final-card p {
      font-size: 14px;
      line-height: 1.7;
      color: rgba(255, 255, 255, 0.85);
      margin-bottom: 15px;
    }

    /* Footer Branding */
    .footer-text {
      position: absolute;
      bottom: 25px;
      font-size: 10px;
      letter-spacing: 2px;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.3);
      z-index: 10;
    }
  </style>
</head>
<body>

  <!-- Background Animated Particles -->
  <div class="bg-particles" id="particles"></div>

  <!-- Moon Graphic -->
  <div class="moon"></div>

  <!-- Audio Control Toggle -->
  <button class="music-toggle" id="musicBtn" onclick="toggleMusic()">
    <svg width="18" height="18" fill="currentColor" viewBox="0 0 24 24">
      <path d="M12 3v10.55c-.59-.34-1.27-.55-2-.55-2.21 0-4 1.79-4 4s1.79 4 4 4 4-1.79 4-4V7h4V3h-6z"/>
    </svg>
  </button>

  <!-- Main Container holding interactive screens -->
  <div id="app">

    <!-- SCREEN 1: Welcome -->
    <div class="screen active" id="screen-welcome">
      <div class="eyebrow">For Someone I Love</div>
      <h1 class="title">A Special Surprise Is<br><span class="accent">Waiting For You</span></h1>
      <p class="subtitle">Somewhere between the stars and this small glowing screen, I've hidden something just for you. Are you ready?</p>
      <button class="btn" onclick="nextScreen('screen-door')">Begin the Journey</button>
    </div>

    <!-- SCREEN 2: The Secret Door -->
    <div class="screen" id="screen-door">
      <div class="eyebrow">Page One — The Secret Door</div>
      <h1 class="title">Behind this door is<br><span class="accent">something made only for you.</span></h1>
      
      <div class="door-frame" id="doorFrame" onclick="openDoor()">
        <div class="door-inner">
          <div class="door-handle"></div>
        </div>
      </div>

      <p class="subtitle" style="margin-bottom: 15px;">Turn the handle to open it.</p>
    </div>

    <!-- SCREEN 3: Story Book -->
    <div class="screen" id="screen-book">
      <div class="eyebrow">Page Two — Our Story Book</div>
      <h1 class="title">A Few Pages From Us</h1>

      <div class="book-wrapper" id="bookWrapper">
        <div class="book-page" onclick="flipPage(this)">
          <div class="book-icon">📖</div>
          <div class="book-heading">Open, and remember with me</div>
          <div class="book-text">Tap to turn the page</div>
        </div>
        <div class="book-page" onclick="flipPage(this)">
          <div class="book-icon">📸</div>
          <div class="book-heading">The Day We Met</div>
          <div class="book-text">I didn't know yet that this was the beginning of my favorite story.</div>
        </div>
        <div class="book-page" onclick="flipPage(this)">
          <div class="book-icon">✨</div>
          <div class="book-heading">Our Funniest Moment</div>
          <div class="book-text">The kind of laugh that makes your stomach hurt and your heart full.</div>
        </div>
        <div class="book-page">
          <div class="book-icon">🌸</div>
          <div class="book-heading">Our Favorite Place</div>
          <div class="book-text">Anywhere with you quickly becomes my favorite place in the world.</div>
        </div>
      </div>

      <p class="subtitle" style="margin-bottom: 20px;">Tap each page to turn it.</p>
      <button class="btn" onclick="nextScreen('screen-memories')">Continue</button>
    </div>

    <!-- SCREEN 4: Floating Memories -->
    <div class="screen" id="screen-memories">
      <div class="eyebrow">Page Three — Floating Memories</div>
      <h1 class="title">Moments I Keep.</h1>
      
      <div class="memories-grid">
        <div class="polaroid" style="--r: -3">
          <div class="polaroid-img">🌊</div>
          <div class="polaroid-caption">The trip we still talk about</div>
        </div>
        <div class="polaroid" style="--r: 4">
          <div class="polaroid-img">💐</div>
          <div class="polaroid-caption">The flowers for no reason</div>
        </div>
        <div class="polaroid" style="--r: -2">
          <div class="polaroid-img">🍕</div>
          <div class="polaroid-caption">A silly, perfect date</div>
        </div>
        <div class="polaroid" style="--r: 3">
          <div class="polaroid-img">🍷</div>
          <div class="polaroid-caption">A quiet dinner, just us</div>
        </div>
      </div>

      <button class="btn" onclick="nextScreen('screen-gift')">Continue</button>
    </div>

    <!-- SCREEN 5: Magic Gift Box -->
    <div class="screen" id="screen-gift">
      <div class="eyebrow">Page Four — The Magic Gift Box</div>
      <h1 class="title">One More Thing...</h1>

      <div class="giftbox-container" id="giftContainer" onclick="openGift()">
        <div class="giftbox-lid"></div>
        <div class="giftbox"></div>
      </div>

      <div class="gift-reveal" id="giftReveal">
        <h2 style="font-family: 'Cormorant Garamond', serif; font-size: 32px; color: var(--gold); margin-bottom: 8px;">I LOVE YOU</h2>
        <p style="font-size: 13px; color: rgba(255,255,255,0.8); margin-bottom: 25px;">You are my favorite person, my greatest blessing, and my forever home.</p>
        <button class="btn" onclick="nextScreen('screen-promises')">Continue</button>
      </div>
    </div>

    <!-- SCREEN 6: Promise Wall -->
    <div class="screen" id="screen-promises">
      <div class="eyebrow">Page Five — The Love Promise Wall</div>
      <h1 class="title">Promises I'm Hanging Here</h1>

      <div class="promises-grid">
        <div class="promise-card">I promise to always support you.</div>
        <div class="promise-card">I promise to make you smile.</div>
        <div class="promise-card">I promise to annoy you forever.</div>
        <div class="promise-card">I promise to choose you every single day.</div>
      </div>

      <button class="btn" onclick="nextScreen('screen-future')">Continue</button>
    </div>

    <!-- SCREEN 7: Our Future -->
    <div class="screen" id="screen-future">
      <div class="eyebrow">Page Six — Our Dream Future</div>
      <h1 class="title">Every Dream Has You In It</h1>

      <div class="future-grid">
        <div class="future-item">
          <div class="future-icon">🏡</div>
          <div class="future-label">Our future home</div>
        </div>
        <div class="future-item">
          <div class="future-icon">✈️</div>
          <div class="future-label">Future adventures</div>
        </div>
        <div class="future-item">
          <div class="future-icon">🐾</div>
          <div class="future-label">Future pet</div>
        </div>
        <div class="future-item">
          <div class="future-icon">💍</div>
          <div class="future-label">Forever together</div>
        </div>
      </div>

      <p class="subtitle">Every dream feels complete because you're in it.</p>
      <button class="btn" onclick="nextScreen('screen-final')">One Last Page</button>
    </div>

    <!-- SCREEN 8: Final Birthday Wish -->
    <div class="screen" id="screen-final">
      <div class="eyebrow">Happy Birthday</div>
      <div class="cake-icon">🎂</div>
      <h1 class="title">Happy Birthday<br><span class="accent">My Love ❤️</span></h1>

      <div class="final-card">
        <p>Thank you for filling my life with happiness.</p>
        <p>Every laugh, every hug, every memory with you is my favorite gift.</p>
        <p>No matter where life takes us, you'll always be the person my heart chooses.</p>
        <p style="color: var(--gold); font-family: 'Cormorant Garamond', serif; font-size: 18px; margin-top: 20px;">
          Happy Birthday. I love you today, tomorrow, and forever. ❤️
        </p>
      </div>
    </div>

  </div>

  <div class="footer-text">Made With Endless Love ❤️</div>

  <!-- Background Music Audio Element -->
  <audio id="bgMusic" loop src="https://cdn.pixabay.com/download/audio/2022/05/27/audio_1808fbf07a.mp3?filename=lofi-study-112191.mp3"></audio>

  <script>
    // Create Background Floating Particles
    const particlesContainer = document.getElementById('particles');
    for (let i = 0; i < 30; i++) {
      const particle = document.createElement('div');
      particle.classList.add('particle');
      const size = Math.random() * 6 + 2;
      particle.style.width = `${size}px`;
      particle.style.height = `${size}px`;
      particle.style.left = `${Math.random() * 100}%`;
      particle.style.animationDelay = `${Math.random() * 8}s`;
      particle.style.animationDuration = `${6 + Math.random() * 6}s`;
      particlesContainer.appendChild(particle);
    }

    // Screen Transition Handler
    function nextScreen(screenId) {
      document.querySelectorAll('.screen').forEach(screen => {
        screen.classList.remove('active');
      });
      document.getElementById(screenId).classList.add('active');
    }

    // Interactive Door Mechanism
    function openDoor() {
      const door = document.getElementById('doorFrame');
      door.classList.add('open');
      setTimeout(() => {
        nextScreen('screen-book');
      }, 1200);
    }

    // Story Book Page Flipping
    function flipPage(element) {
      element.classList.add('flipped');
    }

    // Gift Box Opening Handler
    function