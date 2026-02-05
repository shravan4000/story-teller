let currentCharacter = "";

function selectCharacter(name) {
    currentCharacter = name;
    document.getElementById('custom-character').value = ""; // Clear custom input
    goToStep('step-scenario');
}

function submitCharacter() {
    const customName = document.getElementById('custom-character').value;
    if (customName.trim()) {
        currentCharacter = customName;
        goToStep('step-scenario');
    } else {
        alert("Please choose a character or enter a name!");
    }
}

function goToStep(stepId) {
    document.querySelectorAll('section').forEach(el => el.classList.add('hidden'));
    document.querySelectorAll('section').forEach(el => el.classList.remove('active'));

    const target = document.getElementById(stepId);
    target.classList.remove('hidden');
    target.classList.add('active');
}

function goBack() {
    goToStep('step-character');
}

async function generateStory() {
    const setting = document.getElementById('setting-select').value;
    const theme = document.getElementById('theme-input').value;

    if (!theme) {
        alert("Please enter a theme!");
        return;
    }

    goToStep('step-story');
    const storyContent = document.getElementById('story-content');
    storyContent.innerHTML = `
        <div class="loading">
            <div class="spinner"></div>
            <p>Weaving magic...</p>
        </div>
    `;

    try {
        const response = await fetch('/generate_story', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ character: currentCharacter, setting, theme })
        });

        const data = await response.json();

        if (response.ok) {
            storyContent.innerHTML = ""; // Clear loading
            typeWriter(data.story, storyContent);
        } else {
            storyContent.innerHTML = `<p style="color: #ff6b6b">Error: ${data.error}</p>`;
        }
    } catch (err) {
        storyContent.innerHTML = `<p style="color: #ff6b6b">Failed to connect to the storyteller.</p>`;
    }
}

function typeWriter(text, element) {
    let i = 0;
    const speed = 15; // Speed in ms
    function type() {
        if (i < text.length) {
            element.innerHTML += text.charAt(i);
            i++;
            setTimeout(type, speed);
        }
    }
    type();
}

function resetApp() {
    currentCharacter = "";
    document.getElementById('theme-input').value = "";
    document.getElementById('custom-character').value = "";
    goToStep('step-character');
}
