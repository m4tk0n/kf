<!-- 1. MĚSÍČNÍ POHLED -->
<div id="monthly-view">
    <div class="month-picker">
        <span id="prev-month" class="nav-btn">&lt;</span>
        <span id="month-display"></span>
        <span id="next-month" class="nav-btn">&gt;</span>
    </div>

    <div class="weekdays">
        <div>Po</div><div>Út</div><div>St</div><div>Čt</div><div>Pá</div><div>So</div><div>Ne</div>
    </div>

    <div id="calendar" class="calendar-grid"></div>
</div>

<!-- 2. ROČNÍ POHLED -->
<div id="yearly-view" class="hidden">
    <div class="year-picker">
        <span id="prev-year" class="nav-btn">&lt;</span>
        <span id="year-display">2026</span>
        <span id="next-year" class="nav-btn">&gt;</span>
    </div>
    <div id="yearly-container" class="yearly-container"></div>
</div>

<!-- 2a. ROČNÍ SEZNAM ZÁVODNÍCH AKCÍ -->
<div id="races-view" class="hidden">
    <div class="year-picker">
        <span id="prev-races-year" class="nav-btn">&lt;</span>
        <span id="races-year-display"></span>
        <span id="next-races-year" class="nav-btn">&gt;</span>
    </div>
    <div id="races-next-event-info" class="races-next-event hidden" aria-live="polite"></div>
    <div id="races-container" class="races-container"></div>
</div>
