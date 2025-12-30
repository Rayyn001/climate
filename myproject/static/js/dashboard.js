document.addEventListener("DOMContentLoaded", () => {

  // =====================
  // JAM REALTIME WIB
  // =====================
  function updateClock() {
    const clockDate = document.getElementById("clock-date");
    const clockTime = document.getElementById("clock-time");

    if (!clockDate && !clockTime) return;

    const now = new Date();

    const date = now.toLocaleDateString("id-ID", {
      weekday: "long",
      year: "numeric",
      month: "long",
      day: "numeric",
      timeZone: "Asia/Jakarta"
    });

    const time = now.toLocaleTimeString("id-ID", {
      timeZone: "Asia/Jakarta"
    });

    if (clockDate) clockDate.innerText = date;
    if (clockTime) clockTime.innerText = time + " WIB";
   }

  updateClock();
  setInterval(updateClock, 1000);

  // loadRealtimeCuaca();  <-- fungsi lama tetap ada
// setInterval(loadRealtimeCuaca, 60000);

//////////////////////////////
// TAMBAHAN: ICON CUACA
//////////////////////////////
function loadCuacaIcon() {
  fetch("/api/cuaca-kalbar")
    .then(res => res.json())
    .then(data => {
      document.querySelectorAll(".weather-card").forEach(card => {
        const kota = card.dataset.region; // tetap pakai region biar sesuai fungsi lama

        let iconEl = card.querySelector(".icon-cuaca");
        if (!iconEl) {
          iconEl = document.createElement("img");
          iconEl.className = "icon-cuaca";
          iconEl.width = 60;
          iconEl.alt = "Icon cuaca";
          card.insertBefore(iconEl, card.querySelector(".suhu")); // letak sebelum suhu
        }

        if (data[kota] && data[kota].icon) {
          iconEl.src = data[kota].icon;
        }
      });
    })
    .catch(err => console.error("Icon cuaca error:", err));
}

// load pertama
loadCuacaIcon();

// refresh tiap 1 menit
setInterval(loadCuacaIcon, 60000);



  // =====================
  // ARTIKEL BANJIR
  // =====================
  const container = document.getElementById("artikel-list");
  if (container) {
    fetch("/proxy/artikel-banjir")
      .then(res => res.json())
      .then(data => {
        container.innerHTML = "";

        if (!data.data || !data.data.posts || data.data.posts.length === 0) {
          container.innerHTML = "<p>Tidak ada berita banjir Kalimantan Barat.</p>";
          return;
        }

        data.data.posts.forEach(item => {
          const card = document.createElement("div");
          card.className = "artikel-card";

          card.innerHTML = `
            <h4>${item.title}</h4>
            <p>${item.description || ""}</p>
            <a href="${item.link}" target="_blank">Baca selengkapnya</a>
          `;

          container.appendChild(card);
        });
      })
      .catch(() => {
        container.innerHTML = "<p>Gagal memuat artikel.</p>";
      });
  }

  // =====================
  // CUACA REALTIME
  // =====================
function loadRealtimeCuaca() {
  fetch("/api/cuaca-kalbar")
    .then(res => res.json())
    .then(data => {

      document.querySelectorAll(".weather-card").forEach(card => {
        const kota = card.dataset.region; // ✅ BENAR

        const tempEl = document.getElementById("temp-" + kota);
        const condEl = document.getElementById("cond-" + kota);

        if (data[kota] && tempEl && condEl) {
          tempEl.innerText = data[kota].suhu + "°C";
          condEl.innerText = data[kota].kondisi;
        }
      });

    })
    .catch(err => console.error("Cuaca error:", err));
}

// load pertama
loadRealtimeCuaca();

// refresh tiap 1 menit (lebih realistis)
setInterval(loadRealtimeCuaca, 60000);

});
