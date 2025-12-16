document.getElementById('uploadForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const fileInput = document.getElementById('resumeFile');
    const jobRoleInput = document.getElementById('jobRole');
    const file = fileInput.files[0];

    if (!file) {
        showError('Please select a PDF file');
        return;
    }

    // Show loading spinner
    showLoading();

    const formData = new FormData();
    formData.append('file', file);
    formData.append('job_role', jobRoleInput.value);

    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            showError(data.error || 'An error occurred');
            return;
        }

        displayResults(data);
    } catch (error) {
        showError(`Network error: ${error.message}`);
    }
});

function showLoading() {
    document.getElementById('uploadForm').parentElement.classList.add('hidden');
    document.getElementById('loadingSpinner').classList.remove('hidden');
    document.getElementById('resultsSection').classList.add('hidden');
    document.getElementById('errorSection').classList.add('hidden');
}

function displayResults(data) {
    document.getElementById('loadingSpinner').classList.add('hidden');
    document.getElementById('errorSection').classList.add('hidden');
    document.getElementById('resultsSection').classList.remove('hidden');

    // Display job role
    document.getElementById('jobRoleDisplay').textContent = `Job Role: ${data.job_role}`;

    // Display summary
    document.getElementById('summaryContent').innerHTML = formatContent(data.summary);

    // Display skills
    document.getElementById('skillsContent').innerHTML = formatContent(data.skills);

    // Display job match
    document.getElementById('jobMatchContent').innerHTML = formatContent(data.job_match);

    // Display skill gaps
    document.getElementById('skillGapsContent').innerHTML = formatContent(data.skill_gaps);

    // Display ATS score
    document.getElementById('atsScoreContent').innerHTML = formatContent(data.ats_score);

    // Scroll to results
    document.getElementById('resultsSection').scrollIntoView({ behavior: 'smooth' });
}

function formatContent(text) {
    if (!text) return '<p>No content available</p>';

    // Convert text to HTML with proper formatting
    let html = text
        .split('\n')
        .map(line => {
            line = line.trim();
            if (!line) return '';

            // Handle headers (lines ending with colon or starting with numbers)
            if (line.endsWith(':') || /^\d+\./.test(line)) {
                return `<strong>${line}</strong>`;
            }

            // Handle bullet points
            if (line.startsWith('-') || line.startsWith('•')) {
                return `<li>${line.substring(1).trim()}</li>`;
            }

            // Handle numbered lists
            if (/^\d+\)/.test(line)) {
                return `<li>${line.substring(2).trim()}</li>`;
            }

            return `<p>${line}</p>`;
        })
        .join('\n');

    // Wrap consecutive list items in ul tags
    html = html.replace(/(<li>.*?<\/li>)/gs, (match) => {
        if (!match.includes('<ul>')) {
            return `<ul>${match}</ul>`;
        }
        return match;
    });

    // Clean up multiple ul tags
    html = html.replace(/<\/ul>\s*<ul>/g, '');

    return html;
}

function showError(message) {
    document.getElementById('uploadForm').parentElement.classList.add('hidden');
    document.getElementById('loadingSpinner').classList.add('hidden');
    document.getElementById('resultsSection').classList.add('hidden');
    document.getElementById('errorSection').classList.remove('hidden');
    document.getElementById('errorMessage').textContent = message;
}

function resetForm() {
    document.getElementById('uploadForm').reset();
    document.getElementById('uploadForm').parentElement.classList.remove('hidden');
    document.getElementById('loadingSpinner').classList.add('hidden');
    document.getElementById('resultsSection').classList.add('hidden');
    document.getElementById('errorSection').classList.add('hidden');
    document.getElementById('resumeFile').focus();
}
