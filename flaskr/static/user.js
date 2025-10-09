// Get references to elements
const profileBtn = document.getElementById('profileBtn');
const profileMenu = document.getElementById('profileMenu');

// ====================== SKILLS ======================
const skillsSearch = document.getElementById('skillsSearch');
const skillsMenu = document.getElementById('skillsMenu');
const skillsInput = document.getElementById('skills');
const selectedSkillsDisplay = document.getElementById('selectedSkillsDisplay');
const addSkillContainer = document.getElementById('addSkillContainer');
const addSkillInput = document.getElementById('addSkillInput');
let selectedSkills = [];

// Toggle visibility of the profile form
profileBtn.addEventListener('click', () => {
    profileMenu.classList.toggle('menu-visible');
});

// Show dropdown when search input is focused
skillsSearch.addEventListener('focus', () => {
    skillsMenu.classList.add('show');
});

// Close dropdown when clicking outside
document.addEventListener('click', (event) => {
    if (!skillsSearch.contains(event.target) && !skillsMenu.contains(event.target) && !addSkillContainer.contains(event.target)) {
        skillsMenu.classList.remove('show');
        addSkillContainer.classList.remove('show');
    }
});

// Function to update the selected skills display
function updateSelectedSkillsDisplay() {
    selectedSkillsDisplay.innerHTML = '';
    selectedSkills.forEach(skill => {
        const span = document.createElement('span');
        span.textContent = skill;
        span.className = 'selected-skill-item';
        span.style.cursor = 'pointer';
        span.style.marginRight = '8px';
        span.style.background = '#d0e3ff';
        span.style.padding = '2px 6px';
        span.style.borderRadius = '4px';
        span.addEventListener('click', () => {
            // Remove from selectedSkills
            selectedSkills = selectedSkills.filter(s => s !== skill);
            // Update hidden input
            skillsInput.value = selectedSkills.join(', ');
            // Show the skill back in dropdown
            skillsMenu.querySelectorAll('.dropdown-item').forEach(item => {
                if (item.getAttribute('data-value') === skill) {
                    item.style.display = 'block';
                    item.classList.remove('selected');
                }
            });
            updateSelectedSkillsDisplay();
        });
        selectedSkillsDisplay.appendChild(span);
    });
    skillsInput.value = selectedSkills.join(', ');
}

// Handle skill selection from dropdown
skillsMenu.querySelectorAll('.dropdown-item').forEach(item => {
    item.addEventListener('click', () => {
        const skill = item.getAttribute('data-value');
        if (skill === 'Other') {
            skillsMenu.classList.remove('show');
            addSkillContainer.classList.add('show');
        } else {
            if (!selectedSkills.includes(skill)) {
                selectedSkills.push(skill);
                item.style.display = 'none'; // hide selected skill
            }
            updateSelectedSkillsDisplay();
        }
    });
});

// Filter skills based on search input
skillsSearch.addEventListener('input', () => {
    const searchText = skillsSearch.value.toLowerCase();
    skillsMenu.querySelectorAll('.dropdown-item').forEach(item => {
        const skill = item.getAttribute('data-value').toLowerCase();
        if (skill.includes(searchText) || skill === 'other') {
            item.style.display = 'block';
        } else {
            item.style.display = 'none';
        }
    });
    skillsMenu.classList.add('show');
});

// Add custom skill
addSkillInput.addEventListener('keypress', (event) => {
    if (event.key === 'Enter') {
        event.preventDefault();
        const newSkill = addSkillInput.value.trim();
        if (newSkill && !selectedSkills.includes(newSkill) && newSkill.length <= 50) {
            selectedSkills.push(newSkill);

            const newItem = document.createElement('div');
            newItem.className = 'dropdown-item';
            newItem.setAttribute('data-value', newSkill);
            newItem.textContent = newSkill;
            newItem.style.display = 'none'; // hide because already selected
            skillsMenu.insertBefore(newItem, skillsMenu.querySelector('[data-value="Other"]'));

            newItem.addEventListener('click', () => {
                if (!selectedSkills.includes(newSkill)) {
                    selectedSkills.push(newSkill);
                    newItem.style.display = 'none';
                    updateSelectedSkillsDisplay();
                }
            });

            addSkillInput.value = '';
            addSkillContainer.classList.remove('show');
            updateSelectedSkillsDisplay();
        } else {
            alert('Invalid skill or already selected.');
        }
    }
});

// ====================== VALIDATION ======================
document.getElementById('profileForm').addEventListener('submit', (event) => {
    if (selectedSkills.length === 0) {
        event.preventDefault();
        alert('Please select at least one skill.');
    } else if (skillsInput.value.length > 200) {
        event.preventDefault();
        alert('Selected skills exceed 200 characters.');
    }
});