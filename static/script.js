// Healthcare Disease Prediction - JavaScript

document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('symptomForm');
    const resultSection = document.getElementById('resultSection');
    const resultContent = document.getElementById('resultContent');
    
    if (form) {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const selectedSymptoms = Array.from(document.querySelectorAll('input[name="symptoms"]:checked'))
                .map(cb => cb.value);
            
            if (selectedSymptoms.length === 0) {
                alert('Please select at least one symptom!');
                return;
            }
            
            // Show loading
            resultSection.style.display = 'block';
            resultContent.innerHTML = '<div class="loading">🔍 Analyzing symptoms and predicting disease...</div>';
            
            // Scroll to result
            resultSection.scrollIntoView({ behavior: 'smooth' });
            
            // Submit form via fetch
            const formData = new FormData(form);
            
            fetch('/predict', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    resultContent.innerHTML = `<div class="error">❌ ${data.error}</div>`;
                    return;
                }
                
                // Display result
                displayResult(data);
            })
            .catch(error => {
                resultContent.innerHTML = `<div class="error">❌ Error: ${error.message}</div>`;
            });
        });
    }
});

function displayResult(data) {
    const resultContent = document.getElementById('resultContent');
    
    if (!resultContent) return;
    
    let html = '<div class="prediction-result">';
    
    // Main prediction
    html += `<div class="predicted-disease">${data.predicted_disease}</div>`;
    html += `<div class="confidence">Confidence: ${data.confidence}%</div>`;
    
    // Selected symptoms
    if (data.selected_symptoms && data.selected_symptoms.length > 0) {
        html += '<div class="selected-symptoms">';
        html += '<h3>Selected Symptoms:</h3>';
        html += '<div>';
        data.selected_symptoms.forEach(symptom => {
            const displayName = symptom.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());
            html += `<span class="symptom-tag">${displayName}</span>`;
        });
        html += '</div>';
        html += '</div>';
    }
    
    // Top 3 predictions
    if (data.top_3 && data.top_3.length > 0) {
        html += '<div class="top-predictions">';
        html += '<h3>Top 3 Predictions:</h3>';
        data.top_3.forEach((pred, index) => {
            html += '<div class="prediction-item">';
            html += `<span class="disease-name">${index + 1}. ${pred.disease}</span>`;
            html += `<span class="probability">${pred.probability}%</span>`;
            html += '</div>';
        });
        html += '</div>';
    }
    
    html += '</div>';
    
    resultContent.innerHTML = html;
    
    // Add disclaimer
    const disclaimer = document.createElement('div');
    disclaimer.className = 'info-section';
    disclaimer.innerHTML = `
        <h3>⚠️ Important Disclaimer</h3>
        <p style="color: #dc3545; font-weight: bold;">
            This prediction is for informational purposes only and should not be used as a substitute for professional medical advice, diagnosis, or treatment. 
            Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.
        </p>
    `;
    resultContent.appendChild(disclaimer);
}

function clearSelection() {
    const checkboxes = document.querySelectorAll('input[name="symptoms"]');
    checkboxes.forEach(cb => cb.checked = false);
    
    const resultSection = document.getElementById('resultSection');
    if (resultSection) {
        resultSection.style.display = 'none';
    }
}


