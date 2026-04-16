document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('predictionForm');
    const loading = document.getElementById('loading');
    const resultSection = document.getElementById('result');
    const resultIcon = document.getElementById('resultIcon');
    const resultText = document.getElementById('resultText');
    const progressBar = document.getElementById('progressBar');
    const probabilityText = document.getElementById('probabilityText');
    const recommendations = document.getElementById('recommendations');
    const predictBtn = document.getElementById('predictBtn');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // 1. Show loading state
        predictBtn.disabled = true;
        resultSection.classList.add('hidden');
        loading.classList.remove('hidden');

        // 2. Gather data
        const payload = {
            temperature: document.getElementById('temperature').value,
            humidity: document.getElementById('humidity').value,
            wind_speed: document.getElementById('wind_speed').value,
            rainfall: document.getElementById('rainfall').value
        };

        try {
            // 3. Make API request
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(payload)
            });

            const data = await response.json();

            // 4. Handle response
            loading.classList.add('hidden');
            
            if (response.ok) {
                displayResult(data.prediction, data.probability);
            } else {
                alert(`Error: ${data.error}`);
            }

        } catch (error) {
            console.error("Fetch error:", error);
            loading.classList.add('hidden');
            alert("Failed to connect to the prediction server. Make sure the Flask server is running.");
        } finally {
            predictBtn.disabled = false;
        }
    });

    function displayResult(predictionClass, probability) {
        // Reset classes
        resultSection.className = 'result-section';
        
        // Setup values based on prediction
        if (predictionClass === 1) {
            resultSection.classList.add('danger');
            resultIcon.setAttribute('name', 'flame');
            resultText.textContent = 'High Risk of Forest Fire';
            progressBar.style.width = `${probability}%`;
            probabilityText.textContent = `${probability}% probability of fire occurrence`;
            
            recommendations.innerHTML = `
                <h3>Suggested Actions:</h3>
                <ul>
                    <li>Alert local fire authorities and send automated warnings.</li>
                    <li>Mobilize rapid response teams in high-risk zones.</li>
                    <li>Ban all open fires and outdoor burning activities.</li>
                    <li>Prepare evacuation routes for nearby communities.</li>
                </ul>
            `;
        } else {
            resultSection.classList.add('safe');
            resultIcon.setAttribute('name', 'leaf');
            resultText.textContent = 'Low Risk of Fire';
            progressBar.style.width = `${probability}%`;
            probabilityText.textContent = `${probability}% probability of fire occurrence`;
            
            recommendations.innerHTML = `
                <h3>Suggested Actions:</h3>
                <ul>
                    <li>Continue standard monitoring protocols.</li>
                    <li>Maintain regular patrols in vulnerable areas.</li>
                    <li>Update weather forecasts frequently.</li>
                </ul>
            `;
        }

        // Show result section
        resultSection.classList.remove('hidden');
        
        // Trigger a reflow for the progress bar animation
        setTimeout(() => {
            progressBar.style.width = `${probability}%`;
        }, 50);
    }
});
