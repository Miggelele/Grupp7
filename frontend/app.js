const swedenBounds = [
  [54.5, 10.0],
  [69.5, 25.0],
];

// Starta kartan med begränsningar
const map = L.map("map", {
  maxBounds: swedenBounds,
  maxBoundsViscosity: 1.0, 
  minZoom: 5,            
}).setView([55.605, 13.0038], 12); 

// Hämta kartbilder från OpenStreetMap
L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
  maxZoom: 19,
  attribution: "&copy; OpenStreetMap contributors",
}).addTo(map);

const testEvents = [
  {
    name: "Sommarkonsert i Folkets Park",
    type: "Konsert",
    start_date: "2027-06-15 19:00",
    end_date: "2027-06-15 22:00",
    location: "Folkets Park, Malmö",
    lat: 55.5933,
    lon: 13.0145,
    description: "Utomhuskonsert med lokala artister och foodtrucks.",
    price: "Gratis",
  },
  {
    name: "Designutställning på Form/Design Center",
    type: "Utställning",
    start_date: "2027-01-20 11:00",
    end_date: "2027-01-20 17:00",
    location: "Lilla Torg 9, Malmö",
    lat: 55.6052,
    lon: 12.999,
    description: "Nordisk arkitektur och hållbar stadsplanering.",
    price: "Gratis",
  },
  {
    name: "Ishockey på Malmö Arena",
    type: "Sport",
    start_date: "2027-01-25 19:00",
    end_date: "2027-01-25 21:30",
    location: "Hyllie Stationstorg 2, Malmö",
    lat: 55.5633,
    lon: 12.976,
    description: "Hemmamatch i SHL med fullsatt läktare.",
    price: "Från 195 kr",
  },
];

// Funktion som fyller högerpanelen med information om valt event
function showEventInfo(event) {
  const panel = document.getElementById("info-panel");
  panel.innerHTML = `
    <p class="event-type">${event.type}</p>
    <h2>${event.name}</h2>
    <ul class="event-details">
      <li><strong>Start:</strong> ${event.start_date}</li>
      <li><strong>Slut:</strong> ${event.end_date}</li>
      <li><strong>Plats:</strong> ${event.location}</li>
      <li><strong>Pris:</strong> ${event.price}</li>
    </ul>
    <p>${event.description}</p>
  `;
}

// Loopa igenom alla events och sätt ut en klickbar pin för varje
testEvents.forEach((event) => {
  const marker = L.marker([event.lat, event.lon]).addTo(map);
  marker.bindTooltip(event.name);
  marker.on("click", () => showEventInfo(event));
});