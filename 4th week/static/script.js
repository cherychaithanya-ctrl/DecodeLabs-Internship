async function getWeather() {

    const city = document.getElementById("city").value;

    const response = await fetch(`/weather/${city}`);

    const data = await response.json();

    document.getElementById("weatherResult").innerHTML = `
        <h2>${data.name}</h2>
        <p>Temperature: ${data.main.temp} °C</p>
        <p>Humidity: ${data.main.humidity}%</p>
        <p>Wind Speed: ${data.wind.speed} m/s</p>
        <p>${data.weather[0].description}</p>
    `;
    document.getElementById("weatherResult").innerHTML = `
    <h2>${data.name}</h2>

    <img src="https://openweathermap.org/img/wn/${data.weather[0].icon}@2x.png">

    <p>🌡 Temperature: ${data.main.temp} °C</p>
    <p>💧 Humidity: ${data.main.humidity}%</p>
    <p>🌬 Wind Speed: ${data.wind.speed} m/s</p>
    <p>☁ Condition: ${data.weather[0].description}</p>
`;
}
