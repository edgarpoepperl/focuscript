document.addEventListener("DOMContentLoaded", () => {

  /* ========= KONFIG ========= */
  const modules = ["modul_01", "modul_02", "modul_03", "modul_04", "modul_05"];
  const labels  = ["Fokus", "Ursache", "Reduktion", "Essenz", "Handlung"];

  const questions = {
    modul_01: "Was ist das einzige Hauptziel Ihrer Website?",
    modul_02: "Warum kommt dieses Ziel aktuell nicht klar an?",
    modul_03: "Was muss verschwinden, damit dieses Ziel sichtbar wird?",
    modul_04: "Was soll ein Besucher in den ersten Sekunden sofort verstehen?",
    modul_05: "Was soll ein Besucher als Nächstes konkret tun?"
  };

  /* ========= STATE ========= */
  let index = 0;            // 0..4
  let awaitingNext = false; // wartet auf „Weiter“
  const thoughtTrail = [];

  /* ========= DOM ========= */
  const q   = document.getElementById("tutor-question");
  const inp = document.getElementById("user-input");
  const btn = document.getElementById("send-btn");
  const out = document.getElementById("tutor-response");
  const prg = document.getElementById("progress");
  const log = document.getElementById("thought-trail");

  const box2 = document.getElementById("modul2-box");
  const box3 = document.getElementById("modul3-box");
  const box5 = document.getElementById("modul5-box");

  /* ========= HELPER ========= */
  function currentId() {
    return modules[index];
  }

  function checkedValues(name) {
    return [...document.querySelectorAll(`input[name="${name}"]:checked`)]
      .map(c => c.value)
      .join(", ");
  }

  function syncToTextarea() {
    const id = currentId();

    // Nur Checkbox-Module synchronisieren
    if (id === "modul_02") inp.value = checkedValues("m2");
    else if (id === "modul_03") inp.value = checkedValues("m3");
    else if (id === "modul_05") inp.value = checkedValues("m5");
  }

  function resetCheckboxes() {
    document.querySelectorAll('input[type="checkbox"]').forEach(cb => cb.checked = false);
  }

  function renderTrail() {
    log.innerHTML = thoughtTrail
      .map(i => `<div class="thought-item"><strong>${i.label}</strong>→ ${i.text}</div>`)
      .join("");
  }

  function finishModule(text) {
    thoughtTrail.push({ label: labels[index], text });
    renderTrail();

    out.textContent = "Gut.\n\n— Modul abgeschlossen —";
    btn.textContent = "Weiter";
    awaitingNext = true;
  }

  function showBoxes() {
    [box2, box3, box5].forEach(b => b && (b.style.display = "none"));

    const id = currentId();
    if (id === "modul_02") box2.style.display = "block";
    if (id === "modul_03") box3.style.display = "block";
    if (id === "modul_05" && box5) box5.style.display = "block";
  }

  function render() {
    const id = currentId();

    q.textContent = questions[id];
    prg.textContent = `Modul ${index + 1} von 5 – ${labels[index]}`;

    inp.value = "";
    out.textContent = "";
    btn.textContent = "Weiterdenken";
    awaitingNext = false;

    resetCheckboxes();
    showBoxes();
  }

  function nextModule() {
    if (index >= modules.length - 1) {
      out.textContent = "— Lernpfad abgeschlossen —";
      btn.disabled = true;
      return;
    }
    index++;
    render();
  }

  /* ========= CHECKBOX LISTENER (LIVE-SYNC) ========= */
  function wireCheckboxSync() {
    ["m2", "m3", "m5"].forEach(name => {
      document.querySelectorAll(`input[name="${name}"]`).forEach(cb => {
        cb.addEventListener("change", syncToTextarea);
      });
    });
  }

  /* ========= START ========= */
  wireCheckboxSync();
  render();

  /* ========= CLICK ========= */
  btn.addEventListener("click", async () => {

    // 1) Weiter-Klick nach Abschluss
    if (awaitingNext) {
      nextModule();
      return;
    }

    const id = currentId();
    const userText = inp.value.trim();

    // 2) Modul 1 & 4: direkt abschließen (kein Backend)
    if (id === "modul_01" || id === "modul_04") {
      if (!userText) return;
      finishModule(userText);
      return;
    }

    // 3) Checkbox-Module: Entscheidung aus Checkboxen (und ins Textfeld syncen)
    syncToTextarea();
    const decision = inp.value.trim();

    if (!decision) {
      alert("Bitte mindestens eine Auswahl treffen.");
      return;
    }

    out.textContent = "…";

    try {
      const res = await fetch("/tutor/respond", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          user_id: "u1",
          learning_path: "websites_mit_wirkung",
          module_id: id,
          user_role: "selbststaendig",
          module_status: "active",
          user_input: decision
        })
      });

      if (!res.ok) {
        const txt = await res.text();
        out.textContent = `Serverfehler (${res.status}):\n${txt}`;
        return;
      }

      const data = await res.json();
      out.textContent = data.tutor_response || "";

      // MVP: Wir schließen danach immer sauber ab,
      // damit der Flow nicht hängt.
      finishModule(decision);

    } catch (e) {
      out.textContent = "Server nicht erreichbar.";
    }
  });
});
