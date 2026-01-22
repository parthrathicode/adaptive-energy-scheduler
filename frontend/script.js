// Use relative API path for Vercel deployment
// For local development, change to: "http://127.0.0.1:5000"
const API_BASE = window.location.origin;

const numProcessesInput = document.getElementById("numProcesses");
const burstMinInput = document.getElementById("burstMin");
const burstMaxInput = document.getElementById("burstMax");
const timeQuantumInput = document.getElementById("timeQuantum");
const runBtn = document.getElementById("runBtn");
const statusEl = document.getElementById("status");

const fcfsEnergyEl = document.getElementById("fcfsEnergy");
const rrEnergyEl = document.getElementById("rrEnergy");
const selectedAlgoEl = document.getElementById("selectedAlgo");

const fcfsCard = document.getElementById("fcfsCard");
const rrCard = document.getElementById("rrCard");

const processTableBody = document.querySelector("#processTable tbody");

let energyChart = null;

runBtn.addEventListener("click", () => {
  const numProcesses = parseInt(numProcessesInput.value, 10) || 5;
  const burstMin = parseInt(burstMinInput.value, 10) || 1;
  const burstMax = parseInt(burstMaxInput.value, 10) || 10;
  const timeQuantum = parseInt(timeQuantumInput.value, 10) || 2;

  statusEl.textContent = "Running scheduler...";
  runBtn.disabled = true;

  fetch(`${API_BASE}/api/schedule`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      num_processes: numProcesses,
      burst_min: burstMin,
      burst_max: burstMax,
      time_quantum: timeQuantum,
    }),
  })
    .then((res) => {
      if (!res.ok) {
        throw new Error(`HTTP error ${res.status}`);
      }
      return res.json();
    })
    .then((data) => {
      statusEl.textContent = "Completed.";
      runBtn.disabled = false;
      showResults(data);
    })
    .catch((err) => {
      console.error(err);
      statusEl.textContent = "Error: " + err.message;
      runBtn.disabled = false;
    });
});

function showResults(data) {
  // Energies
  fcfsEnergyEl.textContent = data.fcfs_energy.toFixed(2);
  rrEnergyEl.textContent = data.rr_energy.toFixed(2);
  selectedAlgoEl.textContent = data.selected;

  // Highlight cards
  fcfsCard.classList.remove("selected", "rejected");
  rrCard.classList.remove("selected", "rejected");

  if (data.selected === "FCFS") {
    fcfsCard.classList.add("selected");
    rrCard.classList.add("rejected");
  } else {
    rrCard.classList.add("selected");
    fcfsCard.classList.add("rejected");
  }

  // Process table
  renderProcessTable(data.processes);

  // Chart
  renderChart(data.fcfs_energy, data.rr_energy);
}

function renderProcessTable(processes) {
  processTableBody.innerHTML = "";
  if (!processes || processes.length === 0) return;

  processes.forEach((p) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${p.pid}</td>
      <td>${p.arrival_time}</td>
      <td>${p.burst_time}</td>
    `;
    processTableBody.appendChild(tr);
  });
}

function renderChart(fcfsEnergy, rrEnergy) {
  const ctx = document.getElementById("energyChart").getContext("2d");

  if (energyChart) {
    energyChart.destroy();
  }

  energyChart = new Chart(ctx, {
    type: "bar",
    data: {
      labels: ["FCFS", "Round Robin"],
      datasets: [
        {
          label: "Energy",
          data: [fcfsEnergy, rrEnergy],
          backgroundColor: ["#f97316", "#3b82f6"],
        },
      ],
    },
    options: {
      responsive: true,
      plugins: {
        legend: { display: false },
      },
      scales: {
        y: {
          beginAtZero: true,
          title: {
            display: true,
            text: "Energy (arbitrary units)",
          },
        },
      },
    },
  });
}
