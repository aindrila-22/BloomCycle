from datetime import datetime, date, timedelta
import calendar
from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

BASE_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,700;1,600&display=swap');

    :root {
        --pink-50: #fdf2f8;
        --pink-100: #fce7f3;
        --pink-200: #fbcfe8;
        --pink-400: #f472b6;
        --pink-500: #ec4899;
        --pink-600: #db2777;
        --pink-700: #be185d;
        --purple-500: #a855f7;
        --purple-600: #9333ea;
        --emerald-600: #059669;
        --text-dark: #1e1520;
        --text-muted: #645366;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
        font-family: 'Plus Jakarta Sans', sans-serif;
        min-height: 100vh;
        display: flex;
        align-items: center;
        justify-content: center;
        background: linear-gradient(135deg, #fff5f7 0%, #fce7f3 38%, #f3e8ff 72%, #e0f2fe 100%);
        color: var(--text-dark);
        padding: 32px 16px;
        position: relative;
        overflow-x: hidden;
    }

    .bg-orb {
        position: fixed;
        border-radius: 50%;
        filter: blur(70px);
        z-index: 0;
        pointer-events: none;
        animation: floatOrb 14s ease-in-out infinite alternate;
    }
    .orb-1 { width: 380px; height: 380px; background: rgba(244, 114, 182, 0.32); top: -80px; left: -80px; }
    .orb-2 { width: 420px; height: 420px; background: rgba(168, 85, 247, 0.25); bottom: -100px; right: -80px; animation-delay: -5s; }
    .orb-3 { width: 280px; height: 280px; background: rgba(56, 189, 248, 0.22); top: 45%; left: 65%; animation-delay: -9s; }

    @keyframes floatOrb {
        0% { transform: translate(0, 0) scale(1); }
        100% { transform: translate(35px, -30px) scale(1.12); }
    }

    .petal-layer {
        position: fixed;
        inset: 0;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }

    .petal {
        position: absolute;
        top: -40px;
        opacity: 0.45;
        animation: fallPetal linear infinite;
    }

    @keyframes fallPetal {
        0% { transform: translateY(-40px) rotate(0deg) translateX(0px); opacity: 0; }
        15% { opacity: 0.55; }
        85% { opacity: 0.45; }
        100% { transform: translateY(108vh) rotate(360deg) translateX(40px); opacity: 0; }
    }

    .container {
        width: 100%;
        max-width: 620px;
        position: relative;
        z-index: 1;
        animation: slideUp 0.65s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .container.wide { max-width: 1060px; }

    @keyframes slideUp {
        from { opacity: 0; transform: translateY(24px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .card {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(22px);
        -webkit-backdrop-filter: blur(22px);
        border: 1.5px solid rgba(255, 255, 255, 0.95);
        border-radius: 32px;
        box-shadow: 0 25px 65px rgba(190, 24, 93, 0.13);
        padding: 40px 38px;
        margin-bottom: 22px;
    }

    .top-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 10px;
        margin-bottom: 16px;
    }

    .badge {
        display: inline-flex;
        align-items: center;
        gap: 7px;
        background: linear-gradient(135deg, #fce7f3, #f3e8ff);
        color: var(--pink-700);
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 0.7px;
        text-transform: uppercase;
        padding: 7px 15px;
        border-radius: 999px;
        border: 1px solid #fbcfe8;
    }

    .phase-pill {
        background: #f3e8ff;
        color: #7e22ce;
        font-size: 12.5px;
        font-weight: 700;
        padding: 7px 15px;
        border-radius: 999px;
        border: 1px solid #e9d5ff;
    }

    .hero-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 20px;
        margin-bottom: 24px;
    }

    h1 {
        font-family: 'Playfair Display', serif;
        font-size: 32px;
        font-weight: 700;
        color: var(--text-dark);
        line-height: 1.2;
        margin-bottom: 8px;
    }

    h2 {
        font-size: 18px;
        font-weight: 800;
        color: var(--text-dark);
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    p.subtitle {
        font-size: 14.5px;
        color: var(--text-muted);
        line-height: 1.6;
    }

    .botanical-art {
        flex-shrink: 0;
        animation: gentleSway 5s ease-in-out infinite alternate;
    }

    @keyframes gentleSway {
        0% { transform: rotate(-3deg) translateY(0); }
        100% { transform: rotate(3deg) translateY(-5px); }
    }

    .row-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 15px; }
    .row-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12px; }
    .form-group { margin-bottom: 18px; }

    label {
        display: block;
        font-size: 13.5px;
        font-weight: 700;
        color: #4a374c;
        margin-bottom: 7px;
    }

    input[type="text"],
    input[type="number"],
    input[type="date"],
    select {
        width: 100%;
        padding: 13px 15px;
        border-radius: 15px;
        border: 1.5px solid #f3d1e2;
        background: #ffffff;
        font-family: inherit;
        font-size: 14.5px;
        color: #2b212b;
        transition: all 0.2s ease;
        outline: none;
    }

    input:focus, select:focus {
        border-color: var(--pink-500);
        box-shadow: 0 0 0 4px rgba(236, 72, 153, 0.14);
    }

    .radio-group { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
    .radio-option input { display: none; }

    .radio-option label {
        display: flex;
        align-items: center;
        justify-content: center;
        text-align: center;
        padding: 12px 8px;
        background: #fff;
        border: 1.5px solid #f3d1e2;
        border-radius: 15px;
        cursor: pointer;
        font-size: 13px;
        font-weight: 700;
        color: #5c4b5c;
        margin: 0;
        transition: all 0.2s ease;
    }

    .radio-option input:checked + label {
        background: linear-gradient(135deg, var(--pink-500), var(--purple-600));
        color: #fff;
        border-color: transparent;
        box-shadow: 0 8px 18px rgba(219, 39, 119, 0.25);
    }

    .hidden { display: none; }

    .btn {
        width: 100%;
        padding: 16px 22px;
        margin-top: 8px;
        border: none;
        border-radius: 18px;
        background: linear-gradient(135deg, #ec4899 0%, #9333ea 100%);
        color: #ffffff;
        font-family: inherit;
        font-size: 16px;
        font-weight: 700;
        cursor: pointer;
        box-shadow: 0 12px 26px rgba(219, 39, 119, 0.28);
        transition: transform 0.18s ease, box-shadow 0.18s ease;
        text-decoration: none;
        display: inline-block;
        text-align: center;
    }

    .btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 16px 32px rgba(219, 39, 119, 0.36);
    }

    .btn-row { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 14px; }

    .btn-secondary {
        background: var(--pink-50);
        color: var(--pink-700);
        box-shadow: none;
        border: 1.5px solid var(--pink-200);
    }

    .btn-secondary:hover { background: var(--pink-100); box-shadow: none; }

    .dashboard-hero {
        display: grid;
        grid-template-columns: 1.2fr 0.85fr 1fr;
        gap: 18px;
        margin-bottom: 24px;
    }

    .result-box {
        background: linear-gradient(135deg, #fdf2f8 0%, #f5f3ff 100%);
        border: 1.5px solid var(--pink-200);
        border-radius: 24px;
        padding: 24px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    .result-label {
        font-size: 12px;
        font-weight: 800;
        color: #9d174d;
        text-transform: uppercase;
        letter-spacing: 0.7px;
        margin-bottom: 6px;
    }

    .result-date {
        font-family: 'Playfair Display', serif;
        font-size: 30px;
        font-weight: 700;
        color: var(--text-dark);
        margin-bottom: 6px;
    }

    .result-sub { font-size: 14px; color: var(--text-muted); margin-bottom: 14px; }

    .countdown-chip {
        display: inline-block;
        align-self: flex-start;
        background: #ffffff;
        border: 1px solid var(--pink-200);
        color: var(--pink-700);
        font-weight: 800;
        font-size: 13px;
        padding: 8px 14px;
        border-radius: 12px;
    }

    .ring-card {
        background: #ffffff;
        border: 1.5px solid #f3e8ff;
        border-radius: 24px;
        padding: 20px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
    }

    .ring-wrap { position: relative; width: 136px; height: 136px; margin-bottom: 10px; }

    .ring-center {
        position: absolute;
        inset: 0;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }

    .ring-center strong { font-size: 22px; font-weight: 800; color: var(--pink-700); }
    .ring-center span { font-size: 11.5px; color: var(--text-muted); font-weight: 600; }

    .score-card {
        background: linear-gradient(145deg, #ffffff 0%, #fdf2f8 100%);
        border: 1.5px solid #fbcfe8;
        border-radius: 24px;
        padding: 22px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    .score-header { display: flex; justify-content: space-between; align-items: center; }
    .score-num { font-size: 34px; font-weight: 800; color: var(--emerald-600); }
    .score-bar-bg { height: 10px; background: #fce7f3; border-radius: 999px; overflow: hidden; margin: 10px 0; }
    .score-bar-fill { height: 100%; border-radius: 999px; background: linear-gradient(90deg, #ec4899, #10b981); }

    .info-grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 24px; }
    .info-tile { background: #ffffff; border: 1.5px solid #f3e8ff; border-radius: 18px; padding: 15px; }
    .info-tile span { display: block; font-size: 12px; color: #7e6c7e; margin-bottom: 4px; font-weight: 600; }
    .info-tile strong { font-size: 15px; color: var(--text-dark); }

    .effects-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-bottom: 22px; }
    .effect-card { border-radius: 22px; padding: 22px; }
    .effect-good { background: linear-gradient(135deg, #ecfdf5 0%, #f0fdf4 100%); border: 1.5px solid #a7f3d0; }
    .effect-good h2 { color: #065f46; }
    .effect-bad { background: linear-gradient(135deg, #fff1f2 0%, #fffbeb 100%); border: 1.5px solid #fecdd3; }
    .effect-bad h2 { color: #9f1239; }
    .effect-card ul { padding-left: 18px; font-size: 13.8px; line-height: 1.65; color: #374151; }
    .effect-card li { margin-bottom: 7px; }

    .doctor-box { border-radius: 22px; padding: 22px 24px; margin-bottom: 22px; border: 1.5px solid; }
    .doc-green { background: #f0fdf4; border-color: #86efac; }
    .doc-amber { background: #fffbeb; border-color: #fcd34d; }
    .doc-red   { background: #fef2f2; border-color: #fca5a5; }

    .doc-badge {
        display: inline-block;
        font-size: 12px;
        font-weight: 800;
        text-transform: uppercase;
        padding: 5px 12px;
        border-radius: 999px;
        margin-bottom: 10px;
    }

    .doc-green .doc-badge { background: #dcfce7; color: #166534; }
    .doc-amber .doc-badge { background: #fef3c7; color: #92400e; }
    .doc-red   .doc-badge { background: #fee2e2; color: #991b1b; }

    .doctor-box p { font-size: 14px; line-height: 1.6; color: #2b212b; margin-bottom: 10px; }
    .red-flags { display: grid; grid-template-columns: 1fr 1fr; gap: 8px 16px; font-size: 13px; color: #4b3b4b; padding-left: 18px; }

    .section-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-bottom: 22px; }
    .panel { background: #ffffff; border: 1.5px solid #fce7f3; border-radius: 22px; padding: 22px; }
    .panel p { font-size: 13.8px; color: #4f414f; line-height: 1.6; margin-bottom: 10px; }
    .panel ul { padding-left: 18px; font-size: 13.6px; color: #4f414f; line-height: 1.65; }
    .panel li { margin-bottom: 6px; }

    .mini-cal { margin-top: 10px; background: #fdf2f8; border-radius: 16px; padding: 14px; }
    .cal-title { text-align: center; font-weight: 800; font-size: 14px; color: var(--pink-700); margin-bottom: 10px; }
    .cal-grid { display: grid; grid-template-columns: repeat(7, 1fr); gap: 5px; text-align: center; font-size: 12px; }
    .cal-head { font-weight: 700; color: #831843; padding-bottom: 4px; }
    .cal-day { padding: 6px 0; border-radius: 8px; background: #fff; color: #3b2d3b; font-weight: 600; }
    .cal-empty { background: transparent; }
    .cal-period { background: #ec4899; color: #fff; font-weight: 800; }
    .cal-fertile { background: #e9d5ff; color: #6b21a8; font-weight: 700; }
    .cal-ov { background: #7e22ce; color: #fff; font-weight: 800; }

    .breath-box {
        display: flex;
        align-items: center;
        gap: 18px;
        background: linear-gradient(135deg, #faf5ff, #fdf2f8);
        border: 1px solid #e9d5ff;
        border-radius: 18px;
        padding: 16px;
        margin-top: 10px;
    }

    .breath-orb {
        width: 68px;
        height: 68px;
        border-radius: 50%;
        background: radial-gradient(circle, #f472b6, #9333ea);
        flex-shrink: 0;
        box-shadow: 0 0 24px rgba(168, 85, 247, 0.45);
        animation: breathe 8s ease-in-out infinite;
    }

    @keyframes breathe {
        0%, 100% { transform: scale(0.78); opacity: 0.75; }
        50% { transform: scale(1.12); opacity: 1; }
    }

    .symptom-chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 8px; }

    .chip-btn {
        border: 1.5px solid #fbcfe8;
        background: #fff;
        color: #831843;
        padding: 7px 13px;
        border-radius: 999px;
        font-size: 12.5px;
        font-weight: 700;
        cursor: pointer;
        transition: all 0.15s ease;
    }

    .chip-btn.active, .chip-btn:hover { background: var(--pink-600); color: #fff; border-color: var(--pink-600); }

    .live-tip {
        margin-top: 12px;
        padding: 13px 15px;
        background: #faf5ff;
        border-left: 4px solid var(--purple-600);
        border-radius: 12px;
        font-size: 13.5px;
        color: #3b2d3b;
        line-height: 1.55;
    }

    .habit-item {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 9px 12px;
        background: #fdf2f8;
        border-radius: 12px;
        margin-bottom: 8px;
        font-size: 13.5px;
        cursor: pointer;
    }

    .habit-item input { width: 17px; height: 17px; accent-color: var(--pink-600); }

    .disclaimer {
        font-size: 12px;
        color: #7e6c7e;
        text-align: center;
        line-height: 1.6;
        margin-top: 18px;
    }

    @media (max-width: 900px) {
        .dashboard-hero, .info-grid-4, .effects-grid, .section-grid, .row-2, .row-3, .btn-row, .red-flags {
            grid-template-columns: 1fr;
        }
        .card { padding: 26px 20px; }
    }

    @media print {
        body { background: #fff; padding: 0; }
        .no-print, .bg-orb, .petal-layer { display: none !important; }
        .card { box-shadow: none; border: 1px solid #ddd; }
    }
</style>
"""

AMBIENT_BG_HTML = """
<div class="bg-orb orb-1"></div>
<div class="bg-orb orb-2"></div>
<div class="bg-orb orb-3"></div>
<div class="petal-layer" aria-hidden="true">
    <svg class="petal" style="left:8%; animation-duration:15s;" width="22" height="22" viewBox="0 0 24 24"><path fill="#f472b6" d="M12 2C8 7 6 12 12 22C18 12 16 7 12 2Z"/></svg>
    <svg class="petal" style="left:28%; animation-duration:19s; animation-delay:-4s;" width="18" height="18" viewBox="0 0 24 24"><path fill="#c084fc" d="M12 2C8 7 6 12 12 22C18 12 16 7 12 2Z"/></svg>
    <svg class="petal" style="left:54%; animation-duration:16s; animation-delay:-8s;" width="20" height="20" viewBox="0 0 24 24"><path fill="#fb7185" d="M12 2C8 7 6 12 12 22C18 12 16 7 12 2Z"/></svg>
    <svg class="petal" style="left:78%; animation-duration:21s; animation-delay:-2s;" width="24" height="24" viewBox="0 0 24 24"><path fill="#f9a8d4" d="M12 2C8 7 6 12 12 22C18 12 16 7 12 2Z"/></svg>
    <svg class="petal" style="left:91%; animation-duration:17s; animation-delay:-11s;" width="16" height="16" viewBox="0 0 24 24"><path fill="#d8b4fe" d="M12 2C8 7 6 12 12 22C18 12 16 7 12 2Z"/></svg>
</div>
"""

PAGE_ONE_HTML = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BloomCycle AI — Women's Cycle & Vitality Intelligence</title>
    {BASE_CSS}
</head>
<body>
    {AMBIENT_BG_HTML}
    <div class="container">
        <div class="card">
            <div class="top-bar">
                <span class="badge">BloomCycle AI 2.0</span>
                <span class="phase-pill">Holistic Health &amp; Cycle Intelligence</span>
            </div>

            <div class="hero-header">
                <div>
                    <h1>Understand your body's rhythm</h1>
                    <p class="subtitle">Share a few gentle details to unlock your predicted period date, cycle calendar, vitality score, hormonal effects, and doctor-readiness check.</p>
                </div>
                <svg class="botanical-art" width="96" height="96" viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <circle cx="60" cy="60" r="54" fill="url(#glowGrad)"/>
                    <path d="M60 22C48 42 46 62 60 86C74 62 72 42 60 22Z" fill="url(#petalMain)"/>
                    <path d="M60 86C42 74 30 56 32 36C46 44 54 60 60 86Z" fill="#f472b6" fill-opacity="0.82"/>
                    <path d="M60 86C78 74 90 56 88 36C74 44 66 60 60 86Z" fill="#c084fc" fill-opacity="0.82"/>
                    <path d="M60 88C36 86 22 74 18 58C34 60 48 70 60 88Z" fill="#fbcfe8"/>
                    <path d="M60 88C84 86 98 74 102 58C86 60 72 70 60 88Z" fill="#e9d5ff"/>
                    <circle cx="60" cy="92" r="5" fill="#db2777"/>
                    <defs>
                        <radialGradient id="glowGrad" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(60 60) rotate(90) scale(54)">
                            <stop stop-color="#FCE7F3"/>
                            <stop offset="1" stop-color="#F3E8FF" stop-opacity="0.35"/>
                        </radialGradient>
                        <linearGradient id="petalMain" x1="60" y1="22" x2="60" y2="86" gradientUnits="userSpaceOnUse">
                            <stop stop-color="#EC4899"/>
                            <stop offset="1" stop-color="#9333EA"/>
                        </linearGradient>
                    </defs>
                </svg>
            </div>

            <form action="/result" method="POST">
                <div class="row-2">
                    <div class="form-group">
                        <label for="name">Your Name (optional)</label>
                        <input type="text" id="name" name="name" placeholder="e.g., Meera">
                    </div>
                    <div class="form-group">
                        <label for="age">Your Age (years)</label>
                        <input type="number" id="age" name="age" min="10" max="65" placeholder="e.g., 21" required>
                    </div>
                </div>

                <div class="form-group">
                    <label for="last_period">When did your last period start?</label>
                    <input type="date" id="last_period" name="last_period" required>
                </div>

                <div class="form-group">
                    <label>How does your period usually arrive?</label>
                    <div class="radio-group">
                        <div class="radio-option">
                            <input type="radio" id="exact" name="timing" value="exact" checked onchange="toggleDaysInput()">
                            <label for="exact">On Exact Date</label>
                        </div>
                        <div class="radio-option">
                            <input type="radio" id="before" name="timing" value="before" onchange="toggleDaysInput()">
                            <label for="before">Before Date</label>
                        </div>
                        <div class="radio-option">
                            <input type="radio" id="late" name="timing" value="late" onchange="toggleDaysInput()">
                            <label for="late">Late</label>
                        </div>
                    </div>
                </div>

                <div class="form-group hidden" id="offset_group">
                    <label for="offset_days" id="offset_label">How many days late or before?</label>
                    <input type="number" id="offset_days" name="offset_days" min="1" max="30" value="2">
                </div>

                <div class="row-3">
                    <div class="form-group">
                        <label for="flow">Flow Intensity</label>
                        <select id="flow" name="flow">
                            <option value="moderate" selected>Moderate</option>
                            <option value="light">Light</option>
                            <option value="heavy">Heavy / Clots</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label for="pain_level">Pain / Cramps</label>
                        <select id="pain_level" name="pain_level">
                            <option value="mild" selected>Mild / Manageable</option>
                            <option value="none">No Pain</option>
                            <option value="moderate">Moderate Cramps</option>
                            <option value="severe">Severe / Disruptive</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label for="lifestyle">Sleep &amp; Stress</label>
                        <select id="lifestyle" name="lifestyle">
                            <option value="balanced" selected>Balanced</option>
                            <option value="stressed">High Stress</option>
                            <option value="low_sleep">Low Sleep (&lt;6h)</option>
                        </select>
                    </div>
                </div>

                <button type="submit" class="btn">Next &rarr; Generate My Complete Health &amp; Cycle Report</button>
            </form>
        </div>
    </div>

    <script>
        function toggleDaysInput() {{
            const timing = document.querySelector('input[name="timing"]:checked').value;
            const group = document.getElementById('offset_group');
            const label = document.getElementById('offset_label');

            if (timing === 'exact') {{
                group.classList.add('hidden');
            }} else if (timing === 'before') {{
                group.classList.remove('hidden');
                label.textContent = 'How many days before the expected date does it usually come?';
            }} else {{
                group.classList.remove('hidden');
                label.textContent = 'How many days late does it usually come?';
            }}
        }}
    </script>
</body>
</html>
"""

PAGE_TWO_HTML = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Your Complete Cycle & Vitality Report — BloomCycle AI</title>
    {BASE_CSS}
</head>
<body>
    {AMBIENT_BG_HTML}
    <div class="container wide">
        <div class="card">
            <div class="top-bar">
                <span class="badge">Complete Cycle &amp; Health Report</span>
                <span class="phase-pill">Current Phase: {{{{ current_phase_name }}}}</span>
            </div>

            <h1>{{{{ greeting_title }}}}</h1>
            <p class="subtitle">Personalized next-month forecast, cycle vitality score, good vs. challenging hormonal effects, and medical guidance tailored for age {{{{ age }}}}.</p>

            <div class="dashboard-hero">
                <div class="result-box">
                    <div>
                        <div class="result-label">Assumed Next Period Date</div>
                        <div class="result-date">{{{{ next_date_formatted }}}}</div>
                        <div class="result-sub">{{{{ day_of_week }}}} &bull; {{{{ cycle_length }}}}-day cycle rhythm</div>
                    </div>
                    <div class="countdown-chip">{{{{ countdown_text }}}}</div>
                </div>

                <div class="ring-card">
                    <div class="ring-wrap">
                        <svg width="136" height="136" viewBox="0 0 136 136">
                            <circle cx="68" cy="68" r="56" stroke="#f3e8ff" stroke-width="12" fill="none"/>
                            <circle cx="68" cy="68" r="56" stroke="url(#ringGrad)" stroke-width="12" fill="none"
                                    stroke-linecap="round"
                                    stroke-dasharray="351.8"
                                    stroke-dashoffset="{{{{ ring_dashoffset }}}}"
                                    transform="rotate(-90 68 68)"/>
                            <defs>
                                <linearGradient id="ringGrad" x1="0" y1="0" x2="136" y2="136">
                                    <stop stop-color="#ec4899"/>
                                    <stop offset="1" stop-color="#8b5cf6"/>
                                </linearGradient>
                            </defs>
                        </svg>
                        <div class="ring-center">
                            <strong>Day {{{{ current_day_num }}}}</strong>
                            <span>of {{{{ cycle_length }}}} days</span>
                        </div>
                    </div>
                    <strong style="font-size:13.5px; color:#6b21a8;">{{{{ current_phase_name }}}}</strong>
                </div>

                <div class="score-card">
                    <div>
                        <div class="score-header">
                            <span class="result-label" style="margin:0;">Cycle Health Score</span>
                            <span class="score-num" style="color: {{{{ score_color }}}};">{{{{ health_score }}}}/100</span>
                        </div>
                        <div class="score-bar-bg">
                            <div class="score-bar-fill" style="width: {{{{ health_score }}}}%;"></div>
                        </div>
                        <strong style="font-size:14.5px; display:block; margin-bottom:4px;">{{{{ health_rating }}}}</strong>
                    </div>
                    <p style="font-size:12.8px; color:#5c4b5c; line-height:1.5;">{{{{ health_summary }}}}</p>
                </div>
            </div>

            <div class="info-grid-4">
                <div class="info-tile">
                    <span>Last Period Started</span>
                    <strong>{{{{ last_date_formatted }}}}</strong>
                </div>
                <div class="info-tile">
                    <span>Arrival Pattern</span>
                    <strong>{{{{ timing_summary }}}}</strong>
                </div>
                <div class="info-tile">
                    <span>Estimated Ovulation</span>
                    <strong>{{{{ ovulation_formatted }}}}</strong>
                </div>
                <div class="info-tile">
                    <span>6-Day Fertile Window</span>
                    <strong>{{{{ fertile_window }}}}</strong>
                </div>
            </div>

            <div class="doctor-box {{{{ doctor_box_class }}}}">
                <span class="doc-badge">Do I Need a Doctor? &bull; {{{{ doctor_status_title }}}}</span>
                <p><strong>Personalized Assessment:</strong> {{{{ doctor_main_advice }}}}</p>
                <p style="font-size:13px; font-weight:700; margin-bottom:6px;">Always consult a gynecologist if you ever notice these warning signs:</p>
                <ul class="red-flags">
                    <li>Soaking through a pad or tampon every 1–2 hours</li>
                    <li>Periods lasting longer than 7–8 days regularly</li>
                    <li>Severe pain that stops you from school, work, or sleep</li>
                    <li>Cycles shorter than 21 days or longer than 35–40 days</li>
                    <li>Bleeding between periods or sudden missed periods</li>
                    <li>Dizziness, extreme paleness, or shortness of breath</li>
                </ul>
            </div>

            <div class="effects-grid">
                <div class="effect-card effect-good">
                    <h2>Good Effects (Body &amp; Mind Benefits)</h2>
                    <ul>
                        {{% for item in good_effects %}}
                        <li>{{{{ item }}}}</li>
                        {{% endfor %}}
                    </ul>
                </div>
                <div class="effect-card effect-bad">
                    <h2>Challenging Effects (Watch-Outs)</h2>
                    <ul>
                        {{% for item in bad_effects %}}
                        <li>{{{{ item }}}}</li>
                        {{% endfor %}}
                    </ul>
                </div>
            </div>

            <div class="section-grid">
                <div class="panel">
                    <h2>Phase Knowledge &amp; Age Insight</h2>
                    <p><strong>{{{{ current_phase_name }}}}:</strong> {{{{ current_phase_desc }}}}</p>
                    <p><strong>Age {{{{ age }}}} Context:</strong> {{{{ age_insight }}}}</p>
                    <p><strong>Best Foods:</strong> {{{{ phase_nutrition }}}}</p>
                    <p><strong>Gentle Movement:</strong> {{{{ phase_movement }}}}</p>
                </div>

                <div class="panel">
                    <h2>Predicted Cycle Calendar ({{{{ cal_month_name }}}})</h2>
                    <p style="font-size:12.5px;">
                        <span style="color:#ec4899; font-weight:700;">&#9632; Period</span> &nbsp;
                        <span style="color:#7e22ce; font-weight:700;">&#9632; Ovulation</span> &nbsp;
                        <span style="color:#9333ea; font-weight:700;">&#9632; Fertile Window</span>
                    </p>
                    <div class="mini-cal">
                        <div class="cal-title">{{{{ cal_month_name }}}}</div>
                        <div class="cal-grid">
                            <div class="cal-head">Mon</div><div class="cal-head">Tue</div><div class="cal-head">Wed</div>
                            <div class="cal-head">Thu</div><div class="cal-head">Fri</div><div class="cal-head">Sat</div><div class="cal-head">Sun</div>
                            {{% for cell in calendar_cells %}}
                                <div class="cal-day {{{{ cell.css }}}}">{{{{ cell.label }}}}</div>
                            {{% endfor %}}
                        </div>
                    </div>
                </div>

                <div class="panel">
                    <h2>Instant Symptom Relief &amp; Breathing</h2>
                    <div class="symptom-chips">
                        <button type="button" class="chip-btn active" onclick="showTip('cramps', this)">Cramps</button>
                        <button type="button" class="chip-btn" onclick="showTip('tired', this)">Low Energy</button>
                        <button type="button" class="chip-btn" onclick="showTip('headache', this)">Headache</button>
                        <button type="button" class="chip-btn" onclick="showTip('anxious', this)">Mood / PMS</button>
                        <button type="button" class="chip-btn" onclick="showTip('bloated', this)">Bloated</button>
                    </div>
                    <div class="live-tip" id="live_tip_box">
                        Warmth on the lower belly relaxes uterine muscles. Try a heating pad, warm ginger or chamomile tea, and cut back on heavy caffeine.
                    </div>
                    <div class="breath-box">
                        <div class="breath-orb"></div>
                        <div>
                            <strong style="font-size:14px;">Calm-Wave Breathing Circle</strong>
                            <p style="margin:4px 0 0; font-size:12.8px;">Inhale slowly as the orb expands (4s), and exhale gently as it softens (4s) to ease tension.</p>
                        </div>
                    </div>
                </div>

                <div class="panel">
                    <h2>Daily Self-Care Checklist</h2>
                    <p>Tap items as you complete them today:</p>
                    <label class="habit-item"><input type="checkbox"> Drink 6–8 glasses of water today</label>
                    <label class="habit-item"><input type="checkbox"> Eat iron + Vitamin C rich foods (greens, lentils, citrus, dates)</label>
                    <label class="habit-item"><input type="checkbox"> Include magnesium or healthy fats (nuts, seeds, bananas)</label>
                    <label class="habit-item"><input type="checkbox"> Take 10–20 minutes of gentle movement or rest</label>
                </div>
            </div>

            <div class="btn-row no-print">
                <a href="/" class="btn btn-secondary">&larr; Edit Details / Check Another Date</a>
                <button type="button" class="btn" onclick="window.print()">Save / Print My Cycle Report</button>
            </div>

            <p class="disclaimer">
                Educational Wellness Tool: Cycle predictions are estimates based on your personal timing pattern and a 28-day baseline. Stress, travel, sleep, and nutrition can shift dates naturally. Consult a healthcare professional for medical advice.
            </p>
        </div>
    </div>

    <script>
        const tips = {{
            cramps: "Warmth on the lower belly relaxes uterine muscles. Try a heating pad, warm ginger or chamomile tea, and cut back on heavy caffeine.",
            tired: "Pair iron-rich foods (lentils, spinach, beans, dates) with Vitamin C (citrus, bell peppers) and aim for restorative sleep.",
            headache: "Rehydrate with water or electrolytes, rest your eyes from screens, and add magnesium-rich snacks like almonds or pumpkin seeds.",
            anxious: "Hormonal shifts before a period can lower serotonin. Try slow breathing, steady meals with complex carbs, and a lighter workload.",
            bloated: "Drinking water helps flush excess sodium, while peppermint tea and gentle walking support digestion."
        }};

        function showTip(key, btn) {{
            document.querySelectorAll('.chip-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            document.getElementById('live_tip_box').textContent = tips[key];
        }}
    </script>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def home():
    return render_template_string(PAGE_ONE_HTML)


@app.route("/result", methods=["POST"])
def result():
    name = request.form.get("name", "").strip()
    age_str = request.form.get("age", "").strip()
    last_period_str = request.form.get("last_period", "").strip()
    timing = request.form.get("timing", "exact")
    offset_str = request.form.get("offset_days", "0").strip()
    flow = request.form.get("flow", "moderate")
    pain_level = request.form.get("pain_level", "mild")
    lifestyle = request.form.get("lifestyle", "balanced")

    if not age_str or not last_period_str:
        return redirect(url_for("home"))

    age = int(age_str)
    last_date = datetime.strptime(last_period_str, "%Y-%m-%d").date()
    today = date.today()
    offset_days = int(offset_str) if offset_str.isdigit() else 0

    base_cycle = 28
    if timing == "before":
        cycle_length = max(18, base_cycle - offset_days)
        timing_summary = f"{offset_days} day{'s' if offset_days != 1 else ''} early"
    elif timing == "late":
        cycle_length = base_cycle + offset_days
        timing_summary = f"{offset_days} day{'s' if offset_days != 1 else ''} late"
    else:
        cycle_length = base_cycle
        timing_summary = "On exact date"

    assumed_next_date = last_date + timedelta(days=cycle_length)

    days_until = (assumed_next_date - today).days
    if days_until > 1:
        countdown_text = f"In {days_until} days"
    elif days_until == 1:
        countdown_text = "Expected tomorrow"
    elif days_until == 0:
        countdown_text = "Expected today"
    else:
        countdown_text = f"{abs(days_until)} day{'s' if abs(days_until) != 1 else ''} past estimated date"

    ovulation_date = assumed_next_date - timedelta(days=14)
    fertile_start = ovulation_date - timedelta(days=4)
    fertile_end = ovulation_date + timedelta(days=1)

    days_since_last = (today - last_date).days
    if days_since_last < 0:
        current_day_num = 1
        current_phase_name = "Pre-Cycle Start"
        current_phase_desc = "Your selected last-period date is in the future relative to today; this preview reflects your configured cycle settings."
        phase_nutrition = "Balanced whole foods, leafy greens, nuts, seeds, and steady hydration."
        phase_movement = "Light walking, stretching, or your preferred regular exercise."
    else:
        current_day_num = (days_since_last % cycle_length) + 1
        ov_day_num = max(8, cycle_length - 14)

        if current_day_num <= 5:
            current_phase_name = "Menstrual Phase"
            current_phase_desc = "Estrogen and progesterone are low while the uterine lining sheds. Rest, warmth, and iron replenishment help most."
            phase_nutrition = "Iron-rich foods (lentils, spinach, beans, dates), warm soups, and herbal teas."
            phase_movement = "Gentle yoga, slow walks, and restorative stretching."
        elif current_day_num < ov_day_num - 1:
            current_phase_name = "Follicular Phase"
            current_phase_desc = "Rising estrogen supports sharper mental focus, brighter mood, and gradually growing energy."
            phase_nutrition = "Fresh vegetables, lean proteins, fermented foods, and pumpkin or flax seeds."
            phase_movement = "Brisk walking, cardio, strength training, or active hobbies."
        elif current_day_num <= ov_day_num + 1:
            current_phase_name = "Ovulation Window"
            current_phase_desc = "Estrogen peaks and ovulation occurs, often bringing peak energy, sociability, and clarity."
            phase_nutrition = "Antioxidant-rich berries, colorful vegetables, whole grains, and plenty of water."
            phase_movement = "Higher-energy workouts, running, dancing, or group activities."
        else:
            current_phase_name = "Luteal Phase"
            current_phase_desc = "Progesterone rises after ovulation; some people feel calmer and cozier while others notice PMS or bloating."
            phase_nutrition = "Magnesium and B6 foods (bananas, oats, sweet potatoes, chickpeas, sunflower seeds)."
            phase_movement = "Pilates, moderate strength work, swimming, or calming walks."

    progress_ratio = min(1.0, max(0.0, current_day_num / max(1, cycle_length)))
    ring_circumference = 351.8
    ring_dashoffset = round(ring_circumference * (1.0 - progress_ratio), 1)

    # Health score calculation (0-100)
    score = 92
    if not (21 <= cycle_length <= 35):
        score -= 14
    if flow == "heavy":
        score -= 10
    elif flow == "light":
        score -= 3
    if pain_level == "moderate":
        score -= 8
    elif pain_level == "severe":
        score -= 18
    if lifestyle in ("stressed", "low_sleep"):
        score -= 7
    health_score = max(35, min(99, score))

    if health_score >= 80:
        health_rating = "Healthy & Balanced Rhythm"
        health_color = "#059669"
        health_summary = "Your cycle length, symptoms, and daily habits look well aligned."
    elif health_score >= 60:
        health_rating = "Moderately Balanced — Room for Care"
        health_color = "#d97706"
        health_summary = "Small tweaks to sleep, stress, hydration, or symptom care may boost comfort."
    else:
        health_rating = "Needs Extra Attention"
        health_color = "#dc2626"
        health_summary = "Noticeable discomfort or cycle timing shifts—consider tracking closely and speaking with a doctor."

    # Doctor triage guidance
    if pain_level == "severe" or flow == "heavy" or not (21 <= cycle_length <= 35):
        doctor_box_class = "doc-amber" if pain_level != "severe" else "doc-red"
        doctor_status_title = "Worth Consulting a Doctor"
        doctor_main_advice = (
            f"Based on your inputs ({flow} flow, {pain_level} pain, and a {cycle_length}-day cycle), "
            "a routine or targeted visit with a healthcare provider or gynecologist is a smart idea to rule out iron deficiency, hormonal imbalances, or other treatable causes."
        )
    else:
        doctor_box_class = "doc-green"
        doctor_status_title = "Generally Reassuring — Routine Care"
        doctor_main_advice = (
            f"A {cycle_length}-day cycle with {pain_level} discomfort generally fits normal patterns. "
            "No urgent doctor visit is indicated from these inputs alone—keep tracking and schedule routine checkups as recommended for your age."
        )

    if age < 18:
        age_insight = "In teen years, hormone cycles often take time to become regular, and cycle lengths from 21 to 45 days can be seen."
    elif age <= 39:
        age_insight = "During adulthood (20s–30s), cycles often follow a steadier pattern, though stress, illness, travel, and weight shifts still cause occasional variation."
    else:
        age_insight = "In your 40s and beyond, gradual hormonal shifts can change cycle length, flow, or sleep—tracking helps spot patterns early."

    good_effects = [
        "Natural monthly hormone signaling supports bone density, heart health, and reproductive function.",
        "Rising estrogen in the first half of the cycle often supports mood, focus, and physical stamina.",
        "Tracking your cycle helps you anticipate energy dips, plan rest, and spot personal patterns early.",
        "Understanding your body builds self-awareness around sleep, nutrition, and stress recovery.",
    ]

    bad_effects = [
        "Prostaglandins and hormone shifts can trigger cramps, lower back aches, headaches, or breast tenderness.",
        "Water retention or shifts in progesterone before a period can cause bloating or mood changes.",
        "Heavier bleeding can lower iron stores over time, leading to tiredness or lightheadedness.",
        "Stress, poor sleep, or illness can make a period arrive earlier or later than expected.",
    ]

    # Build calendar for the month of assumed_next_date
    cal_year = assumed_next_date.year
    cal_month = assumed_next_date.month
    cal_month_name = f"{calendar.month_name[cal_month]} {cal_year}"
    first_weekday, num_days = calendar.monthrange(cal_year, cal_month)

    period_days = {
        (assumed_next_date + timedelta(days=d)) for d in range(5)
    }
    fertile_days = {
        (fertile_start + timedelta(days=d))
        for d in range((fertile_end - fertile_start).days + 1)
    }

    calendar_cells = []
    for _ in range(first_weekday):
        calendar_cells.append({"label": "", "css": "cal-empty"})

    for day_num in range(1, num_days + 1):
        d_obj = date(cal_year, cal_month, day_num)
        css = ""
        if d_obj in period_days:
            css = "cal-period"
        elif d_obj == ovulation_date:
            css = "cal-ov"
        elif d_obj in fertile_days:
            css = "cal-fertile"
        calendar_cells.append({"label": str(day_num), "css": css})

    greeting_title = f"{name}'s Cycle & Vitality Report" if name else "Your Cycle & Vitality Report"

    return render_template_string(
        PAGE_TWO_HTML,
        greeting_title=greeting_title,
        age=age,
        last_date_formatted=last_date.strftime("%b %d, %Y"),
        next_date_formatted=assumed_next_date.strftime("%B %d, %Y"),
        day_of_week=assumed_next_date.strftime("%A"),
        cycle_length=cycle_length,
        timing_summary=timing_summary,
        countdown_text=countdown_text,
        ovulation_formatted=ovulation_date.strftime("%b %d, %Y"),
        fertile_window=f"{fertile_start.strftime('%b %d')} – {fertile_end.strftime('%b %d')}",
        current_day_num=current_day_num,
        current_phase_name=current_phase_name,
        current_phase_desc=current_phase_desc,
        phase_nutrition=phase_nutrition,
        phase_movement=phase_movement,
        ring_dashoffset=ring_dashoffset,
        health_score=health_score,
        health_rating=health_rating,
        health_color=health_color,
        health_summary=health_summary,
        doctor_box_class=doctor_box_class,
        doctor_status_title=doctor_status_title,
        doctor_main_advice=doctor_main_advice,
        age_insight=age_insight,
        good_effects=good_effects,
        bad_effects=bad_effects,
        cal_month_name=cal_month_name,
        calendar_cells=calendar_cells,
    )


if __name__ == "__main__":
    app.run(debug=True)
