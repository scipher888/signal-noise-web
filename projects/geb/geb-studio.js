/* ============================================================================
 * THE ETERNAL GOLDEN BRAID — Interactive GEB Strange Loop Studio
 * Pure browser JS + SVG + HTML5 Canvas + Web Audio API synthesis
 * ============================================================================ */

(() => {
  "use strict";

  const video = document.getElementById("essayVideo");
  const strangeLoopToggle = document.getElementById("strangeLoopToggle");
  if (video && strangeLoopToggle) {
    video.loop = strangeLoopToggle.checked;
    strangeLoopToggle.addEventListener("change", () => {
      video.loop = strangeLoopToggle.checked;
    });
  }

  const tabs = Array.from(document.querySelectorAll(".geb-lab-tab"));
  const panels = Array.from(document.querySelectorAll(".geb-lab-panel"));

  function activateLab(labId) {
    tabs.forEach((t) => t.classList.toggle("active", t.dataset.target === labId));
    panels.forEach((p) => p.classList.toggle("active", p.id === labId));
  }

  tabs.forEach((tab) => {
    tab.addEventListener("click", () => activateLab(tab.dataset.target));
  });

  document.querySelectorAll(".geb-act-chip").forEach((chip) => {
    chip.addEventListener("click", () => {
      const t = parseFloat(chip.dataset.time || "0");
      const lab = chip.dataset.lab;
      if (lab) activateLab(lab);
      if (video && Number.isFinite(t)) {
        try {
          video.currentTime = t;
          video.play().catch(() => {});
        } catch (_) {}
      }
    });
  });

  // --------------------------------------------------------------------------
  // LAB I — THE MIU PUZZLE WORKBENCH + MOD-3 BALCONY X-RAY
  // --------------------------------------------------------------------------
  let miuStack = [{ str: "MI", rule: "Axiom" }];
  let balconyUnlocked = false;

  const miuCurrentEl = document.getElementById("miuCurrent");
  const miuHistoryEl = document.getElementById("miuHistory");
  const miuStatusEl = document.getElementById("miuStatus");
  const rule1Btn = document.getElementById("rule1Btn");
  const rule2Btn = document.getElementById("rule2Btn");
  const rule3Btn = document.getElementById("rule3Btn");
  const rule4Btn = document.getElementById("rule4Btn");
  const miuUndoBtn = document.getElementById("miuUndoBtn");
  const miuResetBtn = document.getElementById("miuResetBtn");
  const miuBalconyBtn = document.getElementById("miuBalconyBtn");
  const miuXrayLocked = document.getElementById("miuXrayLocked");
  const miuXrayBox = document.getElementById("miuXrayBox");
  const miuICountEl = document.getElementById("miuICount");
  const miuIModEl = document.getElementById("miuIMod");
  const modNode1 = document.getElementById("modNode1");
  const modNode2 = document.getElementById("modNode2");

  function renderMiu() {
    const cur = miuStack[miuStack.length - 1].str;
    miuCurrentEl.textContent = cur;
    const iCount = (cur.match(/I/g) || []).length;
    const mod = iCount % 3;

    rule1Btn.disabled = !cur.endsWith("I") || cur.length > 80;
    rule2Btn.disabled = cur.length > 48;
    rule3Btn.disabled = !cur.includes("III");
    rule4Btn.disabled = !cur.includes("UU");
    miuUndoBtn.disabled = miuStack.length <= 1;

    miuStatusEl.textContent = `Moves: ${miuStack.length - 1} · Length: ${cur.length} · Goal: MU`;

    miuHistoryEl.innerHTML = miuStack
      .map(
        (item, idx) =>
          `<div class="geb-miu-step"><strong>#${idx}</strong> [${item.rule}] → <span style="color:#fae09c">${item.str}</span></div>`
      )
      .reverse()
      .join("");

    miuICountEl.textContent = String(iCount);
    miuIModEl.textContent = String(mod);
    if (modNode1 && modNode2) {
      modNode1.setAttribute("fill", mod === 1 ? "rgba(94,168,255,0.34)" : "rgba(94,168,255,0.08)");
      modNode1.setAttribute("stroke-width", mod === 1 ? "3.5" : "1.5");
      modNode2.setAttribute("fill", mod === 2 ? "rgba(68,200,162,0.34)" : "rgba(68,200,162,0.08)");
      modNode2.setAttribute("stroke-width", mod === 2 ? "3.5" : "1.5");
    }
  }

  rule1Btn.addEventListener("click", () => {
    const cur = miuStack[miuStack.length - 1].str;
    if (cur.endsWith("I")) {
      miuStack.push({ str: cur + "U", rule: "Rule I (xI→xIU)" });
      renderMiu();
    }
  });
  rule2Btn.addEventListener("click", () => {
    const cur = miuStack[miuStack.length - 1].str;
    const tail = cur.slice(1);
    if (cur.length <= 48) {
      miuStack.push({ str: "M" + tail + tail, rule: "Rule II (Mx→Mxx)" });
      renderMiu();
    }
  });
  rule3Btn.addEventListener("click", () => {
    const cur = miuStack[miuStack.length - 1].str;
    if (cur.includes("III")) {
      miuStack.push({ str: cur.replace("III", "U"), rule: "Rule III (III→U)" });
      renderMiu();
    }
  });
  rule4Btn.addEventListener("click", () => {
    const cur = miuStack[miuStack.length - 1].str;
    if (cur.includes("UU")) {
      miuStack.push({ str: cur.replace("UU", ""), rule: "Rule IV (UU→∅)" });
      renderMiu();
    }
  });
  miuUndoBtn.addEventListener("click", () => {
    if (miuStack.length > 1) {
      miuStack.pop();
      renderMiu();
    }
  });
  miuResetBtn.addEventListener("click", () => {
    miuStack = [{ str: "MI", rule: "Axiom" }];
    renderMiu();
  });
  miuBalconyBtn.addEventListener("click", () => {
    balconyUnlocked = !balconyUnlocked;
    miuXrayBox.classList.toggle("visible", balconyUnlocked);
    miuXrayLocked.style.display = balconyUnlocked ? "none" : "block";
    miuBalconyBtn.textContent = balconyUnlocked
      ? "↓ Return Inside the System"
      : "↑ Jump to the Balcony (Mod-3 X-Ray)";
    renderMiu();
  });
  renderMiu();

  // --------------------------------------------------------------------------
  // LAB II — BACH'S CRAB CANON & RISING CANON (WEB AUDIO API)
  // --------------------------------------------------------------------------
  let audioCtx = null;
  function ensureAudio() {
    if (!audioCtx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      audioCtx = new AC();
    }
    if (audioCtx.state === "suspended") audioCtx.resume();
    return audioCtx;
  }

  function midiToHz(midi) {
    return 440 * Math.pow(2, (midi - 69) / 12);
  }

  function playHarpsichordNote(midi, dur = 0.42, vol = 0.16, pan = 0, warm = false) {
    const ctx = ensureAudio();
    const now = ctx.currentTime;
    const freq = midiToHz(midi);

    const osc1 = ctx.createOscillator();
    const osc2 = ctx.createOscillator();
    osc1.type = warm ? "triangle" : "sawtooth";
    osc2.type = "sine";
    osc1.frequency.setValueAtTime(freq, now);
    osc2.frequency.setValueAtTime(freq * 2, now);

    const filter = ctx.createBiquadFilter();
    filter.type = "lowpass";
    filter.frequency.setValueAtTime(warm ? 1600 : 3200, now);
    filter.frequency.exponentialRampToValueAtTime(warm ? 550 : 900, now + dur);

    const gain = ctx.createGain();
    gain.gain.setValueAtTime(0.0001, now);
    gain.gain.linearRampToValueAtTime(vol, now + 0.008);
    gain.gain.exponentialRampToValueAtTime(0.0001, now + dur);

    const osc2Gain = ctx.createGain();
    osc2Gain.gain.value = warm ? 0.25 : 0.45;

    if (ctx.createStereoPanner) {
      const panner = ctx.createStereoPanner();
      panner.pan.value = Math.max(-0.9, Math.min(0.9, pan));
      gain.connect(panner);
      panner.connect(ctx.destination);
    } else {
      gain.connect(ctx.destination);
    }

    osc1.connect(filter);
    osc2.connect(osc2Gain);
    osc2Gain.connect(filter);
    filter.connect(gain);

    osc1.start(now);
    osc2.start(now);
    osc1.stop(now + dur + 0.04);
    osc2.stop(now + dur + 0.04);
  }

  const DEFAULT_CRAB = [
    60, 63, 67, 72, 70, 67, 65, 63,
    62, 67, 71, 74, 72, 70, 68, 67,
    63, 67, 72, 75, 74, 72, 67, 60,
  ];
  const C_MINOR_SCALE = [60, 62, 63, 65, 67, 68, 70, 71, 72, 74, 75];
  let crabNotes = [...DEFAULT_CRAB];
  let crabTimer = null;
  let crabStep = -1;

  const crabRollEl = document.getElementById("crabRoll");
  const crabTempoInput = document.getElementById("crabTempo");
  const crabTempoVal = document.getElementById("crabTempoVal");

  function renderCrabRoll(activeFwd = -1, activeRev = -1) {
    const mirrorLine = `<div class="geb-mirror-line"></div>`;
    const retro = [...crabNotes].reverse();
    const cols = crabNotes
      .map((m, i) => {
        const yFwd = ((m - 58) / 19) * 112 + 12;
        const yRev = ((retro[i] - 58) / 19) * 112 + 4;
        const litF = i === activeFwd ? "lit" : "";
        const litR = i === activeRev ? "lit" : "";
        return `<div class="geb-pr-col" data-idx="${i}" title="Click to change pitch">
          <div class="geb-pr-rev ${litR}" style="bottom:${yRev}px"></div>
          <div class="geb-pr-fwd ${litF}" style="bottom:${yFwd}px"></div>
        </div>`;
      })
      .join("");
    crabRollEl.innerHTML = mirrorLine + cols;
    crabRollEl.querySelectorAll(".geb-pr-col").forEach((col) => {
      col.addEventListener("click", () => {
        const idx = parseInt(col.dataset.idx, 10);
        const curPos = C_MINOR_SCALE.indexOf(crabNotes[idx]);
        const nextNote = C_MINOR_SCALE[(curPos + 1) % C_MINOR_SCALE.length];
        crabNotes[idx] = nextNote;
        playHarpsichordNote(nextNote, 0.35, 0.14, 0, false);
        renderCrabRoll(crabStep, crabStep >= 0 ? crabNotes.length - 1 - crabStep : -1);
      });
    });
  }

  function stopCrab() {
    if (crabTimer) {
      clearInterval(crabTimer);
      crabTimer = null;
    }
    crabStep = -1;
    renderCrabRoll(-1, -1);
  }

  function startCrab(mode) {
    stopCrab();
    stopRising();
    ensureAudio();
    crabStep = 0;
    const bpm = parseInt(crabTempoInput.value, 10) || 104;
    const stepMs = (60 / bpm) * 500;

    const tick = () => {
      const n = crabNotes.length;
      if (crabStep >= n) {
        stopCrab();
        return;
      }
      const fwdIdx = crabStep;
      const revIdx = n - 1 - crabStep;
      const panF = -0.65 + (fwdIdx / (n - 1)) * 1.3;
      const panR = 0.65 - (fwdIdx / (n - 1)) * 1.3;

      if (mode === "both" || mode === "fwd") {
        playHarpsichordNote(crabNotes[fwdIdx], (stepMs / 1000) * 1.65, 0.14, panF, false);
      }
      if (mode === "both" || mode === "rev") {
        playHarpsichordNote(crabNotes[revIdx] - 12, (stepMs / 1000) * 1.85, 0.15, panR, true);
      }
      renderCrabRoll(
        mode === "both" || mode === "fwd" ? fwdIdx : -1,
        mode === "both" || mode === "rev" ? revIdx : -1
      );
      crabStep++;
    };
    tick();
    crabTimer = setInterval(tick, stepMs);
  }

  document.getElementById("crabBothBtn").addEventListener("click", () => startCrab("both"));
  document.getElementById("crabFwdBtn").addEventListener("click", () => startCrab("fwd"));
  document.getElementById("crabRevBtn").addEventListener("click", () => startCrab("rev"));
  document.getElementById("crabStopBtn").addEventListener("click", stopCrab);
  document.getElementById("crabResetBtn").addEventListener("click", () => {
    crabNotes = [...DEFAULT_CRAB];
    renderCrabRoll(-1, -1);
  });
  crabTempoInput.addEventListener("input", () => {
    crabTempoVal.textContent = `${crabTempoInput.value} BPM`;
  });
  renderCrabRoll();

  let risingTimer = null;
  let risingTick = 0;
  const risingStatusEl = document.getElementById("risingStatus");
  const risingKeyPills = Array.from(document.querySelectorAll("#risingKeys .geb-key-pill"));
  const RISING_NAMES = ["C minor", "D minor (+2)", "E minor (+4)", "F♯ minor (+6)", "G♯ minor (+8)", "A♯ minor (+10)", "C′ minor (+12 Octave!)"];
  const CANON_SUBJECT = [0, 3, 7, 8, 7, 5];

  function stopRising() {
    if (risingTimer) {
      clearInterval(risingTimer);
      risingTimer = null;
    }
    risingStatusEl.textContent = "Ready · Key of C minor";
  }

  document.getElementById("risingPlayBtn").addEventListener("click", () => {
    stopCrab();
    stopRising();
    ensureAudio();
    risingTick = 0;

    const step = () => {
      const cycle = Math.floor(risingTick / 6);
      const noteInCycle = risingTick % 6;
      const keyIdx = cycle % 6;
      const baseSemis = keyIdx * 2;
      const iv = CANON_SUBJECT[noteInCycle];
      const rawMidi = 60 + baseSemis + iv;

      [-12, 0, 12].forEach((shift) => {
        const m = rawMidi + shift;
        if (m >= 48 && m <= 84) {
          const w = Math.exp(-0.5 * Math.pow((m - 69) / 8.5, 2));
          if (w > 0.16) playHarpsichordNote(m, 0.56, 0.11 * w, shift * 0.03, shift < 0);
        }
      });

      const pillIdx = cycle > 0 && keyIdx === 0 ? 6 : keyIdx;
      risingKeyPills.forEach((p, idx) => p.classList.toggle("active", idx === pillIdx));
      risingStatusEl.textContent = `Climbing · Cycle ${cycle + 1} · ${RISING_NAMES[pillIdx]}`;
      risingTick++;
    };
    step();
    risingTimer = setInterval(step, 380);
  });
  document.getElementById("risingStopBtn").addEventListener("click", stopRising);

  // --------------------------------------------------------------------------
  // LAB III — ESCHER PENROSE STAIRCASE & DROSTE RECURSIVE SPIRAL
  // --------------------------------------------------------------------------
  const penroseSvg = document.getElementById("penroseSvg");
  const penroseSpeedInput = document.getElementById("penroseSpeed");
  const penroseDirBtn = document.getElementById("penroseDirBtn");
  const penroseBreakBtn = document.getElementById("penroseBreakBtn");
  const penroseCaption = document.getElementById("penroseCaption");

  const PENROSE_PTS = [
    [115, 265], [148, 236], [181, 207], [214, 178], [247, 149],
    [292, 134], [337, 120], [382, 106], [427, 92],
    [452, 134], [442, 178], [432, 222], [422, 266],
    [364, 282], [302, 298], [238, 308], [174, 294],
  ];
  let penrosePos = 0;
  let penroseDir = 1;
  let penroseBroken = false;

  penroseDirBtn.addEventListener("click", () => { penroseDir *= -1; });
  penroseBreakBtn.addEventListener("click", () => {
    penroseBroken = !penroseBroken;
    penroseBreakBtn.textContent = penroseBroken ? "↺ Restore Impossible Loop" : "✦ Break the 2D Illusion";
    penroseCaption.textContent = penroseBroken
      ? "3D Reality Revealed: the staircase actually has a vertical gap hidden by perspective!"
      : "Closed Loop: every corner climbs +4 steps, net height = 0.";
  });

  function drawPenrose() {
    const spd = parseFloat(penroseSpeedInput.value) || 0;
    penrosePos = (penrosePos + 0.045 * spd * penroseDir + PENROSE_PTS.length) % PENROSE_PTS.length;
    const i0 = Math.floor(penrosePos);
    const i1 = (i0 + 1) % PENROSE_PTS.length;
    const frac = penrosePos - i0;
    const hop = Math.sin(frac * Math.PI) * 12;

    const getPt = (idx) => {
      const [x, y] = PENROSE_PTS[idx];
      if (!penroseBroken) return [x, y];
      return [x + (idx < 9 ? -14 : 14), y + (idx < 9 ? -28 : 28)];
    };

    const [x0, y0] = getPt(i0);
    const [x1, y1] = getPt(i1);
    const cx = x0 + (x1 - x0) * frac;
    const cy = y0 + (y1 - y0) * frac - 16 - hop;

    let html = `<rect width="560" height="400" fill="#05080f"/>`;
    if (penroseBroken) {
      html += `<line x1="115" y1="240" x2="174" y2="322" stroke="#f0566b" stroke-width="2" stroke-dasharray="5 5"/>
               <text x="280" y="372" text-anchor="middle" fill="#f0566b" font-family="monospace" font-size="13">HIDDEN 3D VERTICAL GAP EXPOSED!</text>`;
    } else {
      html += `<polygon points="88,274 252,126 462,74 454,274 238,342 88,306" fill="rgba(232,113,88,0.07)" stroke="rgba(232,113,88,0.45)" stroke-width="1.3"/>
               <text x="280" y="372" text-anchor="middle" fill="#fae09c" font-family="monospace" font-size="12">LOCALLY VALID AT EVERY CORNER · GLOBALLY IMPOSSIBLE</text>`;
    }

    PENROSE_PTS.forEach((_, idx) => {
      const [sx, sy] = getPt(idx);
      const active = idx === i0;
      html += `<polygon points="${sx - 18},${sy} ${sx + 18},${sy} ${sx + 18},${sy + 14} ${sx - 18},${sy + 14}" fill="${active ? "rgba(232,185,89,0.45)" : "rgba(232,113,88,0.22)"}" stroke="#e87158" stroke-width="1.1"/>
               <polygon points="${sx - 18},${sy} ${sx},${sy - 10} ${sx + 20},${sy - 4} ${sx + 2},${sy + 6}" fill="${active ? "#fae09c" : "rgba(244,236,224,0.22)"}" stroke="${active ? "#fae09c" : "#f9a18c"}" stroke-width="1.2"/>`;
    });

    html += `<circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="10" fill="#fae09c"/>
             <circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="16" fill="none" stroke="#fae09c" stroke-width="1.4" opacity="0.45"/>`;
    penroseSvg.innerHTML = html;
  }

  const drosteCanvas = document.getElementById("drosteCanvas");
  const drosteCtx = drosteCanvas.getContext("2d");
  const drosteSpeedInput = document.getElementById("drosteSpeed");
  const drosteTwistInput = document.getElementById("drosteTwist");
  let drostePhase = 0;

  function drawDroste() {
    const w = drosteCanvas.width;
    const h = drosteCanvas.height;
    const spd = parseFloat(drosteSpeedInput.value) || 0;
    const twist = parseFloat(drosteTwistInput.value) || 0;
    drostePhase = (drostePhase + 0.012 * spd + 10) % 1;

    drosteCtx.fillStyle = "#05080f";
    drosteCtx.fillRect(0, 0, w, h);

    drosteCtx.save();
    drosteCtx.translate(w / 2, h / 2);

    for (let i = 18; i >= 0; i--) {
      const k = i - drostePhase;
      const scale = Math.pow(1.28, k - 5.5);
      if (scale < 0.01 || scale > 12) continue;
      drosteCtx.save();
      drosteCtx.rotate(k * twist);
      drosteCtx.scale(scale, scale);

      const palette = ["#5ea8ff", "#e87158", "#44c8a2", "#e8b959"];
      const col = palette[((i % 4) + 4) % 4];
      const alpha = Math.min(1, Math.max(0.08, 1 - Math.abs(k - 6) / 10));

      drosteCtx.strokeStyle = col;
      drosteCtx.globalAlpha = alpha;
      drosteCtx.lineWidth = 2.4;
      drosteCtx.strokeRect(-90, -64, 180, 128);

      drosteCtx.strokeStyle = "#f4ece0";
      drosteCtx.globalAlpha = alpha * 0.4;
      drosteCtx.lineWidth = 1;
      drosteCtx.strokeRect(-72, -48, 144, 96);

      drosteCtx.beginPath();
      drosteCtx.arc(0, 48, 22, Math.PI, 0);
      drosteCtx.stroke();
      drosteCtx.restore();
    }
    drosteCtx.restore();
  }

  // --------------------------------------------------------------------------
  // LAB IV — GÖDEL NUMBERING MACHINE & SENTENCE G PARADOX TESTER
  // --------------------------------------------------------------------------
  const GODEL_TABLE = {
    "~": 1, "∨": 2, "⊃": 3, "∃": 4, "=": 5, "0": 6,
    "S": 7, "P": 8, "(": 9, ")": 10, "+": 11, "g": 12, "×": 13, "x": 14,
  };
  const PRIMES = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n];

  const godelInput = document.getElementById("godelInput");
  const primeStrip = document.getElementById("primeStrip");
  const godelBigInt = document.getElementById("godelBigInt");

  function renderGodel() {
    const raw = (godelInput.value || "").replace(/\s+/g, "").slice(0, 10);
    if (!raw) {
      primeStrip.innerHTML = "";
      godelBigInt.textContent = "Type a formula above (e.g., 0=0 or ~P(g)).";
      return;
    }

    let product = 1n;
    const chips = [];
    for (let i = 0; i < raw.length; i++) {
      const ch = raw[i];
      const code = GODEL_TABLE[ch] ?? ((ch.charCodeAt(0) % 15) + 1);
      const p = PRIMES[i];
      product *= p ** BigInt(code);
      chips.push(
        `<div class="geb-prime-chip"><span class="sym">${ch}</span><span class="pow">${p.toString()}<sup>${code}</sup></span></div>`
      );
    }
    primeStrip.innerHTML = chips.join("");
    const formatted = product.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
    godelBigInt.textContent = `${formatted}  (${product.toString().length} digits)`;
  }

  godelInput.addEventListener("input", renderGodel);
  document.querySelectorAll(".godel-preset").forEach((btn) => {
    btn.addEventListener("click", () => {
      godelInput.value = btn.dataset.expr;
      renderGodel();
    });
  });
  renderGodel();

  const paradoxResult = document.getElementById("paradoxResult");
  const horizonStatus = document.getElementById("horizonStatus");
  let patchLevel = 0;

  document.getElementById("testProvableBtn").addEventListener("click", () => {
    paradoxResult.className = "geb-paradox-result danger";
    paradoxResult.innerHTML = `
      <strong style="color:#ff99a7; font-family:monospace;">✕ CASE 1: CONTRADICTION!</strong>
      <ol style="margin:8px 0 0; padding-left:20px;">
        <li>Suppose System T mechanically proves <strong>G</strong>.</li>
        <li>Then G <em>does</em> have a proof inside T.</li>
        <li>So G’s own claim (“I have no proof in T”) is <strong>FALSE</strong>.</li>
        <li>System T just proved a falsehood — it is <strong>inconsistent</strong> and collapses!</li>
      </ol>`;
  });

  document.getElementById("testConsistentBtn").addEventListener("click", () => {
    paradoxResult.className = "geb-paradox-result truth";
    paradoxResult.innerHTML = `
      <strong style="color:#82e6c7; font-family:monospace;">✦ CASE 2: TRUE, YET UNPROVABLE!</strong>
      <ol style="margin:8px 0 0; padding-left:20px;">
        <li>If System T is consistent, Case 1 cannot happen: T <strong>cannot prove G</strong>.</li>
        <li>Read G again: <em>“This statement has no proof inside System T.”</em></li>
        <li>Since T cannot prove G, what G says is <strong>TRUE</strong>!</li>
        <li><strong>Result:</strong> Truth permanently outruns mechanical proof.</li>
      </ol>`;
  });

  function updateHorizon() {
    const added = Array.from({ length: patchLevel }, (_, i) => `G${i}`).join(" + ");
    const sysName = patchLevel === 0 ? "T₀" : `T₀ + ${added}`;
    horizonStatus.textContent = `Current System: ${sysName}   |   New Unprovable Truth Outside: G${patchLevel}`;
  }

  document.getElementById("patchSystemBtn").addEventListener("click", () => { patchLevel++; updateHorizon(); });
  document.getElementById("resetPatchBtn").addEventListener("click", () => { patchLevel = 0; updateHorizon(); });

  // --------------------------------------------------------------------------
  // LAB V — AUNT HILLARY ("ANT FUGUE") EMERGENCE SANDBOX
  // --------------------------------------------------------------------------
  const antCanvas = document.getElementById("antCanvas");
  const antCtx = antCanvas.getContext("2d");
  const antScaleSlider = document.getElementById("antScaleSlider");
  const antScaleReadout = document.getElementById("antScaleReadout");

  const AW = antCanvas.width;
  const AH = antCanvas.height;
  let targetPts = [];
  let customTrail = [];
  let isPointerDown = false;

  function sampleGlyphPoints(letter) {
    const off = document.createElement("canvas");
    off.width = AW;
    off.height = AH;
    const octx = off.getContext("2d");
    octx.fillStyle = "#fff";
    octx.font = "700 310px Georgia, serif";
    octx.textAlign = "center";
    octx.textBaseline = "middle";
    octx.fillText(letter, AW / 2, AH / 2 + 12);

    const img = octx.getImageData(0, 0, AW, AH).data;
    const pts = [];
    for (let y = 10; y < AH - 10; y += 8) {
      for (let x = 10; x < AW - 10; x += 8) {
        if (img[(y * AW + x) * 4 + 3] > 128) pts.push({ x, y });
      }
    }
    return pts;
  }

  const ants = Array.from({ length: 320 }, (_, i) => ({
    x: Math.random() * AW,
    y: Math.random() * AH,
    vx: (Math.random() - 0.5) * 2.5,
    vy: (Math.random() - 0.5) * 2.5,
    hue: i % 3 === 0 ? "#fae09c" : i % 3 === 1 ? "#94c8ff" : "#82e6c7",
  }));

  function setAntSymbol(letter) {
    targetPts = sampleGlyphPoints(letter);
  }

  document.querySelectorAll(".ant-shape-btn").forEach((btn) => {
    btn.addEventListener("click", () => setAntSymbol(btn.dataset.shape));
  });

  document.getElementById("antClearBtn").addEventListener("click", () => {
    customTrail = [];
    targetPts = [];
  });

  function addPointerTrail(e) {
    const rect = antCanvas.getBoundingClientRect();
    const x = ((e.clientX - rect.left) / rect.width) * AW;
    const y = ((e.clientY - rect.top) / rect.height) * AH;
    customTrail.push({ x, y });
    if (customTrail.length > 260) customTrail.shift();
    targetPts = customTrail;
  }

  antCanvas.addEventListener("pointerdown", (e) => { isPointerDown = true; addPointerTrail(e); });
  antCanvas.addEventListener("pointermove", (e) => { if (isPointerDown) addPointerTrail(e); });
  window.addEventListener("pointerup", () => { isPointerDown = false; });

  antScaleSlider.addEventListener("input", () => {
    const v = parseInt(antScaleSlider.value, 10);
    antScaleReadout.textContent =
      v < 30 ? `Micro Ants (${v}%)` : v > 70 ? `Macro Active Symbol (${v}%)` : `Balanced View (${v}%)`;
  });

  function drawAnts() {
    const macro = parseInt(antScaleSlider.value, 10) / 100;
    antCtx.fillStyle = `rgba(5, 8, 15, ${0.26 - macro * 0.14})`;
    antCtx.fillRect(0, 0, AW, AH);

    if (macro > 0.4 && targetPts.length > 0) {
      antCtx.fillStyle = `rgba(232, 185, 89, ${(macro - 0.4) * 0.16})`;
      for (let i = 0; i < targetPts.length; i += 3) {
        const pt = targetPts[i];
        antCtx.beginPath();
        antCtx.arc(pt.x, pt.y, 10 * macro, 0, Math.PI * 2);
        antCtx.fill();
      }
    }

    const pull = 0.012 + macro * 0.095;
    const jitter = (1 - macro * 0.78) * 1.1;

    for (let i = 0; i < ants.length; i++) {
      const a = ants[i];
      if (targetPts.length > 0) {
        const tgt = targetPts[i % targetPts.length];
        a.vx += (tgt.x - a.x) * pull * 0.06;
        a.vy += (tgt.y - a.y) * pull * 0.06;
      }
      a.vx += (Math.random() - 0.5) * jitter;
      a.vy += (Math.random() - 0.5) * jitter;

      const maxV = 3.8 - macro * 1.3;
      const spd = Math.hypot(a.vx, a.vy) || 1;
      if (spd > maxV) {
        a.vx = (a.vx / spd) * maxV;
        a.vy = (a.vy / spd) * maxV;
      }

      a.x = (a.x + a.vx + AW) % AW;
      a.y = (a.y + a.vy + AH) % AH;

      const ang = Math.atan2(a.vy, a.vx);
      antCtx.save();
      antCtx.translate(a.x, a.y);
      antCtx.rotate(ang);
      antCtx.fillStyle = macro > 0.65 ? "#fae09c" : a.hue;
      const r = 2.6 - macro * 0.6;
      antCtx.beginPath();
      antCtx.ellipse(0, 0, r * 1.9, r, 0, 0, Math.PI * 2);
      antCtx.fill();
      antCtx.restore();
    }
  }

  setAntSymbol("I");

  function animate() {
    if (document.getElementById("lab-escher").classList.contains("active")) {
      drawPenrose();
      drawDroste();
    }
    if (document.getElementById("lab-ants").classList.contains("active")) {
      drawAnts();
    }
    requestAnimationFrame(animate);
  }
  drawPenrose();
  drawDroste();
  requestAnimationFrame(animate);
})();
