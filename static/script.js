document.getElementById('aqi-form').addEventListener('submit', async (e) => {
    e.preventDefault(); // Prevent default form submission

    // Collect form data
    const formData = new FormData(e.target);
    const data = {
        'PM2.5': formData.get('PM2.5'),
        'PM10': formData.get('PM10'),
        'SO2': formData.get('SO2'),
        'NO2': formData.get('NO2'),
        'CO': formData.get('CO'),
        'O3': formData.get('O3')
    };

    try {
        // Send data to Flask backend
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();
        const outputScreen = document.getElementById('output-screen');

        if (response.ok) {
            // Display prediction rounded to 2 decimal places
            outputScreen.textContent = result.prediction.toFixed(2);
        } else {
            // Display error message
            outputScreen.textContent = `Error: ${result.error}`;
        }
    } catch (error) {
        // Handle network or other errors
        document.getElementById('output-screen').textContent = `Error: ${error.message}`;
    }
});